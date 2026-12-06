import argparse
import sys
from pathlib import Path

from parser import Parser
from semantic import SemanticAnalyzer
from type_checker import TypeChecker
from interpreter import Interpreter
from errors import BirdError

__version__ = "1.1.0"

# Preserve the original public Python toolkit API.
try:
    from legacy_bird_slr import *
except ImportError:
    pass


def read_source(filename):
    path = Path(filename)
    if not path.exists():
        raise BirdError("file not found", str(path))
    if path.suffix.lower() not in (".bird", ".slr"):
        raise BirdError("unsupported source extension", str(path))
    return path.read_text(encoding="utf-8")


def compile_bird(source, filename="<bird>", debug=False):
    parser = Parser(source, filename)
    statements = parser.parse()
    semantic_errors = SemanticAnalyzer().analyze(statements)
    if semantic_errors:
        raise BirdError("; ".join(semantic_errors), filename)
    TypeChecker().check(statements)
    interpreter = Interpreter(filename, debug=debug)
    return statements, interpreter


def run_file(filename, debug=False):
    source = read_source(filename)
    statements, interpreter = compile_bird(source, str(filename), debug)
    return interpreter.execute(statements)


def repl(debug=False):
    print(f"Bird SLR {__version__} REPL. Type 'exit' or 'quit' to leave.")
    interpreter = Interpreter("<repl>", debug=debug)
    while True:
        try:
            source = input("bird> ")
        except (EOFError, KeyboardInterrupt):
            print()
            return 0
        if source.strip().lower() in ("exit", "quit"):
            return 0
        if not source.strip():
            continue
        try:
            statements = Parser(source, "<repl>").parse()
            value = interpreter.execute(statements)
            if value is not None:
                print(value)
        except BirdError as error:
            print(error.format_error(), file=sys.stderr)


def print_help(parser):
    parser.print_help()


def main(argv=None):
    parser = argparse.ArgumentParser(prog="bird_slr.py", description="Bird SLR programming language")
    parser.add_argument("file", nargs="?", help=".bird source file")
    parser.add_argument("--version", action="version", version=f"Bird SLR {__version__}")
    parser.add_argument("--debug", action="store_true", help="enable debug output")
    parser.add_argument("--repl", action="store_true", help="open the interactive terminal")
    args = parser.parse_args(argv)

    if args.repl:
        return repl(args.debug)
    if args.file:
        try:
            run_file(args.file, args.debug)
            return 0
        except BirdError as error:
            print(error.format_error(), file=sys.stderr)
            return 1
    parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
