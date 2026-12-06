import time


class _Screen:
    def __init__(self):
        self.width = 640
        self.height = 480
        self.background = "black"

    def size(self, width, height):
        self.width = int(width)
        self.height = int(height)
        return self

    def color(self, color):
        self.background = str(color)
        return self


screen = _Screen()
objects = {}
events = []


def button(text, object_id=None):
    item = {"type": "button", "text": str(text), "id": object_id}
    if object_id is not None:
        objects[str(object_id)] = item
    return item


def object_create(object_id, x=0, y=0, width=1, height=1):
    item = {"id": str(object_id), "x": x, "y": y, "width": width, "height": height}
    objects[str(object_id)] = item
    return item


def object_move(object_id, x, y):
    objects[str(object_id)]["x"] = x
    objects[str(object_id)]["y"] = y


def collide(first_id, second_id):
    first = objects.get(str(first_id))
    second = objects.get(str(second_id))
    if not first or not second:
        return False
    return (first["x"] < second["x"] + second["width"] and
            first["x"] + first["width"] > second["x"] and
            first["y"] < second["y"] + second["height"] and
            first["y"] + first["height"] > second["y"])


def event(name, *arguments):
    events.append((name, arguments))


def remote_event(name, *arguments):
    event("remote:" + str(name), *arguments)
