from pyopsee.project_tree import Module

class SourceFileParser:
    
    @staticmethod
    def parse_file(file_path: str, module: Module) -> dict[int, str]:
      
        with open(file_path, "r", encoding="utf-8") as source_file:
            source_lines = source_file.readlines()

        parsed_lines: dict[int, str] = {}
        total_lines = len(source_lines)

        # Collect both top-level functions and class methods
        all_functions = []
        all_functions.extend(module.functions)
        for cls in module.classes:
            all_functions.extend(cls.methods)
        
        for function in all_functions:
            lineno = function.lineno
            end_lineno = function.end_lineno

            if lineno < 1 or end_lineno < lineno or end_lineno > total_lines:
                continue

            for line_number in range(lineno, end_lineno + 1):
                line_text = source_lines[line_number - 1].rstrip("\n")
                parsed_lines[line_number] = line_text

        return dict(sorted(parsed_lines.items()))
