from puzzle import *
from geometry import *
from placements import *
from stats import *
import time



def can_place(placement, chosen_ids, conflicts):
    return conflicts[placement.id].isdisjoint(chosen_ids)


def backtrack(
    piece_ids,
    eligible_placements,
    conflicts,
    required_holes,
    index,
    chosen,
    covered_holes,
    stats
):  
    # Base case: all pieces have been placed
    if index == len(piece_ids):
        if covered_holes == required_holes:
            return chosen.copy()

        return None

    piece_id = piece_ids[index]

    for placement in eligible_placements[piece_id]:
        stats.placements_attempted += 1

        if can_place(placement, chosen, conflicts):
            chosen.add(placement.id)

            result = backtrack(
                piece_ids,
                eligible_placements,
                conflicts,
                required_holes,
                index + 1,
                chosen,
                covered_holes.union(placement.covered_holes),
                stats
            )

            if result is not None:
                return result

            # Backtrack
            chosen.remove(placement.id)
            stats.backtracks += 1


    return None



def solve(target_holes, stats, piece_order=None):

    # Validate the target pattern
    if len(target_holes) != 6:
        raise ValueError("Exactly six target holes are required")

    if not target_holes.issubset(BOARD_HOLES):
        raise ValueError("Target holes must belong to the board")

    required_holes = BOARD_HOLES.difference(target_holes)

    # Generate valid placements
    eligible_placements = generate_all_placements(target_holes)

    # Generate conflicts between placements
    conflicts = generate_conflicts(eligible_placements)

    # Determine the order of pieces
    if piece_order == None:
        piece_ids = list(eligible_placements.keys())
    else:
        piece_ids = list(piece_order)

    # Run the backtracking algorithm
    solution = backtrack(
        piece_ids,
        eligible_placements,
        conflicts,
        required_holes,
        0,
        set(),
        set(),
        stats
    )

    if solution is None:
        return None

    # Retrieve the selected placement objects
    selected_placements = []

    for placements in eligible_placements.values():
        for placement in placements:
            if placement.id in solution:
                selected_placements.append(placement)

    return selected_placements



def print_solution(solution):
    if solution is None:
        print("No solution found.")
        return

    print("Solution found!")

    for placement in solution:
        name = placement.id.rsplit("_", 1)[0]

        holes = set()

        for cell in placement.cells:
            holes.update(cell)

        indents = holes.difference(placement.covered_holes)

        print(f"\n{name}:")
        print_board(placement.covered_holes, indents)


## 0 is a protrusion, o is an indent, and . is empty
def print_board(filled_holes, indents):
    for y in range(6):
        row = sorted(
            hole for hole in BOARD_HOLES if hole[1] == y
        )

        symbols = []

        for hole in row:
            if hole in filled_holes:
                symbols.append("O")
            elif hole in indents:
                symbols.append("o")
            else:
                symbols.append(".")

        indent = "  " * (5 - len(row))

        print(indent + "   ".join(symbols))


## Prints a visible printed board so user can select a solution
def print_numbered_board():
    for y in range(6):
        row = []

        for number, hole in NUMBERED_HOLES.items():
            if hole[1] == y:
                row.append(f"{number:2}")

        indent = "  " * (5 - len(row))

        print(indent + "  ".join(row))


## User inputs chosen holes
def get_target_holes():
    print_numbered_board()

    while True:
        user_input = input("\nEnter six target holes: ")

        try:
            numbers = set(map(int, user_input.split()))
        except ValueError:
            print("Please enter only integers.")
            break

        if len(numbers) != 6:
            print("Please select exactly six unique holes.")
            break

        if not numbers.issubset(NUMBERED_HOLES.keys()):
            print("Hole numbers must be between 1 and 21.")
            break

        return frozenset(
            NUMBERED_HOLES[number] for number in numbers
        )


def main():

    target_holes = get_target_holes()

    stats = SearchStats()

    start_time = time.perf_counter()

    solution = solve(target_holes, stats)

    end_time = time.perf_counter()

    stats.runtime = end_time - start_time
    stats.solved = solution is not None

    print_solution(solution)
    print_stats(stats)


if __name__ == "__main__":
    main()