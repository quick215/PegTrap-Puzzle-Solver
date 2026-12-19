from puzzle import Piece
from itertools import combinations


## Transforamtions
def rotate_point(point):
    x, y = point

    return (
        (x - 3 * y) // 2,
        (x + y) // 2
    )

def reflect_point(point):
    x, y = point

    return (-x, y)

def translate_point(point, offset):
    x, y = point
    dx, dy = offset

    return (x + dx, y + dy)


## Needed to eliminate duplicates from being tested in backtracking
## Translates in terms of an anchor which is the top left hole
def normalize_piece(piece):
    anchor = min(piece.holes, key=lambda p: (p[1], p[0]))

    offset = (-anchor[0], -anchor[1])

    holes = frozenset(
        translate_point(point, offset)
        for point in piece.holes
    )

    filled_holes = frozenset(
        translate_point(point, offset)
        for point in piece.filled_holes
    )

    return Piece(piece.name, holes, filled_holes)


## Performs a transformation on each point of a piece
## Transform is a one of the transform functions
def transform_piece(piece, transform):
    holes = frozenset(
        transform(point)
        for point in piece.holes
    )

    filled_holes = frozenset(
        transform(point)
        for point in piece.filled_holes
    )

    return Piece(piece.name, holes, filled_holes)


## Returns a set of all possible orientations of a piece from a specific point
def generate_orientations(piece):
    orientations = set()

    reflected = transform_piece(piece, reflect_point)

    for starting_piece in (piece, reflected):
        current = starting_piece

        for i in range(6):
            normalized = normalize_piece(current)

            orientations.add(normalized)

            current = transform_piece(current, rotate_point)

    return orientations


## Determines wherther two coordinates are neighbors
## Neighbors are horizontally or diagonally adjacent
def are_adjacent(point_a, point_b):
    dx = abs(point_a[0] - point_b[0])
    dy = abs(point_a[1] - point_b[1])

    return (dx == 2 and dy == 0) or (dx == 1 and dy == 1)


def get_cells(holes):
    cells = set()

    for a, b, c in combinations(holes, 3):
        if (
            are_adjacent(a, b)
            and are_adjacent(b, c)
            and are_adjacent(a, c)
        ):
            cell = frozenset({a, b, c})
            cells.add(cell)

    return frozenset(cells)


## Helper function that applies translation to an entire piece
def translate_piece(piece, offset):
    return transform_piece(
        piece,
        lambda point: translate_point(point, offset)
    )



def main():
    pass

if __name__ == "__main__":
    main()