from collections import deque

def bfs(start, target):
    queue = deque()
    queue.append((start, [start]))
    visited = set()

    nodes_expanded = 0

    while queue:
        current, path = queue.popleft()

        if current == target:
            return path, nodes_expanded

        if current in visited:
            continue

        visited.add(current)
        nodes_expanded += 1

        next_states = [current + 1, current - 1, current * 2]

        for state in next_states:
            if state >= 0 and state not in visited:
                queue.append((state, path + [state]))

    return None, nodes_expanded