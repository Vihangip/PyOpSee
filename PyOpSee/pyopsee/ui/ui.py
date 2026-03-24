import json
import posixpath
import webbrowser
from dataclasses import asdict
from pathlib import Path

from .project_tree_parser import parse_project_tree
from .source_file_parser import SourceFileParser
from ..constants import DEFAULT_DEMO_PROJECT_NAME, REPO_ROOT
from ..project_tree import Branch, Module, Function, Class, Pass


def visualize(module: Module, test_names: list, src_file_path: str):
    parsed_py_code = SourceFileParser.parse_file(src_file_path, module)
    parsed_tests, parsed_tree = parse_project_tree(module, test_names)
    parsed_tree_dict = asdict(parsed_tree)

    parent_dir = posixpath.dirname(
        __file__.replace("\\", "/").split(":")[-1])  # handles windows paths and replaces them with POSIX-paths
    with open(posixpath.join(parent_dir, "coverage_template.html"), "r", encoding="utf-8") as f:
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

    coverage_html_file_path = posixpath.join(REPO_ROOT, DEFAULT_DEMO_PROJECT_NAME, "coverage.html")
    print(coverage_html_file_path)
    url = Path(coverage_html_file_path).resolve().as_uri()

    with open(coverage_html_file_path, "w+", encoding="utf-8") as f:
        f.write(coverage_template)
    print(url)
    webbrowser.open_new_tab(
        url)  # TODO determine if we want to print something to user or store coverage html in different spot?
    return


def main():
    src_file_path = Path(
        "../demo_project/source.py")  # TODO this will be passed in from Daven's code (update once his PR is merged)
    tests = ["test_source::test_foo_one::test_foo_one", "test_source::test_foo_two::test_foo_two"]

    module = Module(
        name="sample",
        functions=[
            Function(name="foo", branches=[
                Branch(branch_id="0",
                       hit_test_names=["test_source::test_foo_one::test_foo_one"],
                       branch_body=[Pass()],
                       is_implicit_else=False,
                       line_to_annotate=2),
                Branch(branch_id="1",
                       hit_test_names=["test_source::test_foo_two::test_foo_two"],
                       branch_body=[Pass()],
                       is_implicit_else=False,
                       line_to_annotate=4),
                Branch(branch_id="2",
                       hit_test_names=[],
                       branch_body=[Pass()],
                       is_implicit_else=True,
                       line_to_annotate=4)],
                     lineno=1, end_lineno=7),
        ],
        classes=[
            Class(
                name="FakeClass",
                methods=[
                    Function(name="method", branches=[], lineno=1, end_lineno=2),
                ],
            )
        ],
        root_node=Pass(),
    )

    visualize(module, tests, str(src_file_path))


if __name__ == "__main__":
    main()
