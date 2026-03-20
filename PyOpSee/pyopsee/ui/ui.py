import json
from pathlib import Path

from .source_file_parser import SourceFileParser
from ..project_tree import Module, Function, Class, Pass

file_path = Path("sample.py")

def setup():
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
            Function(name="helper", branches=[], lineno=1, end_lineno=2),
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
    return module

def main():
    module = setup()
    
    parsed = SourceFileParser.parse_file(str(file_path), module)

    with open("pyopsee/ui/coverage_template.html", "r") as f:
        coverage_template = f.read()
    
    coverage_updated = coverage_template.replace("{PY_CODE_DATA}", json.dumps([1, 2, 3]))

    with open("pyopsee/ui/coverage.html", "w+") as f:
        f.write(coverage_updated) # for user output (TODO determine how to display this to them)

    return

if __name__ == "__main__":
    main()