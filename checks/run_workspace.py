"""Run inside the course Git folder. No project tests are hosted on GitHub."""
import sys
import importlib
import unittest
from checks.snapshot import fingerprint

def run_checks(root):
    """Run all suites on a clean import and emit an evidence line on success only."""
    before = fingerprint(root)
    for name in list(sys.modules):
        if (name == "climatewise" or name.startswith("climatewise.")
                or name == "app" or name.startswith("app.")
                or name in {p.stem for p in (root / "tests").glob("test_*.py")}):
            sys.modules.pop(name, None)
    importlib.invalidate_caches()
    suite = unittest.TestLoader().discover(str(root / "tests"), pattern="test_*.py")
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    if not result.wasSuccessful() or result.testsRun < 23 or result.skipped or result.expectedFailures:
        raise RuntimeError("No pass line. Resolve failures or missing checks and run again.")
    if before != fingerprint(root):
        raise RuntimeError("Sources changed while testing. Restart and run all again.")
    print(f"Passed {result.testsRun} checks. Append the current PR head commit ID to this line:")
    print("CW-PASS " + before)
