from dataclasses import dataclass, field

from pyopsee.project_tree import Module, Function

TOP_LEVEL_CLASS_NAME = "Top Level Functions"
TOP_LEVEL_TEST_NAME = "Top Level Tests"


@dataclass
class ParsedClass:
    """
    size: number of lines of code in non-trivial class methods
    num_branches: number of branches in class (in all methods in class)
    """
    size: int
    num_branches: int


@dataclass
class ParsedModule:
    """
    size: number of lines of code in non-trivial class methods in module
    num_branches: number of branches in module
    classes: list of class names within the module TODO confirm whether we should include top level functions as a class name here?
    """
    size: int
    num_branches: int
    classes: list[str]


@dataclass
class ParsedFunction:
    """
    size: number of lines of code in function (end_line - start_line + 1)
    num_branches: number of branches in function (including implicit else branches)
    start_line: line number of first line of function definition
    end_line: line number of last line of function definition
    """
    size: int
    num_branches: int
    start_line: int
    end_line: int


@dataclass
class ParsedTest:
    """
    id: unique string identifier for test (created using monotonically increasing integer)
    name: name of test function
    group: name of test class (or "Top Level Functions" if test is not in a class)
    """
    id: int
    name: str
    group: str


@dataclass
class ClassCoverage:
    """
    all_branch_hit_ids: list of branch ids hit in all functions in class
    functions: dict mapping function name to list of branch ids hit in that function
    """
    all_branch_hit_ids: list[str] = field(default_factory=list)
    functions: dict[str, list[str]] = field(default_factory=dict)


@dataclass
class ParsedTreeCoverage:
    """
    classes: dict mapping unique class name to ParsedClass data where unique class name is <module_name>.<class_name>
    functions: dict mapping unique function name to ParsedFunction data where unique function name is <module_name>.<class_name>.<function_name>
    modules: dict mapping module name to ParsedModule data
    test_coverage: dict mapping test id to dict mapping class name to ClassCoverage data for that test
    id_to_line: dict mapping branch id to line number to annotate for that branch (useful for UI parsing with implicit else branches)
    implicit_branch_ids: list of branch ids corresponding to implicit else branches
    """
    classes: dict[str, ParsedClass] = field(default_factory=dict)
    functions: dict[str, ParsedFunction] = field(default_factory=dict)
    modules: dict[str, ParsedModule] = field(default_factory=dict)
    test_coverage: dict[str, dict[str, dict[str, ClassCoverage]]] = field(default_factory=dict)
    id_to_line: dict[str, int] = field(default_factory=dict)
    implicit_branch_ids: list[str] = field(default_factory=list)


def parse_project_trees(project_trees: list[Module], test_names: list) -> tuple[list[ParsedTest], ParsedTreeCoverage]:
    tests, test_name_to_id = _parse_test_data(test_names)
    parsed_tree_coverage = _parse_test_coverage_data(project_trees, test_name_to_id)
    return tests, parsed_tree_coverage
    

def _parse_test_data(test_names: list) -> tuple[list, dict[str, str]]:
    """ parse test_names (list of test names in the format "test_source::TestClass::test_method") into ParsedTest objects
        and create mapping from test name to test id for TestCoverage parsing."""
    test_data = list()
    test_name_to_id = dict()
    test_id = 0
    for test_name in test_names:
        (_, class_name, func_name) = test_name.split("::")
        if class_name == func_name:
            # if equal, then the test is top-level and not in a class
            class_name = TOP_LEVEL_TEST_NAME
        str_test_id = str(test_id)
        test_data.append(ParsedTest(str_test_id, func_name, class_name))
        test_name_to_id[test_name] = str_test_id
        test_id += 1

    return test_data, test_name_to_id


def _parse_function_coverage(module_name: str, class_name: str, function: Function, parsed_tree_coverage: ParsedTreeCoverage,
                             test_name_to_id: dict):
    """
    parse branch coverage information for the given function, updates parsed_tree_coverage in place by
    adding function metadata to the functions dict, aggregating function data to the class dict
    and updating branch hit data into the test_coverage dict.
    also updates the id_to_line mapping for branch annotations (required by UI).
    """
    function_name = function.name
    function_key = f"{module_name}.{class_name}.{function.name}"
    class_key = f"{module_name}.{class_name}"
    function_lines = function.end_lineno - function.lineno + 1
    function_branches = function.branches

    parsed_tree_coverage.functions[function_key] = ParsedFunction(function_lines, len(function_branches),
                                                                  function.lineno, function.end_lineno)
    parsed_tree_coverage.classes[class_key].size += function_lines
    parsed_tree_coverage.classes[class_key].num_branches += len(function_branches)
    parsed_tree_coverage.modules[module_name].size += function_lines
    parsed_tree_coverage.modules[module_name].num_branches += len(function_branches)

    branch_ids = list()
    test_to_branch_ids = dict()
    for branch in function_branches:
        branch_id = branch.branch_id
        parsed_tree_coverage.id_to_line.setdefault(branch_id, branch.line_to_annotate)
        branch_ids.append(branch_id)
        if branch.is_implicit_else and not (branch_id in parsed_tree_coverage.implicit_branch_ids):
            parsed_tree_coverage.implicit_branch_ids.append(branch_id)

        for test_name in branch.hit_test_names:
            test_id = test_name_to_id[test_name]
            test_to_branch_ids.setdefault(test_id, list()).append(branch_id)

    test_coverage = parsed_tree_coverage.test_coverage
    for test_id, hit_branch_ids in test_to_branch_ids.items():
        test_coverage.setdefault(test_id, dict())
        test_coverage[test_id].setdefault(module_name, dict())
        test_coverage[test_id][module_name].setdefault(class_name, ClassCoverage())

        class_coverage = test_coverage[test_id][module_name][class_name]
        class_coverage.all_branch_hit_ids.extend(hit_branch_ids)
        class_coverage.functions.setdefault(function_name, list())
        class_coverage.functions[function_name].extend(hit_branch_ids)


def _parse_test_coverage_data(project_trees: list[Module], test_name_to_id: dict) -> ParsedTreeCoverage:
    """
    parse all test coverage data from project tree into ParsedTreeCoverage data structure.
    calls _parse_function_coverage for each function in project tree to aggregate coverage data into parsed_tree_coverage object.
    """
    parsed_tree_coverage = ParsedTreeCoverage()
    for project_tree in project_trees:
        module_name = project_tree.name
        parsed_tree_coverage.modules[module_name] = ParsedModule(0, 0, [])
        if project_tree.functions:  # there are top level functions
            parsed_tree_coverage.classes[f"{module_name}.{TOP_LEVEL_CLASS_NAME}"] = ParsedClass(0, 0)
            parsed_tree_coverage.modules[module_name].classes.append(TOP_LEVEL_CLASS_NAME)
            for function in project_tree.functions:
                _parse_function_coverage(module_name, TOP_LEVEL_CLASS_NAME, function, parsed_tree_coverage, test_name_to_id)

        for entry in project_tree.classes:
            class_name = entry.name
            parsed_tree_coverage.classes[f"{module_name}.{class_name}"] = ParsedClass(0, 0)
            parsed_tree_coverage.modules[module_name].classes.append(class_name)
            for function in entry.methods:
                _parse_function_coverage(module_name, class_name, function, parsed_tree_coverage, test_name_to_id)

    return parsed_tree_coverage
