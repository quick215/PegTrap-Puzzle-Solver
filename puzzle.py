from dataclasses import dataclass


## Representation of the board
BOARD_HOLES = frozenset({
    (0, 0), (2, 0),

    (-1, 1), (1, 1), (3, 1),

    (-2, 2), (0, 2), (2, 2), (4, 2),

    (-3, 3), (-1, 3), (1, 3), (3, 3), (5, 3),

    (-2, 4), (0, 4), (2, 4), (4, 4),

    (-1, 5), (1, 5), (3, 5)
})

## Gives each hole a number 1 - 21 
## Starts at the top left hole and going left to right in each row
## At the end of each row it goes to the left of the next row
NUMBERED_HOLES = dict(enumerate(
    sorted(BOARD_HOLES, key=lambda hole: (hole[1], hole[0])),
    start=1
))

WIDE_TOP = frozenset({
    (0, 0), (2, 0), (4, 0),
        (1, 1), (3, 1)
})

NARROW_TOP = frozenset({
        (1, 0), (3, 0),
    (0, 1), (2, 1), (4, 1)
})




@dataclass(frozen=True)
class Piece:
    name: str
    holes: frozenset[tuple[int, int]]
    filled_holes: frozenset[tuple[int, int]]

    @property
    def indents(self):
        return self.holes.difference(self.filled_holes)


@dataclass(frozen=True)
class Placement:
    id: str
    covered_holes: frozenset[int]
    cells : frozenset[frozenset[tuple[int, int]]]


PIECES = (
    Piece("cradle", WIDE_TOP, frozenset({
        (1, 1), (3, 1)
    })),

    Piece("tron", NARROW_TOP, frozenset({
        (0, 1), (4, 1)
    })),

    Piece("rat", WIDE_TOP, frozenset({
        (0, 0)
    })),

    Piece("wave", NARROW_TOP, frozenset({
        (3, 0), (0, 1)
    })),

    Piece("boat", WIDE_TOP, frozenset({
        (2, 0), (1, 1)
    })),

    Piece("rc_car", NARROW_TOP, frozenset({
        (1, 0)
    })),

    Piece("stroller", NARROW_TOP, frozenset({
        (1, 0), (0, 1)
    })),

    Piece("unicycle", NARROW_TOP, frozenset({
        (2, 1)
    })),

    Piece("fish", NARROW_TOP, frozenset({
        (0, 1), (2, 1)
    }))
)