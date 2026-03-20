import argparse
import os
import time

from .constants import REPO_ROOT, LOG_DIR
from .project_tree import source_to_project_tree, prune_project_tree
from .log import add_logs
from .test_runner import run_tests, populate_project_tree

def parse_args():
    parser = argparse.ArgumentParser("pyopsee")
    parser.add_argument("source_file", help="The name of the source file under test.", type=str)
    # parser.add_argument("test_file", help="The name of the test file being analyzed.", type=str)
    parser.add_argument("project_dir", help="The name of the directory in project root containing the project to analyze", type=str)
    args = parser.parse_args()
    return args
# add the epoch time (in seconds) to the end of the log

log_file_path = os.path.join(LOG_DIR, f"log_{int(time.time())}.csv")
args = parse_args()

project_path = os.path.join(REPO_ROOT, args.project_dir)

code_path = os.path.join(project_path, args.source_file)
with open(code_path, 'r') as file:
    code_text = file.read()

# remove the .py suffix for the module name
project_tree = source_to_project_tree((args.source_file).split()[0], code_text)

add_logs(project_tree, log_file_path)

run_tests(project_tree.root_node, args.source_file, project_path, log_file_path)

populate_project_tree(project_tree, log_file_path)

prune_project_tree(project_tree)

# TODO: visualize the project_tree
