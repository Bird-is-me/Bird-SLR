import re
from errors import SyntaxError


class Token:
    def __init__(self, kind, value, line, column):
        self.kind = kind
        self.value = value
        self.line = line
        self.column = column

    def __repr__(self):
        return f"Token({self.kind}, {self.value!r}, {self.line}, {self.column})"


KEYWORDS = {
    "if", "elif", "else", "while", "for", "in", "repeat", "break", "continue",
    "defb", "returnc", "returnA", "return", "class", "import", "frame", "end",
    "and", "or", "not", "True", "False", "None", "pass",
}


class Lexer:
    def __init__(self, source, filename="<bird>"):
        self.source = source
        self.filename = filename

    def tokenize(self):
        tokens = []
        lines = self.source.splitlines()
        for line_number, line in enumerate(lines, 1):
            if line.strip().startswith("#"):
                continue
            column = len(line) - len(line.lstrip(" \t"))
            if line.strip():
                tokens.append(Token("INDENT", line[:column].replace("\t", "    "), line_number, 1))
            i = column
            while i < len(line):
                char = line[i]
                if char.isspace():
                    i += 1
                    continue
                if char == "#":
                    break
                if char in ('"', "'"):
                    quote = char
                    start = i
                    i += 1
                    value = []
                    while i < len(line) and line[i] != quote:
                        if line[i] == "\\" and i + 1 < len(line):
                            escapes = {"n": "\n", "t": "\t", "r": "\r", "\\": "\\", '"': '"', "'": "'"}
                            i += 1
                            value.append(escapes.get(line[i], line[i]))
                        else:
                            value.append(line[i])
                        i += 1
                    if i >= len(line):
                        raise SyntaxError("unterminated string", self.filename, line_number, start + 1)
                    i += 1
                    tokens.append(Token("STRING", "".join(value), line_number, start + 1))
                    continue
                if char.isdigit():
                    start = i
                    while i < len(line) and (line[i].isdigit() or line[i] in ".eE+-"):
                        if i + 1 < len(line) and line[i] in "eE" and line[i + 1] in "+-":
                            i += 2
                        else:
                            i += 1
                    text = line[start:i]
                    try:
                        kind = "FLOAT" if "." in text or "e" in text.lower() else "INTEGER"
                        value = float(text) if kind == "FLOAT" else int(text)
                    except ValueError:
                        i = start + 1
                        continue
                    tokens.append(Token(kind, value, line_number, start + 1))
                    continue
                if char.isalpha() or char == "_":
                    start = i
                    i += 1
                    while i < len(line) and (line[i].isalnum() or line[i] == "_" or line[i] == "."):
                        i += 1
                    text = line[start:i]
                    kind = "KEYWORD" if text in KEYWORDS else "NAME"
                    tokens.append(Token(kind, text, line_number, start + 1))
                    continue
                two = line[i:i+2]
                if two in ("==", "!=", "<=", ">=", "//", "**"):
                    tokens.append(Token("OP", two, line_number, i + 1))
                    i += 2
                    continue
                if char in "=+-*/%<>!":
                    tokens.append(Token("OP", char, line_number, i + 1))
                    i += 1
                    continue
                if char in "{}[](),:":
                    tokens.append(Token(char, char, line_number, i + 1))
                    i += 1
                    continue
                raise SyntaxError(f"unexpected character {char!r}", self.filename, line_number, i + 1)
            tokens.append(Token("NEWLINE", "\n", line_number, len(line) + 1))
        tokens.append(Token("EOF", None, len(lines) + 1, 1))
        return tokens
