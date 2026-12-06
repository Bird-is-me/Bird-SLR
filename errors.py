class BirdError(Exception):
    def __init__(self, description, filename="<bird>", line=None, column=None):
        super().__init__(description)
        self.description = description
        self.filename = filename
        self.line = line
        self.column = column

    def format_error(self):
        location = f"{self.filename}:{self.line}" if self.line is not None else self.filename
        column = f" column {self.column}" if self.column is not None else ""
        return f"{type(self).__name__}: {self.description} ({location}{column})"


class SyntaxError(BirdError):
    pass


class TypeError(BirdError):
    pass


class NameError(BirdError):
    pass


class RuntimeError(BirdError):
    pass


class ImportError(BirdError):
    pass


class IndexError(BirdError):
    pass


class ValueError(BirdError):
    pass
