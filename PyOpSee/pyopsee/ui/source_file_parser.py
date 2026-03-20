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

        MAX_LINES = 10
        
        for function in all_functions:
            lineno = function.lineno
            end_lineno = function.end_lineno

            if lineno < 1:
                raise ValueError("Invalid start line no: {lineno}")

            if end_lineno < lineno:
                raise ValueError("Invalid range: {end_lineno} < {lineno}")

            if end_lineno > total_lines:
                raise ValueError("Invalid end line no: {end_lineno}")

            # Cap the range to MAX_LINES
            capped_end_lineno = min(end_lineno, lineno + MAX_LINES - 1)

            for line_number in range(lineno, capped_end_lineno + 1):
                line_text = source_lines[line_number - 1].rstrip("\n")
                parsed_lines[line_number] = line_text

        return dict(sorted(parsed_lines.items()))
