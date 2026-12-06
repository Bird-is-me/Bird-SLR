import asyncio


def run(coroutine):
    if not hasattr(coroutine, "__await__"):
        raise TypeError("remote.run() requires an awaitable")
    return asyncio.run(coroutine)


async def delay(seconds, value=None):
    await asyncio.sleep(float(seconds))
    return value
