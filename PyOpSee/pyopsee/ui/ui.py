import json
from pathlib import Path
import os
import webbrowser

from .project_tree_parser import parse_project_tree
from .source_file_parser import SourceFileParser
from ..project_tree import Branch, Module, Function, Class, Pass
from ..constants import DEFAULT_DEMO_PROJECT_NAME, REPO_ROOT

def visualize(module: Module, test_names: list, src_file_path: str):
    parsed_py_code = SourceFileParser.parse_file(src_file_path, module)
    parsed_tests, parsed_tree = parse_project_tree(module, test_names)
    parsed_tree_dict = parsed_tree.to_dict()

    parent_dir = os.path.dirname(os.path.abspath(__file__))
    with open(f"{parent_dir}/coverage_template.html", "r") as f: # TODO let this be better read in (better path)
        coverage_template = f.read()
    
    coverage_template = coverage_template.replace("{PY_CODE_DATA}", json.dumps(parsed_py_code))
    coverage_template = coverage_template.replace("{TESTS_META_DATA}", json.dumps([test.to_dict() for test in parsed_tests]))
    coverage_template = coverage_template.replace("{TEST_COVERAGE_META_DATA}", json.dumps(parsed_tree_dict.get("test_coverage")))
    coverage_template = coverage_template.replace("{ID_TO_LINE_MAP_DATA}", json.dumps(parsed_tree_dict.get("id_to_line")))
    coverage_template = coverage_template.replace("{CLASSES_META_DATA}", json.dumps(parsed_tree_dict.get("classes")))
    coverage_template = coverage_template.replace("{FUNCTIONS_META_DATA}", json.dumps(parsed_tree_dict.get("functions")))

    coverage_html_file_path = os.path.abspath(os.path.join(f"{REPO_ROOT}/{DEFAULT_DEMO_PROJECT_NAME}", "coverage.html"))
    url = 'file://' + coverage_html_file_path
    
    with open(coverage_html_file_path, "w+") as f:
        f.write(coverage_template)

    webbrowser.open_new_tab(url)
    # TODO determine if we want to print something to user or store coverage html in different spot?
    return

def _setup():
    tests = ["fake::fake_class::fake_test"]
    
    module = Module(
        name="sample",
        functions=[
            Function(name="helper", branches=[
                Branch(branch_id="01",
                       hit_test_names=["fake::fake_class::fake_test"], # TODO confirm how the test name will be passed through - Daven's PR should have this
                       branch_body=[Pass()],
                       is_implicit_else=False,
                       line_to_annotate=1,)],
                lineno=1, end_lineno=2),
        ],
        classes=[
            Class(
                name="MyClass",
                methods=[
                    Function(name="method", branches=[], lineno=5, end_lineno=6),
                ],
            )
        ],
        root_node=Pass(),
    )
    return module, tests

def main():
    file_path = Path("../demo_project/source.py") # TODO this will be passed in from Daven's code
    module, tests = _setup()
    visualize(module, tests, str(file_path))

if __name__ == "__main__":
    main()