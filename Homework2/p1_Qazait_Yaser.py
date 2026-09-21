# Yaser Qazait
# COP4045 - Homework 2
# Problem 1

import ast
import io
import os
import tokenize


def line_number(input_file: str, output_file: str) -> None:
    """Write a copy of a file with numbered lines."""
    try:
        if os.path.abspath(input_file) == os.path.abspath(output_file):
            raise ValueError("Input and output files must be different.")

        with open(input_file, "r", encoding="utf-8") as infile:
            lines = infile.readlines()

        with open(output_file, "w", encoding="utf-8") as outfile:
            for number, line in enumerate(lines, start=1):
                outfile.write(f"{number}. {line.rstrip(chr(10))}\n")

    except Exception as error:
        print(f"Error numbering file: {error}")
        raise


def parse_functions(filename: str) -> tuple:
    """Return function details sorted alphabetically by name."""
    try:
        with tokenize.open(filename) as infile:
            source = infile.read()

        tree = ast.parse(source)
        lines = source.splitlines(keepends=True)
        functions = []

        comments = {}
        tokens = tokenize.generate_tokens(io.StringIO(source).readline)

        for token in tokens:
            if token.type == tokenize.COMMENT:
                comments.setdefault(token.start[0], []).append(
                    (token.start[1], token.end[1])
                )

        for node in tree.body:
            if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                continue

            start = node.lineno
            end = node.end_lineno
            name = node.name

            signature = lines[start - 1]
            arguments = signature.split("(", 1)[1].rsplit(")", 1)[0]

            code_lines = []

            for number in range(start, end + 1):
                line = lines[number - 1]

                if not line.strip():
                    continue

                if number in comments:
                    for begin, finish in reversed(comments[number]):
                        line = line[:begin] + line[finish:]

                if line.strip():
                    code_lines.append(line.rstrip() + "\n")

            code = "".join(code_lines)
            functions.append((start, name, arguments, code))

        functions.sort(key=lambda item: item[1])
        return tuple(functions)

    except Exception as error:
        print(f"Error parsing file: {error}")
        raise


def main() -> None:
    """Test both functions using this source file."""
    filename = __file__
    output_file = filename + ".txt"

    print("Yaser Qazait - Homework 2 - Problem 1")

    print("\nProblem 1(a): Line Numbering")
    line_number(filename, output_file)
    print(f"Numbered file created: {output_file}")

    print("\nProblem 1(b): Parse Functions")
    results = parse_functions(filename)

    for line, name, arguments, code in results:
        print(f"\nLine: {line}")
        print(f"Function: {name}")
        print(f"Arguments: {arguments}")
        print("Code:")
        print(code)


if __name__ == "__main__":
    main()