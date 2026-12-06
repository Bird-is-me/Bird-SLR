import base64
import binascii
import time
from errors import TypeError as BirdTypeError, NameError as BirdNameError, RuntimeError as BirdRuntimeError, ValueError as BirdValueError, IndexError as BirdIndexError


PREFIX_TYPES = {
    "s": str,
    "n": int,
    "f": float,
    "nx": float,
    "tf": bool,
}


class Environment:
    def __init__(self, parent=None):
        self.parent = parent
        self.values = {}

    def define(self, name, value):
        self.values[name] = value

    def get(self, name):
        if name in self.values:
            return self.values[name]
        if self.parent:
            return self.parent.get(name)
        raise BirdNameError(f"name '{name}' is not defined")

    def set(self, name, value):
        if name in self.values:
            self.values[name] = value
            return
        if self.parent:
            self.parent.set(name, value)
            return
        raise BirdNameError(f"name '{name}' is not defined")


class BirdList:
    def __init__(self, items=None):
        self.items = list(items or [])

    def add(self, value):
        self.items.append(value)

    def remove(self, value):
        if value not in self.items:
            raise BirdValueError(f"{value!r} is not in list")
        self.items.remove(value)

    def delete(self, value):
        self.remove(value)

    def del_(self, value):
        self.remove(value)

    def pop(self, index=-1):
        return self.items.pop(index)

    def index(self, value):
        return self.items.index(value)

    def __getitem__(self, key):
        return self.items[key]

    def __setitem__(self, key, value):
        self.items[key] = value

    def __iter__(self):
        return iter(self.items)

    def __len__(self):
        return len(self.items)


class BirdDictionary:
    def __init__(self, entries=None, name="dictionary"):
        self.name = name
        self.values = dict(entries or {})

    def open(self):
        return self.values

    def index(self, key):
        if key not in self.values:
            raise BirdIndexError(f"dictionary key {key!r} was not found")
        return self.values[key]

    def addv(self, key, value):
        self.values[key] = value

    def removeV(self, key):
        if key not in self.values:
            raise BirdIndexError(f"dictionary key {key!r} was not found")
        del self.values[key]

    def __getitem__(self, key):
        return self.index(key)

    def __setitem__(self, key, value):
        self.values[key] = value


class BirdMatrix:
    def __init__(self, rows):
        self.rows = rows

    def __getitem__(self, key):
        if isinstance(key, tuple):
            row, column = key
            return self.rows[row][column]
        return self.rows[key]

    def __setitem__(self, key, value):
        if isinstance(key, tuple):
            row, column = key
            self.rows[row][column] = value
        else:
            self.rows[key] = value


class BirdFunction:
    def __init__(self, name, params, body, closure):
        self.name = name
        self.params = params
        self.body = body
        self.closure = closure


class BirdClass:
    def __init__(self, name, body):
        self.name = name
        self.body = body


class BirdBoundMethod:
    def __init__(self, instance, function):
        self.instance = instance
        self.function = function


class BirdInstance:
    def __init__(self, bird_class):
        object.__setattr__(self, "bird_class", bird_class)
        object.__setattr__(self, "attributes", {})

    def __getattr__(self, name):
        if name in self.attributes:
            value = self.attributes[name]
            if isinstance(value, BirdFunction):
                return BirdBoundMethod(self, value)
            return value
        raise BirdNameError(f"'{self.bird_class.name}' has no attribute '{name}'")

    def __setattr__(self, name, value):
        if name in ("bird_class", "attributes"):
            object.__setattr__(self, name, value)
        else:
            self.attributes[name] = value


class ReturnSignal(Exception):
    def __init__(self, value=None, aggregate=False):
        self.value = value
        self.aggregate = aggregate


class BreakSignal(Exception):
    pass


class ContinueSignal(Exception):
    pass


class BirdValue:
    def __init__(self, prefix, value):
        self.prefix = prefix
        self.value = value

    def type(self):
        return {"s": "String", "n": "Integer", "f": "Float", "nx": "NX", "tf": "Boolean"}[self.prefix]

    def remove(self):
        self.value = None
        return self

    def addx(self, value):
        self.value = validate(self.prefix, value).value
        return self

    def v(self, prefix):
        self.prefix = prefix
        self.value = validate(prefix, self.value).value
        return self

    def sw(self, prefix):
        return self.v(prefix)

    def addxs(self):
        self.value = str(input())
        return self

    def addxn(self):
        self.value = int(input())
        return self

    def addxf(self):
        self.value = float(input())
        return self

    def addxnx(self):
        self.value = float(input())
        return self

    def addxtf(self):
        text = input().strip().lower()
        self.value = text in ("true", "1", "yes")
        return self

    def __str__(self):
        return str(self.value)

    def __repr__(self):
        return repr(self.value)

    def __int__(self):
        return int(self.value)

    def __float__(self):
        return float(self.value)

    def __bool__(self):
        return bool(self.value)

    def __iter__(self):
        return iter(self.value)

    def __len__(self):
        return len(self.value)

    def __eq__(self, other):
        if isinstance(other, BirdValue):
            other = other.value
        return self.value == other

    def __lt__(self, other):
        if isinstance(other, BirdValue):
            other = other.value
        return self.value < other

    def __le__(self, other):
        if isinstance(other, BirdValue):
            other = other.value
        return self.value <= other

    def __gt__(self, other):
        if isinstance(other, BirdValue):
            other = other.value
        return self.value > other

    def __ge__(self, other):
        if isinstance(other, BirdValue):
            other = other.value
        return self.value >= other


def validate(prefix, value):
    if prefix is None:
        return value
    expected = PREFIX_TYPES[prefix]
    try:
        if prefix == "n":
            return BirdValue(prefix, int(value))
        if prefix == "f":
            return BirdValue(prefix, float(value))
        if prefix == "nx":
            return BirdValue(prefix, float(value))
        if prefix == "tf":
            if isinstance(value, str):
                if value.lower() not in ("true", "false"):
                    raise ValueError
                return BirdValue(prefix, value.lower() == "true")
            return BirdValue(prefix, bool(value))
        if prefix == "s":
            return BirdValue(prefix, str(value))
    except (TypeError, ValueError) as error:
        raise BirdTypeError(f"cannot convert {value!r} to {prefix} type") from error


def encode_bin(value):
    text = str(value)
    return " ".join(format(ord(char), "08b") for char in text)


def encode_base32(value):
    return base64.b32encode(str(value).encode("utf-8")).decode("ascii")


def encode_base64(value):
    return base64.b64encode(str(value).encode("utf-8")).decode("ascii")


def decode_base32(value):
    try:
        return base64.b32decode(str(value).encode("ascii")).decode("utf-8")
    except (binascii.Error, UnicodeDecodeError) as error:
        raise BirdValueError("invalid base32 value") from error


def decode_base64(value):
    try:
        return base64.b64decode(str(value).encode("ascii")).decode("utf-8")
    except (binascii.Error, UnicodeDecodeError) as error:
        raise BirdValueError("invalid base64 value") from error


def count(value=None):
    if value is None:
        return 0
    try:
        return len(value)
    except TypeError:
        raise BirdTypeError("count() requires a sized value")
