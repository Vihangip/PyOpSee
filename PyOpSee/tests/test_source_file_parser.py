import pytest
from ast import Pass

from pyopsee.project_tree import Function, Module, Class
from pyopsee.ui.source_file_parser import SourceFileParser


def test_parse_file(tmp_path):
    file_path = tmp_path / "sample.py"
    file_path.write_text(
        "def add(a, b):\n"
        "    return a + b\n"
        "\n"
        "def encode_token(user_id):\n"
        "    payload = {\n"
        "        'sub': user_id,\n"
        "        'exp': datetime.utcnow()\n"
        "    }\n"
        "    return jwt.encode(payload, SECRET_KEY)\n",
        encoding="utf-8",
    )

    module = Module(
        name="sample",
        functions=[
            Function(name="add", branches=[], lineno=1, end_lineno=3),
            Function(name="encode_token", branches=[], lineno=7, end_lineno=9),
        ],
        classes=[],
        root_node=Pass(),
    )

    parsed = SourceFileParser.parse_file(str(file_path), module)

    assert parsed == {
        1: "def add(a, b):",
        2: "    return a + b",
        3: "",
        7: "        'exp': datetime.utcnow()",
        8: "    }",
        9: "    return jwt.encode(payload, SECRET_KEY)",
    }

def test_parse_file_all_lines(tmp_path):
    file_path = tmp_path / "sample.py"
    file_path.write_text(
        "def add(a, b):\n"
        "    return a + b\n"
        "\n"
        "def encode_token(user_id):\n"
        "    payload = {\n"
        "        'sub': user_id,\n"
        "        'exp': datetime.utcnow()\n"
        "    }\n"
        "    return jwt.encode(payload, SECRET_KEY)\n",
        encoding="utf-8",
    )

    module = Module(
        name="sample",
        functions=[
            Function(name="add", branches=[], lineno=1, end_lineno=3),
            Function(name="encode_token", branches=[], lineno=4, end_lineno=9),
        ],
        classes=[],
        root_node=Pass(),
    )

    parsed = SourceFileParser.parse_file(str(file_path), module)

    assert parsed == {
        1: "def add(a, b):",
        2: "    return a + b",
        3: "",
        4: "def encode_token(user_id):",
        5: "    payload = {",
        6: "        'sub': user_id,",
        7: "        'exp': datetime.utcnow()",
        8: "    }",
        9: "    return jwt.encode(payload, SECRET_KEY)",
    }

def test_parse_file_no_duplicate_lines(tmp_path):
    file_path = tmp_path / "sample.py"
    file_path.write_text(
        "def add(a, b):\n"
        "    return a + b\n"
        "\n"
        "def encode_token(user_id):\n"
        "    payload = {\n"
        "        'sub': user_id,\n"
        "        'exp': datetime.utcnow()\n"
        "    }\n"
        "    return jwt.encode(payload, SECRET_KEY)\n",
        encoding="utf-8",
    )

    module = Module(
        name="sample",
        functions=[
            Function(name="add", branches=[], lineno=1, end_lineno=5),
            Function(name="encode_token", branches=[], lineno=3, end_lineno=7),
        ],
        classes=[],
        root_node=Pass(),
    )

    parsed = SourceFileParser.parse_file(str(file_path), module)

    assert parsed == {
        1: "def add(a, b):",
        2: "    return a + b",
        3: "",
        4: "def encode_token(user_id):",
        5: "    payload = {",
        6: "        'sub': user_id,",
        7: "        'exp': datetime.utcnow()",
    }

def test_parse_file_raises_for_invalid_range(tmp_path):
    file_path = tmp_path / "sample.py"
    file_path.write_text("def f():\n    pass\n", encoding="utf-8")

    module = Module(
        name="sample",
        functions=[Function(name="f", branches=[], lineno=2, end_lineno=1)],
        classes=[],
        root_node=Pass(),
    )

    with pytest.raises(ValueError):
        SourceFileParser.parse_file(str(file_path), module)

def test_parse_file_raises_for_out_of_bounds_lines(tmp_path):
    file_path = tmp_path / "sample.py"
    file_path.write_text("def f():\n    pass\n", encoding="utf-8")

    module_invalid_start = Module(
        name="sample",
        functions=[Function(name="f", branches=[], lineno=0, end_lineno=1)],
        classes=[],
        root_node=Pass(),
    )

    module_invalid_end = Module(
        name="sample",
        functions=[Function(name="f", branches=[], lineno=1, end_lineno=5)],
        classes=[],
        root_node=Pass(),
    )

    with pytest.raises(ValueError, match="Invalid start line no"):
        SourceFileParser.parse_file(str(file_path), module_invalid_start)

    with pytest.raises(ValueError, match="Invalid end line no"):
        SourceFileParser.parse_file(str(file_path), module_invalid_end)

def test_parse_file_with_class_methods(tmp_path):
    file_path = tmp_path / "sample.py"
    file_path.write_text(
        "class Calculator:\n"
        "    def add(self, a, b):\n"
        "        return a + b\n"
        "\n"
        "    def subtract(self, a, b):\n"
        "        return a - b\n",
        encoding="utf-8",
    )

    module = Module(
        name="sample",
        functions=[],
        classes=[
            Class(
                name="Calculator",
                methods=[
                    Function(name="add", branches=[], lineno=2, end_lineno=3),
                    Function(name="subtract", branches=[], lineno=5, end_lineno=6),
                ],
            )
        ],
        root_node=Pass(),
    )

    parsed = SourceFileParser.parse_file(str(file_path), module)

    assert parsed == {
        2: "    def add(self, a, b):",
        3: "        return a + b",
        5: "    def subtract(self, a, b):",
        6: "        return a - b",
    }

def test_parse_file_with_mixed_functions_and_classes(tmp_path):
    file_path = tmp_path / "sample.py"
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

    parsed = SourceFileParser.parse_file(str(file_path), module)

    assert parsed == {
        1: "def helper():",
        2: "    return 42",
        5: "    def method(self):",
        6: "        return helper()",
    }

def test_parse_file_with_multiple_classes(tmp_path):
    file_path = tmp_path / "sample.py"
    file_path.write_text(
        "class ClassA:\n"
        "    def method_a(self):\n"
        "        pass\n"
        "\n"
        "class ClassB:\n"
        "    def method_b(self):\n"
        "        pass\n",
        encoding="utf-8",
    )

    module = Module(
        name="sample",
        functions=[],
        classes=[
            Class(
                name="ClassA",
                methods=[
                    Function(name="method_a", branches=[], lineno=2, end_lineno=3),
                ],
            ),
            Class(
                name="ClassB",
                methods=[
                    Function(name="method_b", branches=[], lineno=6, end_lineno=7),
                ],
            ),
        ],
        root_node=Pass(),
    )

    parsed = SourceFileParser.parse_file(str(file_path), module)

    assert parsed == {
        2: "    def method_a(self):",
        3: "        pass",
        6: "    def method_b(self):",
        7: "        pass",
    }


def test_parse_file_caps_at_max_10_lines(tmp_path):
    file_path = tmp_path / "sample.py"
    file_path.write_text(
        "def long_function():\n"  
        "    line2\n" 
        "    line3\n"  
        "    line4\n"  
        "    line5\n"  
        "    line6\n" 
        "    line7\n" 
        "    line8\n"  
        "    line9\n"
        "    line10\n"
        "    line11\n"
        "    line12\n"
        "    line13\n"
        "    line14\n"
        "    line15\n", 
        encoding="utf-8",
    )

    module = Module(
        name="sample",
        functions=[
            Function(name="long_function", branches=[], lineno=1, end_lineno=15),
        ],
        classes=[],
        root_node=Pass(),
    )

    parsed = SourceFileParser.parse_file(str(file_path), module)

    assert parsed == {
        1: "def long_function():",
        2: "    line2",
        3: "    line3",
        4: "    line4",
        5: "    line5",
        6: "    line6",
        7: "    line7",
        8: "    line8",
        9: "    line9",
        10: "    line10",
    }
    
    assert 11 not in parsed
    assert 15 not in parsed
