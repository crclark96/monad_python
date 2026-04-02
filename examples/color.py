from itertools import batched

class Color:
    r: int
    g: int
    b: int

    def __init__(self, r: int | str, g: int | None = None, b: int | None = None) -> None:
        if isinstance(r, str):
            hexcode = r.lstrip('#')
            self.r, self.g, self.b = [int(''.join(batch), 16) for batch in batched(hexcode, 2)]
        else:
            self.r = r
            self.g = g
            self.b = b

    def __repr__(self) -> str:
        return f"#{hex(self.r)[2:]:02}{hex(self.g)[2:]:02}{hex(self.b)[2:]:02}"

    def __add__(self, other: "Color") -> "Color":
        return mappend(self, other)



def mappend(c0: Color, c1: Color) -> Color:
    return Color(
        (c0.r + c1.r) // 2,
        (c0.g + c1.g) // 2,
        (c0.b + c1.b) // 2,
    )

