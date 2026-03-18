import pytest

from pyopsee.project_tree import Function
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

    functions = [
        Function(name="add", branches=[], lineno=1, end_lineno=3),
        Function(name="encode_token", branches=[], lineno=7, end_lineno=9),
    ]

    parsed = SourceFileParser.parse_file(str(file_path), functions)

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

    functions = [
        Function(name="add", branches=[], lineno=1, end_lineno=3),
        Function(name="encode_token", branches=[], lineno=4, end_lineno=9),
    ]

    parsed = SourceFileParser.parse_file(str(file_path), functions)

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

    functions = [
        Function(name="add", branches=[], lineno=1, end_lineno=5),
        Function(name="encode_token", branches=[], lineno=3, end_lineno=7),
    ]

    parsed = SourceFileParser.parse_file(str(file_path), functions)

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

    with pytest.raises(ValueError):
        SourceFileParser.parse_file(
            str(file_path),
            [Function(name="f", branches=[], lineno=2, end_lineno=1)],
        )

def test_parse_file_raises_for_out_of_bounds_lines(tmp_path):
    file_path = tmp_path / "sample.py"
    file_path.write_text("def f():\n    pass\n", encoding="utf-8")

    with pytest.raises(ValueError, match="Invalid start line no"):
        SourceFileParser.parse_file(
            str(file_path),
            [Function(name="f", branches=[], lineno=0, end_lineno=1)],
        )

    with pytest.raises(ValueError, match="Invalid end line no"):
        SourceFileParser.parse_file(
            str(file_path),
            [Function(name="f", branches=[], lineno=1, end_lineno=5)],
        )

