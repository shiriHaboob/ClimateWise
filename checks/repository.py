"""Read repository contents and Git metadata only. No project imports or data."""
import ast
import json
import os
from pathlib import Path
import re
import subprocess
from checks.snapshot import fingerprint

ROOT = Path(__file__).resolve().parents[1]
MARKERS = re.compile(r"^(?:<{7}(?: |$)|={7}$|>{7}(?: |$)|\|{7} )", re.M)
BLOCKED = {".csv", ".parquet", ".jsonl", ".ndjson", ".delta", ".zip", ".h5",
           ".xlsx", ".pdf", ".docx", ".gz", ".db", ".sqlite", ".pkl", ".pem", ".key", ".tsv", ".geojson", ".orc", ".avro", ".pickle", ".npz", ".npy", ".mp4", ".pptx", ".7z"}
MANDATORY = ["climatewise/engine.py", "climatewise/demo.py", "app/presenter.py",
             "notebooks/C_engine_check.ipynb", "tests/test_engine.py", "tests/test_presenter.py",
             "notebooks/00_contract_check.ipynb", "notebooks/D_demo.ipynb",
             "tests/test_integration.py", "tests/test_service.py", "tests/test_weather.py",
             "tests/test_activities.py", "tests/test_listings.py", "checks/run_workspace.py"]

def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True)

def require(condition, message):
    if not condition:
        raise SystemExit(message)

def inspect_tree():
    """Check tracked content, including notebook cells and common accidental exports."""
    tracked = set(git("ls-files", "-z").split("\0")) - {""}
    require(not git("ls-files", "-u"), "Resolve unmerged files first.")
    for name in tracked:
        require(not (ROOT / name).is_symlink() and (ROOT / name).is_file(),
                "Unsupported linked or missing file: " + name)
    inspect_files(tracked, lambda n: (ROOT / n).read_text(encoding="utf-8-sig"))


def inspect_files(tracked, read_text):
    """Use identical source rules on the Git index, pushed commit and CI checkout."""
    for necessary in MANDATORY:
        require(necessary in tracked, "Missing a shared notebook or test module: " + necessary)
    for name in sorted(tracked):
        p = ROOT / name
        require(not any(part.lower() in {"data", "private", "exports", "raw", "processed", "interim", "artifacts", "logs"}
                        for part in Path(name).parts)
                and not p.name.lower().startswith((".env", ".databrickscfg", "credentials"))
                and not {s.lower() for s in p.suffixes}.intersection(BLOCKED),
                "Review possible local data or credential file: " + name)
        text = read_text(name)
        require(not MARKERS.search(text), "Conflict marker in " + name)
        if p.suffix == ".py":
            ast.parse(text, filename=name)
        if p.suffix == ".ipynb":
            nb = json.loads(text)
            require(nb.get("nbformat") == 4 and nb.get("cells"), "Invalid notebook: "+name)
            for cell in nb["cells"]:
                source = "".join(cell["source"])
                require(not MARKERS.search(source), "Conflict marker in a cell of " + name)
                require(not cell.get("outputs") and not cell.get("attachments"),
                        "Clear notebook outputs and attachments in " + name)
                if cell["cell_type"] == "code" and not source.lstrip().startswith(("%", "!")):
                    ast.parse(source, filename=name)
    print("Static source and notebook checks passed.")

def check_pr(event):
    """Compare the team's declaration to the tested Python snapshot and current head."""
    pr = event["pull_request"]
    head, base = pr["head"]["sha"], pr["base"]["sha"]
    require(all(re.fullmatch(r"[0-9a-f]{40}", s) for s in (head, base)), "Invalid Git metadata.")
    require(git("merge-base", base, head).strip() == base,
            "Update your branch with main, resolve conflicts and retest.")
    require(git("rev-parse", "HEAD^{tree}").strip() == git("rev-parse", head+"^{tree}").strip(),
            "The checked-out merge tree differs from the contributor branch.")
    changed = git("diff", "--name-only", "--no-renames", "-z", base, head).split("\0")
    if all(not n or n.lower().endswith(".md") for n in changed):
        print("Documentation-only change. No workspace test line needed.")
        return
    matches = re.findall(r"(?m)^CW-PASS ([a-f0-9]{20}) ([a-f0-9]{7,40})[ \t]*\r?$", pr.get("body") or "")
    require(len(matches) == 1, "Run 00_contract_check in course compute. Copy its CW-PASS line into the PR and append the current short head SHA.")
    digest, revision = matches[0]
    require(head.startswith(revision), "Your PR changed. Retest and update the short commit ID.")
    require(digest == fingerprint(ROOT), "Source mismatch. Use the current branch in the course workspace and rerun the suite.")
    print("Contributor's workspace test line matches the code snapshot and head reference.")

if __name__ == "__main__":
    inspect_tree()
    if os.getenv("GITHUB_EVENT_NAME") == "pull_request":
        check_pr(json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text()))
