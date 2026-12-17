"""Вимірювання часу виконання функцій."""

from collections.abc import Callable
from functools import wraps
from time import perf_counter
from typing import ParamSpec, TypeVar

P = ParamSpec("P")
R = TypeVar("R")


def timed(label: str) -> Callable[[Callable[P, R]], Callable[P, R]]:
    def decorate(func: Callable[P, R]) -> Callable[P, R]:
        @wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            start = perf_counter()
            result = func(*args, **kwargs)
            elapsed = (perf_counter() - start) * 1_000_000
            print(f"{label}: {elapsed:.2f} мкс")
            return result

        return wrapper

    return decorate
