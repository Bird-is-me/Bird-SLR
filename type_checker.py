from ast_nodes import Assignment


class TypeChecker:
    def check(self, statements):
        types = {}
        for statement in statements:
            if isinstance(statement, Assignment) and statement.prefix:
                types[statement.name] = statement.prefix
        return types
