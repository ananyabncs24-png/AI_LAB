import heapq

def a_star(graph, heuristic, start, goal):

    # Priority queue: (f_cost, node)
    pq = [(heuristic[start], start)]

    # Actual cost from start to each node
    g = {node: float('inf') for node in graph}
    g[start] = 0

    # Store parent to reconstruct the path
    parent = {start: None}

    while pq:

        # Select node with minimum f cost
        f, current = heapq.heappop(pq)

        # Ignore outdated queue entries
        if f > g[current] + heuristic[current]:
            continue

        # Check if goal is reached
        if current == goal:
            path = []
            node = goal

            while node is not None:
                path.append(node)
                node = parent[node]

            path.reverse()
            return path, g[goal]

        # Explore neighbouring nodes
        for neighbour, cost in graph[current]:

            new_cost = g[current] + cost

            # Check if a cheaper path exists
            if new_cost < g[neighbour]:

                g[neighbour] = new_cost
                parent[neighbour] = current

                f = new_cost + heuristic[neighbour]

                heapq.heappush(pq, (f, neighbour))

    return None, float('inf')


# Graph representation
graph = {
    'A': [('B', 1), ('C', 4)],
    'B': [('A', 1), ('C', 2), ('D', 5)],
    'C': [('A', 4), ('B', 2), ('D', 1)],
    'D': [('B', 5), ('C', 1)]
}

# Heuristic values
heuristic = {
    'A': 4,
    'B': 3,
    'C': 1,
    'D': 0
}

path, cost = a_star(graph, heuristic, 'A', 'D')

print("Shortest path:", path)
print("Total cost:", cost)
