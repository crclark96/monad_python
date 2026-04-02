from typing import Callable, TypeVar

T = TypeVar("T")


class Maybe[T]:

    def __init__(self, value: T = None) -> "Maybe[T]":
        self.value = value

    def __repr__(self) -> str:
        if self.value is None:
            return "Nothing"
        return f"MM({self.value})"

def fmap(f: Callable[[T], T], maybe: Maybe[T]) -> "Maybe[T]":
    if maybe.value is None:
        return Maybe(None)

    try:
        return Maybe(f(maybe.value))
    except Exception:
        return Maybe(None)

def flatten(mm: Maybe[Maybe[T]]) -> Maybe[T]:
    if mm.value is None:
        return Maybe(None)

    return Maybe(mm.value.value)

def bind(f: Callable[[T], Maybe[T]], maybe: Maybe[T]) -> Maybe[T]:
    return flatten(fmap(f, maybe))


if __name__ == "__main__":
    m1 = Maybe(2)
    print(f"m1: {m1}")
    m2 = fmap(lambda x: x + x, m1)
    print(f"m2: {m2}")
    m3 = fmap(lambda x: x - 10, m2)
    print(f"m3: {m3}")
    m4 = fmap(lambda x: x / 0, m3)
    print(f"m4: {m4}")
    m5 = fmap(lambda x: x + x, m4)
    print(f"m5: {m5}")

    def div_2(a: int) -> Maybe[int]:
        if a % 2 == 0:
            return Maybe(a // 2)
        return Maybe(None)

    res = Maybe(48)
    for i in range(7):
        print(f"res on iter {i}: {res}")
        res = bind(div_2, res)
