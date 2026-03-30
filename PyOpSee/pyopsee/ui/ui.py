import json
import webbrowser
from dataclasses import asdict
from pathlib import Path
import os

from .project_tree_parser import parse_project_tree
from .source_file_parser import SourceFileParser
from ..project_tree import Module

TEMPLATE_FILE_NAME = "coverage_template.html"
COVERAGE_FILE_NAME = "coverage.html"


def visualize(module: Module, test_names: list, src_file_path: str, project_root: str):
    parsed_py_code = SourceFileParser.parse_file(src_file_path, module)
    parsed_tests, parsed_tree = parse_project_tree(module, test_names)
    parsed_tree_dict = asdict(parsed_tree)

    parent_dir = os.path.dirname(__file__) 
    with open(os.path.join(parent_dir, TEMPLATE_FILE_NAME), "r", encoding="utf-8") as f:
        coverage_template = f.read()

    coverage_template = coverage_template.replace("{PY_CODE_DATA}", json.dumps(parsed_py_code))
    coverage_template = coverage_template.replace("{TESTS_META_DATA}",
                                                  json.dumps([asdict(test) for test in parsed_tests]))
    coverage_template = coverage_template.replace("{TEST_COVERAGE_META_DATA}",
                                                  json.dumps(parsed_tree_dict.get("test_coverage")))
    coverage_template = coverage_template.replace("{ID_TO_LINE_MAP_DATA}",
                                                  json.dumps(parsed_tree_dict.get("id_to_line")))
    coverage_template = coverage_template.replace("{CLASSES_META_DATA}", json.dumps(parsed_tree_dict.get("classes")))
    coverage_template = coverage_template.replace("{FUNCTIONS_META_DATA}",
                                                  json.dumps(parsed_tree_dict.get("functions")))
    coverage_template = coverage_template.replace("{IMPLICIT_BRANCH_ID_DATA}",
                                                  json.dumps(parsed_tree_dict.get("implicit_branch_ids")))

    coverage_html_file_path = os.path.join(project_root, COVERAGE_FILE_NAME)
    url = Path(coverage_html_file_path).resolve().as_uri()

    with open(coverage_html_file_path, "w+", encoding="utf-8") as f:
        f.write(coverage_template)
    webbrowser.open_new_tab(url)

    print("Coverage report generated here:", coverage_html_file_path)
    return
