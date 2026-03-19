import argparse
import os

from .constants import REPO_ROOT, LOG_FILE_PATH
from .project_tree import source_to_project_tree, prune_project_tree
from .log import add_logs
from .test_runner import run_tests, populate_project_tree

def parse_args():
    parser = argparse.ArgumentParser("pyopsee")
    parser.add_argument("source_file", help="The name of the source file under test.", type=str)
    parser.add_argument("test_file", help="The name of the test file being analyzed.", type=str)
    parser.add_argument("project_dir", help="The name of the directory in project root containing the project to analyze", type=str)
    args = parser.parse_args()
    return args

args = parse_args()

project_path = os.path.join(REPO_ROOT, args.project_dir)

code_path = os.path.join(project_path, args.source_file)
with open(code_path, 'r') as file:
    code_text = file.read()

# remove the .py suffix for the module name
project_tree = source_to_project_tree((args.source_file).split()[0], code_text)

add_logs(project_tree, LOG_FILE_PATH)

run_tests(project_tree.root_node, args.source_file, args.test_file, project_path, LOG_FILE_PATH)

populate_project_tree(project_tree, LOG_FILE_PATH)

prune_project_tree(project_tree)

# TODO: visualize the project_tree
