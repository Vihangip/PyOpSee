import json

TOP_LEVEL_CLASS_NAME = "Top-Level-Functions"

# TODO try without IDs first, then refactor to add them in?

class ProjectTreeParser:
    tests : dict
    test_coverage : dict
    classes : dict
    functions : dict
    branch_totals : dict # TODO deal with this
    
    def __init__(self, project_tree:str, test_names:list):
        self.classes = dict()
        self.functions = dict()
        self._generate_test_data(test_names)
        self._generate_test_coverage_data(json.loads(project_tree))
    
    def _generate_test_data(self, test_names):
        # entry: {id:"t01", name:"test_name"},
        # TODO waiting for list of tests from Daven
        self.tests = dict()
        return
    
    def _parse_function_coverage(self, class_name, function):
        function_name = function["name"]
        function_start = function["lineno"]
        function_end = function["end_lineno"]
        function_lines = function_end-function_start # TODO confirm end - start will give right num lines
        self.functions[(class_name, function_name)] = function_lines
        self.classes[class_name] += function_lines

        for branch in function["branches"]:
            hit_test_names = branch["hit_test_names"]
            is_implicit_else = branch["is_implicit_else"]
            line_to_annotate = branch["line_to_annotate"]
            for test in hit_test_names:
                self.test_coverage.setdefault(test, dict())
                self.test_coverage[test].setdefault(class_name, dict())
                self.test_coverage[test][class_name].setdefault(function_name, dict())
                self.test_coverage[test][class_name].setdefault("all_branch_hit_lines", list())
                self.test_coverage[test][class_name][function_name].setdefault("branch_hit_lines", dict())
                self.test_coverage[test][class_name][function_name].setdefault("lines", function_lines)
                self.test_coverage[test][class_name][function_name]["branch_hit_lines"][line_to_annotate] = { "is_implicit_else": is_implicit_else}
                self.test_coverage[test][class_name]["all_branch_hit_lines"].append(line_to_annotate)
    
    def _generate_test_coverage_data(self, project_tree): # expecting project_tree as JSON string
        # need to handle top level functions
        # need to handle classes and methods in classes
        if project_tree["functions"]: # there are top level functions
            self.classes[TOP_LEVEL_CLASS_NAME] = 0 # this is counter for num lines in class?
            for function in project_tree["functions"]:
                self._parse_function_coverage(TOP_LEVEL_CLASS_NAME, function)
        
        for entry in project_tree["classes"]:
            class_name = entry["name"]
            self.classes[class_name] = 0
            for function in entry["methods"]:
                self._parse_function_coverage(class_name, function)
                    
    # TODO tests meta (test ID to test name)
    def get_tests(self):
        return self.tests

    # TODO test coverage 
    def get_coverage_by_test(self):
        return self.test_coverage

    # TODO branch totals (class/ method ID to total non-trivial method lines)
    def get_total_contained_branches(self):
        return self.branch_totals

    # TODO class and method names (with generated IDs? -> can confirm we need these)
    def get_classes_and_methods(self):
        return self.classes, self.functions
