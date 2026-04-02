from list import bind  # hint

class Coordinates:
    column: int
    row: int

    def __init__(self, column: int | str, row: int | None = None):
        if isinstance(column, str):
            self.column = ord(column[0]) - 64
            self.row = int(column[1])
        else:
            self.column = column
            self.row = row

    def __repr__(self) -> str:
        return f"{chr(self.column + 64)}{self.row}"

    def __iter__(self):
        yield self.column
        yield self.row

    def __eq__(self, other: "Coordinates") -> bool:
        return self.column == other.column and self.row == other.row

    def __hash__(self):
        return hash((self.column, self.row))


def knight_move(coords: Coordinates) -> list[Coordinates]:
    c, r = coords
    res = []
    for c_new, r_new in [
        (c + 1, r + 2),
        (c + 1, r - 2),
        (c + 2, r + 1),
        (c + 2, r - 1),
        (c - 1, r + 2),
        (c - 1, r - 2),
        (c - 2, r + 1),
        (c - 2, r - 1),
    ]:
        if 0 < r_new <= 8 and 0 < c_new <= 8:
            res.append(Coordinates(c_new, r_new))
    return res


def knight_moves(coords: Coordinates, n: int, move_fn=knight_move) -> list[Coordinates]:
    pass

def knight_how_far(start: Coordinates, end: Coordinates, move_fn=knight_move) -> int:
    pass


if __name__ == "__main__":
    c0 = Coordinates("A1")  # coordinates can be initialized using typical algebraic notation
    c1 = Coordinates(2, 2)  # coordinates can also be initialized using column, row integer pairs

    print(f"available spaces from the corner ({c0}): {knight_move(c0)}")
    print(f"available spaces from the knight's weak square ({c1}): {knight_move(c1)}")
