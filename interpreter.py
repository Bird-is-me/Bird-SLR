import ast
import builtins
import time

from ast_nodes import *
from errors import TypeError as BirdTypeError, NameError as BirdNameError, RuntimeError as BirdRuntimeError, ValueError as BirdValueError
from runtime import *


class Interpreter:
    def __init__(self, filename="<bird>", debug=False):
        self.filename = filename
        self.debug = debug
        self.globals = Environment()
        self.environment = self.globals
        self._install_builtins()

    def _install_builtins(self):
        builtins_map = {
            "print": self.bird_print,
            "input": self.bird_input,
            "wait": lambda seconds=0: time.sleep(float(seconds)),
            "waitm": lambda milliseconds=0: time.sleep(float(milliseconds) / 1000),
            "waith": lambda hours=0: time.sleep(float(hours) * 3600),
            "count": count,
            "debug": lambda *args: (print("BIRD DEBUG:", *args) if self.debug else None),
            "derror": lambda message="": (_ for _ in ()).throw(BirdRuntimeError(str(message))),
            "inf": float("inf"),
            "bin": encode_bin,
            "base32": encode_base32,
            "base64": encode_base64,
            "unbase32": decode_base32,
            "unbase64": decode_base64,
            "rloop": self.rloop,
            "list": BirdList,
            "snx": lambda entries=None: BirdDictionary(entries or {}),
        }
        for name, value in builtins_map.items():
            self.globals.define(name, value)

    def bird_print(self, *values):
        print(*values)
        return None

    def bird_input(self, prompt=""):
        return builtins.input(prompt)

    def rloop(self, input_value, time_value=None, timeout=None):
        start = time.time()
        limit = float(timeout) if timeout is not None else float("inf")
        while time.time() - start < limit:
            yield input_value

    def execute(self, statements):
        try:
            return self._execute_block(statements, self.environment)
        except ReturnSignal as signal:
            return signal.value

    def _execute_block(self, statements, environment):
        previous = self.environment
        self.environment = environment
        try:
            for statement in statements:
                self._execute(statement)
        finally:
            self.environment = previous

    def _execute(self, node):
        if isinstance(node, Assignment):
            value = validate(node.prefix, self.evaluate(node.value))
            self.environment.define(node.name, value)
        elif isinstance(node, AttributeAssignment):
            target = self.environment.get(node.target)
            target.attributes[node.name] = self.evaluate(node.value)
        elif isinstance(node, Reassignment):
            value = self.evaluate(node.value)
            old = self.environment.get(node.name)
            if isinstance(old, BirdValue):
                old.value = validate(old.prefix, value).value if isinstance(value, BirdValue) else validate(old.prefix, value).value
            else:
                self.environment.set(node.name, value)
        elif isinstance(node, Print):
            values = [self.evaluate(value) for value in node.values]
            print(*values)
        elif isinstance(node, Input):
            prompt = self.evaluate(node.prompt) if node.prompt is not None else ""
            value = builtins.input(str(prompt))
            self.environment.define(node.name, validate(node.prefix, value))
        elif isinstance(node, Expression):
            self.evaluate(node.value)
        elif isinstance(node, If):
            if self._truthy(self.evaluate(node.condition)):
                self._execute_block(node.body, Environment(self.environment))
            else:
                chosen = False
                for condition, body in node.elifs:
                    if self._truthy(self.evaluate(condition)):
                        self._execute_block(body, Environment(self.environment))
                        chosen = True
                        break
                if not chosen:
                    self._execute_block(node.else_body, Environment(self.environment))
        elif isinstance(node, While):
            while self._truthy(self.evaluate(node.condition)):
                try:
                    self._execute_block(node.body, Environment(self.environment))
                except BreakSignal:
                    break
                except ContinueSignal:
                    continue
        elif isinstance(node, For):
            iterable = self.evaluate(node.iterable)
            try:
                iterator = iter(iterable)
            except TypeError:
                raise BirdTypeError("for iterable must be a collection")
            for item in iterator:
                scope = Environment(self.environment)
                scope.define(node.variable, item)
                try:
                    self._execute_block(node.body, scope)
                except BreakSignal:
                    break
                except ContinueSignal:
                    continue
        elif isinstance(node, Repeat):
            count_value = int(self.evaluate(node.count))
            for _ in range(count_value):
                try:
                    self._execute_block(node.body, Environment(self.environment))
                except BreakSignal:
                    break
                except ContinueSignal:
                    continue
        elif isinstance(node, Break):
            raise BreakSignal()
        elif isinstance(node, Continue):
            raise ContinueSignal()
        elif isinstance(node, Return):
            value = self.evaluate(node.value) if node.value is not None else None
            raise ReturnSignal(value, node.aggregate)
        elif isinstance(node, Function):
            self.environment.define(node.name, BirdFunction(node.name, node.params, node.body, self.environment))
        elif isinstance(node, ClassDef):
            self.environment.define(node.name, BirdClass(node.name, node.body))
        elif isinstance(node, Import):
            self._import_module(node.module, node.alias)
        elif isinstance(node, Frame):
            for statement in node.body:
                self._execute(statement)
        elif isinstance(node, MethodStatement):
            target = self.environment.get(node.target)
            arguments = [self.evaluate(argument) for argument in node.arguments]
            method = getattr(target, node.name, None)
            if method is None:
                raise BirdNameError(f"unknown method '{node.name}'")
            method(*arguments)
        else:
            raise BirdRuntimeError(f"unsupported syntax node: {type(node).__name__}")

    def _import_module(self, name, alias):
        import importlib
        try:
            module = importlib.import_module(name if name.startswith("modules.") else f"modules.{name}")
        except ModuleNotFoundError as error:
            raise BirdRuntimeError(f"module '{name}' is not available") from error
        self.environment.define(alias or name, module)
        if name == "birdgame" and hasattr(module, "screen"):
            self.environment.define("screen", module.screen)

    def evaluate(self, node):
        if isinstance(node, ast.Constant):
            return node.value
        if isinstance(node, ast.Name):
            if node.id in ("True", "False", "None"):
                return {"True": True, "False": False, "None": None}[node.id]
            return self.environment.get(node.id)
        if isinstance(node, ast.List):
            return BirdList([self.evaluate(item) for item in node.elts])
        if isinstance(node, ast.Tuple):
            return tuple(self.evaluate(item) for item in node.elts)
        if isinstance(node, ast.Dict):
            return {self.evaluate(key): self.evaluate(value) for key, value in zip(node.keys, node.values)}
        if isinstance(node, ast.BinOp):
            left = self.evaluate(node.left)
            right = self.evaluate(node.right)
            if isinstance(left, BirdValue):
                left = left.value
            if isinstance(right, BirdValue):
                right = right.value
            if isinstance(node.op, ast.Add): return left + right
            if isinstance(node.op, ast.Sub): return left - right
            if isinstance(node.op, ast.Mult): return left * right
            if isinstance(node.op, ast.Div): return left / right
            if isinstance(node.op, ast.FloorDiv): return left // right
            if isinstance(node.op, ast.Mod): return left % right
            if isinstance(node.op, ast.Pow): return left ** right
        if isinstance(node, ast.UnaryOp):
            value = self.evaluate(node.operand)
            if isinstance(node.op, ast.USub): return -value
            if isinstance(node.op, ast.UAdd): return +value
            if isinstance(node.op, ast.Not): return not self._truthy(value)
        if isinstance(node, ast.BoolOp):
            if isinstance(node.op, ast.And):
                result = True
                for value in node.values:
                    result = self.evaluate(value)
                    if not self._truthy(result):
                        return result
                return result
            result = False
            for value in node.values:
                result = self.evaluate(value)
                if self._truthy(result):
                    return result
            return result
        if isinstance(node, ast.Compare):
            left = self.evaluate(node.left)
            if isinstance(left, BirdValue):
                left = left.value
            for operator, comparator in zip(node.ops, node.comparators):
                right = self.evaluate(comparator)
                if isinstance(right, BirdValue):
                    right = right.value
                if isinstance(operator, ast.Eq): valid = left == right
                elif isinstance(operator, ast.NotEq): valid = left != right
                elif isinstance(operator, ast.Lt): valid = left < right
                elif isinstance(operator, ast.LtE): valid = left <= right
                elif isinstance(operator, ast.Gt): valid = left > right
                elif isinstance(operator, ast.GtE): valid = left >= right
                else: raise BirdRuntimeError("unsupported comparison")
                if not valid:
                    return False
                left = right
            return True
        if isinstance(node, ast.Subscript):
            target = self.evaluate(node.value)
            key = self.evaluate(node.slice)
            try:
                return target[key]
            except (KeyError, IndexError) as error:
                raise BirdIndexError(str(error))
        if isinstance(node, ast.Attribute):
            if isinstance(node.value, ast.Name) and node.value.id == "v":
                return self.environment.get(node.attr)
            target = self.evaluate(node.value)
            if node.attr in ("s", "n", "f", "nx", "tf"):
                if isinstance(target, BirdValue):
                    return target.value
                return target
            try:
                return getattr(target, node.attr)
            except AttributeError:
                raise BirdNameError(f"object has no attribute '{node.attr}'")
        if isinstance(node, ast.Call):
            target = self.evaluate(node.func)
            arguments = [self.evaluate(argument) for argument in node.args]
            return self._call(target, arguments)
        raise BirdRuntimeError(f"unsupported expression: {type(node).__name__}")

    def _call(self, target, arguments):
        if isinstance(target, BirdBoundMethod):
            function = target.function
            scope = Environment(function.closure)
            scope.define("self", target.instance)
            scope.define("cls", target.instance.bird_class)
            if len(arguments) != max(0, len(function.params) - 1):
                raise BirdTypeError(f"method '{function.name}' expects {max(0, len(function.params) - 1)} arguments")
            for name, value in zip(function.params[1:], arguments):
                scope.define(name, value)
            try:
                self._execute_block(function.body, scope)
            except ReturnSignal as signal:
                return signal.value
            return None
        if isinstance(target, BirdFunction):
            if len(arguments) != len(target.params):
                raise BirdTypeError(f"function '{target.name}' expects {len(target.params)} arguments")
            scope = Environment(target.closure)
            for name, value in zip(target.params, arguments):
                scope.define(name, value)
            try:
                self._execute_block(target.body, scope)
            except ReturnSignal as signal:
                return signal.value
            return None
        if isinstance(target, BirdClass):
            instance = BirdInstance(target)
            for statement in target.body:
                if isinstance(statement, Assignment):
                    instance.attributes[statement.name] = validate(statement.prefix, self.evaluate(statement.value))
                elif isinstance(statement, Function):
                    instance.attributes[statement.name] = BirdFunction(statement.name, statement.params, statement.body, Environment(self.environment))
            constructor = instance.attributes.get("__init__")
            if constructor is not None:
                constructor_scope = Environment(constructor.closure)
                constructor_scope.define("self", instance)
                constructor_scope.define("cls", target)
                if len(arguments) != max(0, len(constructor.params) - 1):
                    raise BirdTypeError(f"constructor for '{target.name}' expects {max(0, len(constructor.params) - 1)} arguments")
                for name, value in zip(constructor.params[1:], arguments):
                    constructor_scope.define(name, value)
                try:
                    self._execute_block(constructor.body, constructor_scope)
                except ReturnSignal:
                    pass
            elif arguments:
                raise BirdTypeError(f"class '{target.name}' does not define a constructor")
            return instance
        if isinstance(target, type):
            try:
                return target(*arguments)
            except Exception as error:
                raise BirdRuntimeError(str(error))
        if callable(target):
            try:
                return target(*arguments)
            except (TypeError, ValueError) as error:
                raise BirdRuntimeError(str(error))
        raise BirdTypeError("value is not callable")

    def _truthy(self, value):
        if isinstance(value, BirdValue):
            value = value.value
        if isinstance(value, BirdList):
            return bool(value.items)
        if isinstance(value, BirdDictionary):
            return bool(value.values)
        return bool(value)
