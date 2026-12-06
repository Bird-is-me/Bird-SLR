def kind(value):
    return type(value).__name__


def is_string(value):
    return isinstance(value, str)


def is_integer(value):
    return isinstance(value, int) and not isinstance(value, bool)


def is_float(value):
    return isinstance(value, float)


def is_boolean(value):
    return isinstance(value, bool)


def is_list(value):
    from runtime import BirdList
    return isinstance(value, BirdList)
