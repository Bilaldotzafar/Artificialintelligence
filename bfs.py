from collections import deque


def bfs(graph, start, goal):
    """Return True if `goal` is reachable from `start` using BFS.

    Also prints the nodes as they are visited.
    """
    queue = deque([start])
    visited = {start}

    while queue:
        node = queue.popleft()
        print(node)

        if node == goal:
            return True

        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    # exhausted without finding goal
    return False


graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': []
}


if __name__ == '__main__':
    result = bfs(graph, 'A', 'F')
    print('Found:' if result else 'Not found:', result)



