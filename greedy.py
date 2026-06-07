import heapq

def heuristic(n, target):
    return abs(target - n)

def greedy(start, target):
    # priority queue (min-heap)
    heap = []
    heapq.heappush(heap, (heuristic(start, target), start, [start]))

    visited = set()
    nodes_expanded = 0

    while heap:
        _, current, path = heapq.heappop(heap)

        if current == target:
            return path, nodes_expanded

        if current in visited:
            continue

        visited.add(current)
        nodes_expanded += 1

        # possible moves
        next_states = [
            current + 1,
            current - 1,
            current * 2
        ]

        for state in next_states:
            if state >= 0 and state not in visited:
                heapq.heappush(
                    heap,
                    (heuristic(state, target), state, path + [state])
                )

    return None, nodes_expanded