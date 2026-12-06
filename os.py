import os as python_os
import platform
import sys


def cwd():
    return python_os.getcwd()


def chdir(path):
    python_os.chdir(path)


def env(name, default=None):
    return python_os.environ.get(name, default)


def platform_name():
    return platform.system()


def python_version():
    return sys.version


