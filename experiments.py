from pegtrap import *
from stats import *
import statistics
import time
import random


## These functions allow statisics to be averaged.
def run_trial(target_holes, piece_order):
    stats = SearchStats()

    start_time = time.perf_counter()
    solution = solve(target_holes, stats, piece_order)
    end_time = time.perf_counter()

    stats.runtime = end_time - start_time
    stats.solved = solution is not None

    return stats

def run_trials(target_holes, piece_order):
    results = []

    stats = run_trial(target_holes, piece_order)
    results.append(stats)

    print(f"Time: {stats.runtime:.4f} seconds")

    return results

def average_stats(results):
    averages = SearchStats()

    averages.runtime = statistics.mean(s.runtime for s in results)
    averages.placements_attempted = statistics.mean(s.placements_attempted for s in results)
    averages.backtracks = statistics.mean(s.backtracks for s in results)
    averages.solved = all(s.solved for s in results) # Only true if all are true

    return averages



## These functions are necessary for experiment 2
def original_order():
    return [piece.name for piece in PIECES]

## Fewest candidate placements first
def fewest_first_order(target_holes):
    placements = generate_all_placements(target_holes)

    return sorted(
        original_order(),
        key=lambda name: len(placements[name])
    )

## Most candidate placements first
def most_first_order(target_holes):
    placements = generate_all_placements(target_holes)

    return sorted(
        original_order(),
        key=lambda name: len(placements[name]),
        reverse=True
    )

def random_orders(num_orders):
    rng = random.Random(42)
    orders = []

    while len(orders) < num_orders:
        order = original_order()
        rng.shuffle(order)

        if order not in orders:
            orders.append(order)

    return orders

def experiment_two(target_holes):
    orders = [
        ("Original", original_order()),
        ("Fewest First", fewest_first_order(target_holes)),
        ("Most First", most_first_order(target_holes))
    ]

    for i, order in enumerate(random_orders(3)):
        orders.append((f"Random {i + 1}", order))

    for name, order in orders:
        print(f"\n\n\n--- {name} ---")
        print("Piece order:", order)

        results = run_trials(target_holes, order)
        averages = average_stats(results)

        print("\nAverage Results:")
        print_stats(averages)



## These functions are necessary for experiment 2
def random_target_holes():
    return frozenset(random.sample(sorted(BOARD_HOLES), 6))

def experiment_three():
    unsolvable_count = 0
    tested_patterns = set()

    while unsolvable_count < 3:
        target_holes = random_target_holes()

        if target_holes in tested_patterns:
            continue

        tested_patterns.add(target_holes)

        numbers = [
            number for number, hole in NUMBERED_HOLES.items()
            if hole in target_holes
        ]

        print("\nTarget holes:", numbers)

        # Done with fewest first to go through solvable configurations as fast as possible
        order = fewest_first_order(target_holes)
        stats = run_trial(target_holes, order)

        print_stats(stats)

        if not stats.solved:
            unsolvable_count += 1

        print(f"Unsolvable patterns found: {unsolvable_count}/3")




def main():
    ## For experiment 2
    # target_holes = get_target_holes()
    # experiment_two(target_holes)

    ## For experiment 3
    random.seed(42)
    experiment_three()




if __name__ == "__main__":
    main()