import csv
from ast import AST
from ast_utils import from_ast

from project_tree import Module

import subprocess
import os
import shutil
from constants import REPO_ROOT, TMP_DIR, LOG_FILE_PATH

def find_repo_root(start_path):
    current = os.path.abspath(start_path)
    while current != os.path.dirname(current):  # stop at filesystem root
        if os.path.exists(os.path.join(current, ".git")):
            return current
        current = os.path.dirname(current)
    raise FileNotFoundError("Could not find repo root")

REPO_ROOT = find_repo_root(__file__)

# This will run the tests which will create the log file used to fill in the project tree
def run_tests(injected_ast: AST = AST(), test_file_path: str = "demo_project/test.py"):
    # modified_source_code = from_ast(injected_ast)
    modified_source_code = open(os.path.join(REPO_ROOT, "demo_project/source.py")).read()
    test_path = os.path.join(REPO_ROOT, test_file_path)

    os.makedirs(TMP_DIR, exist_ok=True)

    source_path = os.path.join(TMP_DIR, "source.py")
    with open(source_path, "w") as f:
        f.write(modified_source_code)

    shutil.copy(test_path, os.path.join(TMP_DIR, "test.py"))

    result = subprocess.run(
        ["python3", "-m", "pytest", "test.py", "-s", "--import-mode=importlib"],
        cwd=TMP_DIR,
        env={**os.environ, "PYTHONPATH": TMP_DIR},
        capture_output=True,
        text=True,
    )

    print(result.stdout)
    print(result.stderr)

def read_logs_csv(csv_file_path: str = LOG_FILE_PATH):
    with open(csv_file_path, mode ='r') as file:
        csvFile = csv.reader(file)
        for lines in csvFile:
                print(lines)


def populate_project_tree(projecct_tree: Module, log_file_path: str):
    pass

run_tests()
read_logs_csv()