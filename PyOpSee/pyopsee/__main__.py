import argparse
import os
import time
import posixpath

from .constants import REPO_ROOT, LOG_DIR
from .project_tree import source_to_project_tree, prune_project_tree
from .log import add_logs
from .test_runner import run_tests, populate_project_tree
from .ui import ui


def parse_args():
    parser = argparse.ArgumentParser("pyopsee")
    parser.add_argument("source_file", help="The name of the source file under test.", type=str)
    parser.add_argument("project_dir", help="The name of the directory in project root containing the project to analyze", type=str)
    args = parser.parse_args()
    return args


def main():
    # add the epoch time (in seconds) to the end of the log
    log_file_path = posixpath.join(LOG_DIR, f"log_{int(time.time())}.csv")
    args = parse_args()

    project_path = posixpath.join(REPO_ROOT, args.project_dir)

    # these are currently a list to allow for easy switch to anaylzing entire projects
    source_files = [args.source_file]
    project_trees = []

    # create project trees and inject the logs for each source file under test
    for source_file_name in source_files:
        code_path = posixpath.join(project_path, source_file_name)
        with open(code_path, 'r') as file:
            code_text = file.read()
        # remove the .py suffix for the module name
        project_tree = source_to_project_tree((source_file_name).split('.')[0], code_text)
        project_trees.append(project_tree)
        add_logs(project_tree, log_file_path)

    if len(source_files) != len(project_trees):
        raise RuntimeError("Failed to parse one or more source file into a project tree")

    test_names = run_tests([t.root_node for t in project_trees], source_files, project_path, log_file_path)

    for tr in project_trees:
        populate_project_tree(tr, log_file_path)
        prune_project_tree(tr)

    # right now the visualization only supports individual project trees, but eventually should be able
    # to pass in a list of project trees
    ui.visualize(project_trees[0], test_names, posixpath.join(project_path, source_files[0])) # handles windows paths and replaces them with POSIX-paths

main()
