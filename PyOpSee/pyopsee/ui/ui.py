import json
from pathlib import Path

from .project_tree_parser import parse_project_tree
from .source_file_parser import SourceFileParser
from ..project_tree import Branch, Module, Function, Class, Pass

file_path = Path("sample.py")

def setup():
    tests = ["fake::fake_class::fake_test"]
    file_path.write_text(
        "def helper():\n"
        "    return 42\n"
        "\n"
        "class MyClass:\n"
        "    def method(self):\n"
        "        return helper()\n",
        encoding="utf-8",
    )

    module = Module(
        name="sample",
        functions=[
            Function(name="helper", branches=[
                Branch(branch_id="01",
                       hit_test_names=["fake::fake_class::fake_test"], # TODO confirm how the test name will be passed through? This would not work for association, may need to parse to ID?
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
    module, tests = setup()
    
    parsed_py_code = SourceFileParser.parse_file(str(file_path), module)
    parsed_tests, parsed_tree = parse_project_tree(module, tests)
    parsed_tree_dict = parsed_tree.to_dict()
    print(parsed_tree_dict.keys())
    print(parsed_tree_dict)

    with open("pyopsee/ui/coverage_template.html", "r") as f:
        coverage_template = f.read()
    
    coverage_template = coverage_template.replace("{PY_CODE_DATA}", json.dumps(parsed_py_code))
    coverage_template = coverage_template.replace("{TESTS_META_DATA}", json.dumps([test.to_dict() for test in parsed_tests]))
    coverage_template = coverage_template.replace("{TEST_COVERAGE_META_DATA}", json.dumps(parsed_tree_dict.get("test_coverage")))
    coverage_template = coverage_template.replace("{ID_TO_LINE_MAP_DATA}", json.dumps(parsed_tree_dict.get("id_to_line")))
    coverage_template = coverage_template.replace("{CLASSES_META_DATA}", json.dumps(parsed_tree_dict.get("classes")))
    coverage_template = coverage_template.replace("{FUNCTIONS_META_DATA}", json.dumps(parsed_tree_dict.get("functions")))

    with open("pyopsee/ui/coverage.html", "w+") as f:
        f.write(coverage_template) # for user output (TODO determine how to display this to them)

    return

if __name__ == "__main__":
    main()