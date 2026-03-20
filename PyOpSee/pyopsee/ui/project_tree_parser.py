from dataclasses import asdict, dataclass, field
import json
from pyopsee.project_tree import Module, Function

TOP_LEVEL_CLASS_NAME = "Top-Level-Functions"

@dataclass
class ParsedClass:
    size: int
    num_branches: int

@dataclass
class ParsedFunction:
    size: int
    num_branches: int
    start_line: int
    end_line: int

@dataclass
class ParsedTest:
    id: int
    name: str
    group: str

    def to_dict(self):
        return asdict(self)

@dataclass 
class ClassCoverage:
    all_branch_hit_ids: list[int] = field(default_factory=list)
    functions: dict[str, list[int]] = field(default_factory=dict)

@dataclass
class ParsedTreeCoverage:
    classes: dict[str, ParsedClass] = field(default_factory=dict)
    functions: dict[str, ParsedFunction] = field(default_factory=dict)
    test_coverage: dict[str, dict[str, ClassCoverage]] = field(default_factory=dict)
    id_to_line: dict[str, int] = field(default_factory=dict)

    def to_dict(self):
        return asdict(self)

def parse_project_tree(project_tree: Module, test_names: list) -> tuple[list[ParsedTest], ParsedTreeCoverage]:
    tests = _parse_test_data(test_names)
    parsed_tree_coverage = _parse_test_coverage_data(project_tree)
    return tests, parsed_tree_coverage

def _parse_test_data(test_names: list) -> dict:
    return [
        ParsedTest(test_id, func_name, class_name)
        for test_id, (_, class_name, func_name) in enumerate(
            t.split("::") for t in test_names
        )
    ]

def _parse_function_coverage(class_name, function: Function, parsed_tree_coverage: ParsedTreeCoverage):
    function_name = function.name
    function_key = f"{class_name}.{function.name}"
    function_lines = function.end_lineno-function.lineno + 1
    function_branches = function.branches

    parsed_tree_coverage.functions[function_key] = ParsedFunction(function_lines, len(function_branches), function.lineno, function.end_lineno)
    parsed_tree_coverage.classes[class_name].size += function_lines
    parsed_tree_coverage.classes[class_name].num_branches += len(function_branches)

    branch_ids = list()
    test_to_branch_ids = dict()
    for branch in function_branches:
        branch_id = branch.branch_id
        parsed_tree_coverage.id_to_line.setdefault(branch_id, branch.line_to_annotate)
        branch_ids.append(branch_id)

        for test in branch.hit_test_names: # TODO determine contents of hit test names -> will need to map to ID from this?
            test_to_branch_ids.setdefault(test, list()).append(branch_id)

    test_coverage = parsed_tree_coverage.test_coverage
    for test, hit_branch_ids in test_to_branch_ids.items():
        test_coverage.setdefault(test, dict())
        test_coverage[test].setdefault(class_name, ClassCoverage())
        
        class_coverage = test_coverage[test][class_name]
        class_coverage.all_branch_hit_ids.extend(hit_branch_ids)
        class_coverage.functions.setdefault(function_name, list())
        class_coverage.functions[function_name].extend(hit_branch_ids)
    
def _parse_test_coverage_data(project_tree: Module) -> ParsedTreeCoverage:
    parsed_tree_coverage = ParsedTreeCoverage()
    if project_tree.functions: # there are top level functions
        parsed_tree_coverage.classes[TOP_LEVEL_CLASS_NAME] = ParsedClass(0, 0)
        for function in project_tree.functions:
            _parse_function_coverage(TOP_LEVEL_CLASS_NAME, function, parsed_tree_coverage)
    
    for entry in project_tree.classes:
        class_name = entry.name
        parsed_tree_coverage.classes[class_name] = ParsedClass(0,0)
        for function in entry.methods:
            _parse_function_coverage(class_name, function, parsed_tree_coverage)

    return parsed_tree_coverage