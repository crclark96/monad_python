import random
import time
from functools import lru_cache
from coordinates import Coordinates, knight_move, knight_moves, knight_how_far


knight_move_cached = lru_cache(maxsize=None)(knight_move)


def random_coord():
    return Coordinates(random.randint(1, 8), random.randint(1, 8))


def random_pair():
    a, b = random_coord(), random_coord()
    while a == b:
        b = random_coord()
    return a, b


def profile(name, make_args, fn, number=500, repeats=5):
    """Time `fn(*make_args())` over random inputs each call."""
    best = float("inf")
    total = 0
    for _ in range(repeats):
        args_list = [make_args() for _ in range(number)]
        start = time.perf_counter()
        for args in args_list:
            fn(*args)
        elapsed = time.perf_counter() - start
        per_call = elapsed / number
        best = min(best, per_call)
        total += per_call
    avg = total / repeats
    print(f"{name:30s}  best: {best*1e6:8.1f} us  avg: {avg*1e6:8.1f} us  ({number} calls x {repeats} repeats)")


if __name__ == "__main__":
    random.seed(42)

    print("=== knight_move ===")
    profile("random coords", random_coord_args := lambda: (random_coord(),), knight_move)

    print("\n=== knight_move (cached) ===")
    knight_move_cached.cache_clear()
    profile("random coords", random_coord_args, knight_move_cached)
    print(f"  cache: {knight_move_cached.cache_info()}")

    print("\n=== knight_moves ===")
    for n in range(1, 5):
        profile(f"random coords, depth={n}",
                lambda n=n: (random_coord(), n),
                knight_moves)

    print("\n=== knight_moves (cached) ===")
    knight_move_cached.cache_clear()
    for n in range(1, 5):
        profile(f"random coords, depth={n}",
                lambda n=n: (random_coord(), n, knight_move_cached),
                knight_moves)
    print(f"  cache: {knight_move_cached.cache_info()}")

    print("\n=== knight_how_far ===")
    profile("random pairs", lambda: random_pair(), knight_how_far, number=200)

    print("\n=== knight_how_far (cached) ===")
    knight_move_cached.cache_clear()
    profile("random pairs",
            lambda: (*random_pair(), knight_move_cached),
            knight_how_far, number=200)
    print(f"  cache: {knight_move_cached.cache_info()}")
