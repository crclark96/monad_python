# https://www.adit.io/posts/2013-04-17-functors,_applicatives,_and_monads_in_pictures.html#monads

import itertools as it
from typing import Callable, TypeVar, Iterable

T = TypeVar("T")

def fmap(f: Callable[[T], T], l: list[T]) -> list[T]:
    # Functor def
    return [f(elem) for elem in l]

def mappend(l0: list[T], l1: list[T]) -> list[T]:
    # Monoid def
    return l0 + l1

def mconcat(lists: Iterable[list[T]]) -> list[T]:
    # Monoid def
    return sum(lists, initial=[])

def flatten(ll: list[list[T]]) -> list[T]:
    return list(it.chain.from_iterable(ll))

def bind(f: Callable[[T], list[T]], l: list[T]) -> list[T]:
    return flatten(fmap(f, l))


if __name__ == "__main__":
    l1 = list(range(10))
    print(f"{l1=}")
    l2 = fmap(lambda x: x*2, l1)
    print(f"{l2=}")
    l3 = mappend(l2, l1)
    print(f"{l3=}")

