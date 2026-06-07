from bfs import bfs
from greedy import greedy
from astar import astar
import time


def run_algorithm(func, start, target):
    start_time = time.time()
    path, nodes = func(start, target)
    end_time = time.time()

    steps = len(path) if path else 0
    runtime = round(end_time - start_time, 6)

    return steps, nodes, runtime


def main():
    test_cases = [
        (2, 23),
        (5, 40),
        (10, 75)
    ]

    print("\n=== RESULTS TABLE ===\n")

    print(f"{'Scenario':<10} {'Algorithm':<10} {'Steps':<8} {'Nodes':<10} {'Time':<10}")
    print("-" * 55)

    for start, target in test_cases:
        scenario = f"{start}->{target}"

        for name, func in [
            ("BFS", bfs),
            ("Greedy", greedy),
            ("A*", astar)
        ]:
            steps, nodes, runtime = run_algorithm(func, start, target)

            print(f"{scenario:<10} {name:<10} {steps:<8} {nodes:<10} {runtime:<10}")


if __name__ == "__main__":
    main()