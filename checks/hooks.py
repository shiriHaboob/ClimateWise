"""Inspect Git objects without running project code, loading data or using a network."""
import subprocess
import sys

from checks.repository import inspect_files, require


def git(*args):
    return subprocess.check_output(["git", *args])


def check_snapshot(ref):
    """Check precisely the staged tree or the outgoing commit, ignoring other edits."""
    entries = git("ls-tree", "-rz", ref).split(b"\0")
    blobs = {}
    for record in entries:
        if not record:
            continue
        metadata, name = record.split(b"\t", 1)
        mode, kind, obj = metadata.split()
        require(kind == b"blob" and mode in (b"100644", b"100755"), "Unsupported file type.")
        blobs[name.decode("utf-8")] = obj.decode("ascii")
    inspect_files(blobs, lambda name: git("cat-file", "blob", blobs[name]).decode("utf-8-sig"))


def main(option):
    if option == "--check-install":
        check_snapshot("HEAD")
    elif option == "--staged":
        branch = git("rev-parse", "--abbrev-ref", "HEAD").strip()
        require(branch != b"main", "Commit on your feature branch. Leave main for pull requests.")
        require(not git("ls-files", "-u"), "Resolve merge conflicts before committing.")
        check_snapshot(git("write-tree").decode().strip())
    elif option == "--outgoing":
        for line in sys.stdin:
            _, sha, dest, _ = line.split()
            require(dest != "refs/heads/main", "Direct pushes to main are blocked. Open a PR.")
            if sha.strip("0"):
                check_snapshot(sha)
    else:
        raise SystemExit("Expected --check-install, --staged or --outgoing.")


if __name__ == "__main__":
    main(sys.argv[1])
