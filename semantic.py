from ast_nodes import Assignment, Reassignment, Function, ClassDef, Import


class SemanticAnalyzer:
    def __init__(self):
        self.errors = []
        self.symbols = set()

    def analyze(self, statements):
        for statement in statements:
            self._visit(statement)
        return self.errors

    def _visit(self, statement):
        if isinstance(statement, Assignment):
            self.symbols.add(statement.name)
        elif isinstance(statement, Reassignment):
            if statement.name not in self.symbols:
                self.errors.append(f"name '{statement.name}' was not previously declared")
        elif isinstance(statement, Function):
            self.symbols.add(statement.name)
            for child in statement.body:
                self._visit(child)
        elif isinstance(statement, ClassDef):
            self.symbols.add(statement.name)
            for child in statement.body:
                self._visit(child)
