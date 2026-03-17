import os

def _find_repo_root(start_path):
    current = os.path.abspath(start_path)
    while current != os.path.dirname(current):
        if os.path.exists(os.path.join(current, ".git")):
            return current
        current = os.path.dirname(current)
    raise FileNotFoundError("Could not find repo root")

REPO_ROOT = _find_repo_root(__file__)

TMP_DIR = os.path.join(REPO_ROOT, ".tmp")
LOG_FILE_PATH = os.path.join(TMP_DIR, "test_analysis.csv")

TEST_FILE_NAME = "test.py"
SOURCE_FILE_NAME = "source.py"