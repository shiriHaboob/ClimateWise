"""Identify source versions without reading course data or Git credentials."""
from hashlib import sha256
from pathlib import Path

CODE_FOLDERS = ("climatewise", "tests", "app", "checks")
SUFFIXES = {".py", ".sql", ".toml", ".yml", ".yaml", ".css", ".js", ".ts", ".tsx", ".html"}

def fingerprint(root):
    """Hash relevant source files. The Git SHA separately identifies notebook edits."""
    root = Path(root)
    files = {root / "requirements.txt", root / "notebooks" / "requirements.txt"}
    for folder in CODE_FOLDERS:
        for p in (root / folder).rglob("*"):
            if p.is_symlink():
                raise ValueError("Remove symbolic links from source directories.")
            if any(part.startswith(".") or part in {"__pycache__", "node_modules"}
                   for part in p.relative_to(root).parts):
                continue
            if p.is_file() and (p.suffix in SUFFIXES or p.name == "requirements.txt"):
                files.add(p)
    digest = sha256()
    for p in sorted(files, key=lambda f: f.relative_to(root).as_posix()):
        digest.update(p.relative_to(root).as_posix().encode() + b"\0")
        digest.update(sha256(p.read_bytes().replace(b"\r\n", b"\n")).digest())
    return digest.hexdigest()[:20]
