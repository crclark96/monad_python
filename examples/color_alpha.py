from functools import reduce
from itertools import batched

class ColorAlpha:
    a: int
    r: int
    g: int
    b: int

    def __init__(self, a: int | str, r: int | None = None, g: int | None = None, b: int | None = None) -> None:
        if isinstance(a, str):
            hexcode = a.lstrip('#')
            self.a, self.r, self.g, self.b = [int(''.join(batch), 16) for batch in batched(hexcode, 2)]
        else:
            self.a = a
            self.r = r
            self.g = g
            self.b = b

    def __repr__(self) -> str:
        return f"#{hex(self.r)[2:]:02}{hex(self.g)[2:]:02}{hex(self.b)[2:]:02}"

    def __add__(self, other: "ColorAlpha") -> "ColorAlpha":
        return mappend(self, other)

def mappend(c0: ColorAlpha, c1: ColorAlpha) -> ColorAlpha:
    return ColorAlpha(
        max(c0.a, c1.a),
        ((c0.r*c0.a) + (c1.r*c1.a)) // (c0.a + c1.a),
        ((c0.g*c0.a) + (c1.g*c1.a)) // (c0.a + c1.a),
        ((c0.b*c0.a) + (c1.b*c1.a)) // (c0.a + c1.a),
    )

def mempty() -> ColorAlpha:
    return ColorAlpha(0,0,0,0)

def mconcat(l: list[ColorAlpha]) -> ColorAlpha:
    return reduce(l, mappend, mempty())
