import heapq

def heuristic(n, target):
    return abs(target - n)

def astar(start, target):
    heap = []
    heapq.heappush(heap, (0, start, [start], 0))  # f, current, path, g

    visited = set()
    nodes_expanded = 0

    while heap:
        f, current, path, g = heapq.heappop(heap)

        if current == target:
            return path, nodes_expanded

        if current in visited:
            continue

        visited.add(current)
        nodes_expanded += 1

        next_states = [current + 1, current - 1, current * 2]

        for state in next_states:
            if state >= 0 and state not in visited:
                new_g = g + 1
                new_f = new_g + heuristic(state, target)

                heapq.heappush(heap, (new_f, state, path + [state], new_g))

    return None, nodes_expanded