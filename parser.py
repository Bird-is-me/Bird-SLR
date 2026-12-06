import ast
from ast_nodes import *
from lexer import Lexer
from errors import SyntaxError as BirdSyntaxError


PREFIXES = {"s": "string", "n": "integer", "f": "float", "nx": "nx", "tf": "boolean"}


class Parser:
    def __init__(self, source, filename="<bird>"):
        self.source = source
        self.filename = filename
        self.lines = source.splitlines()

    def _error(self, line, description):
        raise BirdSyntaxError(description, self.filename, line)

    def _expression(self, text, line):
        if not text.strip():
            self._error(line, "missing expression")
        try:
            return ast.parse(text.strip(), mode="eval").body
        except SyntaxError as error:
            self._error(line, f"invalid expression: {error.msg}")

    def _body(self, index):
        if index >= len(self.lines):
            return [], index
        header_indent = len(self.lines[index]) - len(self.lines[index].lstrip(" "))
        body = []
        index += 1
        while index < len(self.lines):
            raw = self.lines[index]
            if not raw.strip():
                index += 1
                continue
            indent = len(raw) - len(raw.lstrip(" "))
            if indent <= header_indent:
                break
            node, index = self._statement(index)
            if node is not None:
                body.append(node)
        return body, index

    def _statement(self, index):
        line_number = index + 1
        raw = self.lines[index]
        text = raw.strip()
        if not text or text.startswith("#"):
            return None, index + 1

        if text.startswith("list "):
            rest = text[5:].strip()
            if "=" not in rest:
                self._error(line_number, "use 'list name = [...]'")
            name, expression = rest.split("=", 1)
            name = name.strip()
            if not name.isidentifier():
                self._error(line_number, "invalid list name")
            value = self._expression(expression, line_number)
            return Assignment(name, None, ast.Call(func=ast.Name(id="list", ctx=ast.Load()), args=[value], keywords=[])), index + 1

        if text.startswith("snx "):
            rest = text[4:].strip()
            if "=" not in rest:
                self._error(line_number, "use 'snx name = {...}'")
            name, expression = rest.split("=", 1)
            name = name.strip()
            if not name.isidentifier():
                self._error(line_number, "invalid dictionary name")
            value = self._expression(expression, line_number)
            return Assignment(name, None, ast.Call(func=ast.Name(id="snx", ctx=ast.Load()), args=[value], keywords=[])), index + 1

        if text.startswith("let "):
            rest = text[4:].strip()
            if "=" not in rest:
                self._error(line_number, "use 'let name = expression'")
            name, expression = rest.split("=", 1)
            name = name.strip()
            if not name.isidentifier():
                self._error(line_number, "invalid variable name")
            value = self._expression(expression, line_number)
            return Assignment(name, None, value), index + 1

        for prefix in ("s", "n", "f", "nx", "tf"):
            head = prefix + " "
            if text.startswith(head):
                rest = text[len(head):].strip()
                if "=" not in rest:
                    self._error(line_number, f"use '{prefix} name = expression'")
                name, expression = rest.split("=", 1)
                name = name.strip()
                if not name.isidentifier():
                    self._error(line_number, "invalid variable name")
                return Assignment(name, prefix, self._expression(expression, line_number)), index + 1

        if text.startswith("v."):
            rest = text[2:].strip()
            if "=" not in rest:
                self._error(line_number, "use 'v.name = expression'")
            name, expression = rest.split("=", 1)
            name = name.strip()
            if not name.isidentifier():
                self._error(line_number, "invalid local variable name")
            return Assignment(name, None, self._expression(expression, line_number)), index + 1

        if "=" in text:
            left, expression = text.split("=", 1)
            left = left.strip()
            if "." in left:
                target, name = left.rsplit(".", 1)
                target = target.strip()
                name = name.strip()
                if target.isidentifier() and name.isidentifier():
                    return AttributeAssignment(target, name, self._expression(expression, line_number)), index + 1

        if "=" in text:
            left, expression = text.split("=", 1)
            left = left.strip()
            if left.isidentifier():
                return Assignment(left, None, self._expression(expression, line_number)), index + 1

        if text.startswith("set "):
            rest = text[4:].strip()
            if "=" not in rest:
                self._error(line_number, "use 'set name = expression'")
            name, expression = rest.split("=", 1)
            name = name.strip()
            if not name.isidentifier():
                self._error(line_number, "invalid variable name")
            return Reassignment(name, self._expression(expression, line_number)), index + 1

        if text.startswith("print"):
            if text == "print":
                values = []
            else:
                rest = text[5:].strip()
                if rest.startswith("(") and rest.endswith(")"):
                    rest = rest[1:-1].strip()
                values = [self._expression(part.strip(), line_number) for part in rest.split(",") if part.strip()] if rest else []
            return Print(values), index + 1

        if text.startswith("input"):
            rest = text[5:].strip()
            if rest.startswith("(") and rest.endswith(")"):
                rest = rest[1:-1].strip()
            parts = rest.split("=", 1)
            left = parts[0].strip()
            if left.startswith("n "):
                prefix, name = "n", left[2:].strip()
            elif left.startswith("f "):
                prefix, name = "f", left[2:].strip()
            elif left.startswith("s "):
                prefix, name = "s", left[2:].strip()
            elif left.startswith("nx "):
                prefix, name = "nx", left[2:].strip()
            elif left.startswith("tf "):
                prefix, name = "tf", left[2:].strip()
            else:
                prefix, name = None, left
            if not name.isidentifier():
                self._error(line_number, "invalid input variable name")
            prompt = self._expression(parts[1], line_number) if len(parts) == 2 else None
            return Input(name, prefix, prompt), index + 1

        if text.startswith("if ") and text.endswith(":"):
            condition = self._expression(text[3:-1], line_number)
            body, index = self._body(index)
            elifs = []
            else_body = []
            while index < len(self.lines):
                current = self.lines[index].strip()
                if current.startswith("elif ") and current.endswith(":"):
                    elif_line = index + 1
                    elifs.append((self._expression(current[5:-1], elif_line),))
                    elif_body, index = self._body(index)
                    elifs[-1] = (elifs[-1][0], elif_body)
                elif current == "else:":
                    else_body, index = self._body(index)
                else:
                    break
            return If(condition, body, elifs, else_body), index

        if text.startswith("while ") and text.endswith(":"):
            condition = self._expression(text[6:-1], line_number)
            body, index = self._body(index)
            return While(condition, body), index

        if text.startswith("for ") and text.endswith(":"):
            declaration = text[4:-1].strip()
            if " in " not in declaration:
                self._error(line_number, "use 'for name in expression:'")
            name, iterable = declaration.split(" in ", 1)
            name = name.strip()
            if not name.isidentifier():
                self._error(line_number, "invalid loop variable")
            body, index = self._body(index)
            return For(name, self._expression(iterable, line_number), body), index

        if text.startswith("repeat ") and text.endswith(":"):
            count = self._expression(text[7:-1], line_number)
            body, index = self._body(index)
            return Repeat(count, body), index

        if text in ("break", "continue"):
            return (Break() if text == "break" else Continue()), index + 1

        if text.startswith("defb "):
            declaration = text[5:].strip().rstrip(":")
            name, params = declaration, []
            if "(" in declaration and declaration.endswith(")"):
                name, param_text = declaration[:-1].split("(", 1)
                params = [item.strip() for item in param_text.split(",") if item.strip()]
            if not name.isidentifier():
                self._error(line_number, "invalid function name")
            body, index = self._body(index)
            return Function(name.strip(), params, body), index

        if text.startswith("defb ") and text.endswith(":"):
            declaration = text[5:-1].strip()
            name = declaration.rstrip("(").strip()
            params = []
            body, index = self._body(index)
            return Function(name, params, body), index

        if text.startswith("returnA "):
            return Return(self._expression(text[8:], line_number), True), index + 1
        if text.startswith("returnc "):
            return Return(self._expression(text[8:], line_number), False), index + 1
        if text.startswith("return "):
            return Return(self._expression(text[7:], line_number), False), index + 1

        if text.startswith("class ") and text.endswith(":"):
            name = text[6:-1].strip()
            if not name.isidentifier():
                self._error(line_number, "invalid class name")
            body, index = self._body(index)
            return ClassDef(name, body), index

        if text.startswith("import "):
            rest = text[7:].strip()
            parts = rest.split()
            module = parts[0]
            alias = parts[2] if len(parts) == 3 and parts[1] == "as" else None
            return Import(module, alias), index + 1

        if text == "frame:" or text == "frame":
            body, index = self._body(index)
            return Frame(body), index

        if text == "debug":
            return Expression(ast.parse("debug()", mode="eval").body), index + 1
        if text == "count(1)" or text.startswith("count("):
            rest = text[5:].strip()
            if rest.startswith("(") and rest.endswith(")"):
                rest = rest[1:-1]
            return Expression(ast.parse(f"count({rest})", mode="eval").body), index + 1

        if text.endswith("="):
            self._error(line_number, "missing assignment value")

        return Expression(self._expression(text, line_number)), index + 1

    def parse(self):
        Lexer(self.source, self.filename).tokenize()
        statements = []
        index = 0
        while index < len(self.lines):
            node, index = self._statement(index)
            if node is not None:
                statements.append(node)
        return statements
