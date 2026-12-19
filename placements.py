from puzzle import *
from geometry import *
from itertools import combinations



def generate_placements(piece, target_holes):
    placements = []

    for orientation in generate_orientations(piece):
        for anchor in BOARD_HOLES:

            placed_piece = translate_piece(orientation, anchor)

            # Check whether the piece fits inside the board
            if not placed_piece.holes.issubset(BOARD_HOLES):
                continue

            # Check whether the piece covers a target hole
            if placed_piece.filled_holes.intersection(target_holes):
                continue

            # Determine physical occupancy
            cells = get_cells(placed_piece.holes)

            placement = Placement(
                id=f"{piece.name}_{len(placements)}",
                covered_holes=placed_piece.filled_holes,
                cells=cells
            )

            placements.append(placement)

    return placements


## Helper to ensure a the dictionary structure expected is returned
def generate_all_placements(target_holes):
    placements_by_piece = {}

    for piece in PIECES:
        placements_by_piece[piece.name] = generate_placements(
            piece, target_holes
        )

    return placements_by_piece


## Checks if two placements share covered holes or covered cells
def placements_conflict(a, b):
    return (
        not a.cells.isdisjoint(b.cells)
        or not a.covered_holes.isdisjoint(b.covered_holes)
    )


## Generates all piece placements that cause conflicts
def generate_conflicts(placements_by_piece):
    conflicts = {}

    # Initialize an empty conflict set for every placement
    for placements in placements_by_piece.values():
        for placement in placements:
            conflicts[placement.id] = set()

    # Compare placements belonging to different pieces
    for group_a, group_b in combinations(
        placements_by_piece.values(), 2
    ):
        for a in group_a:
            for b in group_b:
                if placements_conflict(a, b):
                    conflicts[a.id].add(b.id)
                    conflicts[b.id].add(a.id)

    return conflicts