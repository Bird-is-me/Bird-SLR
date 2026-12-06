from urllib.parse import urlencode
from urllib.request import urlopen, Request


def get(url, timeout=10):
    with urlopen(url, timeout=float(timeout)) as response:
        return response.read().decode("utf-8")


def post(url, data=None, timeout=10):
    if data is None:
        data = {}
    if isinstance(data, dict):
        payload = urlencode(data).encode("utf-8")
    else:
        payload = str(data).encode("utf-8")
    request = Request(url, data=payload, method="POST")
    with urlopen(request, timeout=float(timeout)) as response:
        return response.read().decode("utf-8")
