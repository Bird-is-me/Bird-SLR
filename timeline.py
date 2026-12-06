import datetime
import time


def now():
    return datetime.datetime.now().isoformat()


def timestamp():
    return time.time()


def format_time(timestamp_value=None, pattern="%Y-%m-%d %H:%M:%S"):
    value = datetime.datetime.now() if timestamp_value is None else datetime.datetime.fromtimestamp(float(timestamp_value))
    return value.strftime(pattern)


def sleep(seconds):
    time.sleep(float(seconds))
