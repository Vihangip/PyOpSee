from pyopsee.project_tree import Function


class SourceFileParser:
    
    @staticmethod
    def parse_file(file_path: str, functions: list[Function]) -> dict[int, str]:
        
        with open(file_path, "r", encoding="utf-8") as source_file:
            source_lines = source_file.readlines()

        parsed_lines: dict[int, str] = {}
        total_lines = len(source_lines)

        for function in functions:
            lineno = function.lineno
            end_lineno = function.end_lineno

            if lineno < 1:
                raise ValueError("Invalid start line no: {lineno}")

            if end_lineno < lineno:
                raise ValueError("Invalid range: {end_lineno} < {lineno}")

            if end_lineno > total_lines:
                raise ValueError("Invalid end line no: {end_lineno}")

            for line_number in range(lineno, end_lineno + 1):
                line_text = source_lines[line_number - 1].rstrip("\n")
                parsed_lines[line_number] = line_text

        return dict(sorted(parsed_lines.items()))
