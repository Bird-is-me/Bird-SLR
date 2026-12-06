from dataclasses import dataclass
from typing import Any


@dataclass
class Literal:
    value: Any


@dataclass
class Variable:
    name: str


@dataclass
class Assignment:
    name: str
    prefix: str
    value: object


@dataclass
class Reassignment:
    name: str
    value: object


@dataclass
class AttributeAssignment:
    target: str
    name: str
    value: object


@dataclass
class Print:
    values: list


@dataclass
class Input:
    name: str
    prefix: str
    prompt: object = None


@dataclass
class Return:
    value: object
    aggregate: bool = False


@dataclass
class Expression:
    value: object


@dataclass
class If:
    condition: object
    body: list
    elifs: list
    else_body: list


@dataclass
class While:
    condition: object
    body: list


@dataclass
class For:
    variable: str
    iterable: object
    body: list


@dataclass
class Repeat:
    count: object
    body: list


@dataclass
class Break:
    pass


@dataclass
class Continue:
    pass


@dataclass
class Function:
    name: str
    params: list
    body: list


@dataclass
class ClassDef:
    name: str
    body: list


@dataclass
class Call:
    target: object
    arguments: list


@dataclass
class Attribute:
    target: object
    name: str


@dataclass
class Index:
    target: object
    key: object


@dataclass
class Binary:
    left: object
    operator: str
    right: object


@dataclass
class Unary:
    operator: str
    operand: object


@dataclass
class ListLiteral:
    items: list


@dataclass
class DictLiteral:
    entries: list


@dataclass
class Import:
    module: str
    alias: str = None


@dataclass
class MethodCall:
    target: object
    name: str
    arguments: list


@dataclass
class MethodStatement:
    target: str
    name: str
    arguments: list


@dataclass
class Frame:
    body: list
