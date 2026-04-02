from list import bind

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
    if n == 1:
        return move_fn(coords)
    return bind(move_fn, knight_moves(coords, n - 1, move_fn))

def knight_how_far(start: Coordinates, end: Coordinates, move_fn=knight_move) -> int:
    res = [start]
    cnt = 0
    while end not in res:
        cnt += 1
        res = bind(move_fn, res)
    return cnt
