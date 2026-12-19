from dataclasses import dataclass


@dataclass
class SearchStats:
    runtime: float = 0.0
    solved: bool = False
    placements_attempted: int = 0
    backtracks: int = 0


def print_stats(stats: SearchStats):
    print("\n-- Search Stats --")
    print(f"Solution found: {'Yes' if stats.solved else 'No'}")
    print(f"Runtime: {stats.runtime:.4f} seconds")
    print(f"Placements attempted: {stats.placements_attempted:,}")
    print(f"Backtracks: {stats.backtracks:,}")