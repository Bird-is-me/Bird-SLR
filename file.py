from pathlib import Path


def read(path):
    return Path(path).read_text(encoding="utf-8")


def write(path, content):
    Path(path).write_text(str(content), encoding="utf-8")
    return True


def exists(path):
    return Path(path).exists()


def delete(path):
    Path(path).unlink()
    return True


def mkdir(path):
    Path(path).mkdir(parents=True, exist_ok=True)


def list_files(path="."):
    return [item.name for item in Path(path).iterdir()] 
