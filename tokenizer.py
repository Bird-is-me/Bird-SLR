from lexer import Lexer, Token


def tokenize(source, filename="<bird>"):
    return Lexer(source, filename).tokenize()


__all__ = ["Token", "tokenize"]
