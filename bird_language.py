import ast
import shlex
from pathlib import Path


class BirdSyntaxError(SyntaxError):
    pass


def _expression(source, line_number):
    if not source.strip():
        raise BirdSyntaxError(f"Line {line_number}: missing expression")
    try:
        ast.parse(source.strip(), mode="eval")
    except SyntaxError as error:
        raise BirdSyntaxError(f"Line {line_number}: invalid expression: {error.msg}") from error
    return source.strip()


def transpile(source):
    lines = source.splitlines()
    output = ["import bird_slr", "from bird_slr import inputx, slr, time", ""]
    index = 0

    while index < len(lines):
        raw = lines[index]
        if not raw.strip() or raw.lstrip().startswith("#"):
            index += 1
            continue

        indent = len(raw) - len(raw.lstrip(" "))
        if indent % 4:
            raise BirdSyntaxError(f"Line {index + 1}: indentation must use 4 spaces")
        text = raw.strip()

        if text.startswith("let "):
            match = text[4:].split("=", 1)
            if len(match) != 2 or not match[0].strip().isidentifier():
                raise BirdSyntaxError(f"Line {index + 1}: use 'let name = expression'")
            name, expression = match[0].strip(), _expression(match[1], index + 1)
            output.append(" " * indent + f"{name} = {expression}")
        elif text.startswith("set "):
            match = text[4:].split("=", 1)
            if len(match) != 2 or not match[0].strip().isidentifier():
                raise BirdSyntaxError(f"Line {index + 1}: use 'set name = expression'")
            name, expression = match[0].strip(), _expression(match[1], index + 1)
            output.append(" " * indent + f"{name} = {expression}")
        elif text.startswith("print"):
            expression = text[5:].strip() if text.startswith("print ") else text[5:].strip()
            if expression.startswith("(") and expression.endswith(")"):
                expression = expression[1:-1].strip()
            expression = _expression(expression, index + 1)
            output.append(" " * indent + f"print({expression})")
        elif text.startswith("input "):
            parts = shlex.split(text)
            if len(parts) not in (2, 3):
                raise BirdSyntaxError(f"Line {index + 1}: use 'input name [prompt]'")
            name = parts[1]
            if not name.isidentifier():
                raise BirdSyntaxError(f"Line {index + 1}: invalid input variable name")
            prompt = repr(parts[2]) if len(parts) == 3 else "''"
            output.append(" " * indent + f"{name} = input({prompt})")
        elif text.startswith("elif ") and text.endswith(":"):
            expression = _expression(text[5:-1], index + 1)
            output.append(" " * indent + f"elif {expression}:")
        elif text == "else:":
            output.append(" " * indent + "else:")
        elif text.startswith("if ") and text.endswith(":"):
            expression = _expression(text[3:-1], index + 1)
            output.append(" " * indent + f"if {expression}:")
        elif text.startswith("while ") and text.endswith(":"):
            expression = _expression(text[6:-1], index + 1)
            output.append(" " * indent + f"while {expression}:")
        elif text.startswith("repeat ") and text.endswith(":"):
            expression = _expression(text[7:-1], index + 1)
            output.append(" " * indent + f"for _bird_index in range(int({expression})):")
        elif text.startswith("for ") and text.endswith(":"):
            output.append(" " * indent + "for " + text[4:-1] + ":")
        elif text.startswith("def ") and text.endswith(":"):
            signature = text[4:-1].strip()
            if "(" not in signature:
                raise BirdSyntaxError(f"Line {index + 1}: use 'def name(param):'")
            output.append(" " * indent + "def " + signature + ":")
        elif text.startswith("return "):
            expression = _expression(text[7:], index + 1)
            output.append(" " * indent + f"return {expression}")
        elif text == "pass":
            output.append(" " * indent + "pass")
        elif text == "break":
            output.append(" " * indent + "break")
        elif text == "continue":
            output.append(" " * indent + "continue")
        else:
            raise BirdSyntaxError(f"Line {index + 1}: unknown syntax: {text}")

        index += 1

    return "\n".join(output) + "\n"


def run_file(file_name):
    source = Path(file_name).read_text(encoding="utf-8")
    python_source = transpile(source)
    namespace = {"__name__": "__main__", "__file__": str(Path(file_name).resolve())}
    try:
        exec(compile(python_source, str(file_name), "exec"), namespace)
    except BirdSyntaxError:
        raise
    return namespace


def build_file(file_name, output_name=None):
    source_path = Path(file_name)
    output_path = Path(output_name or source_path.with_suffix(".py"))
    source = source_path.read_text(encoding="utf-8")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(transpile(source), encoding="utf-8")
    return output_path
