def depth_limited_search(graph, current, target, limit, path, visited):
    """
    Helper function to perform Depth-Limited Search (DLS).
    Tracks 'visited' along the current recursion path to avoid cycles.
    """
    path.append(current)
    visited.add(current)

    # Base case: target node found
    if current == target:
        return True

    # Stop exploring deeper if the depth limit is reached
    if limit <= 0:
        path.pop()
        visited.remove(current)
        return False

    # Explore neighbors recursively
    for neighbor in graph.get(current, []):
        if neighbor not in visited:
            if depth_limited_search(graph, neighbor, target, limit - 1, path, visited):
                return True

    # Backtrack if target wasn't found down this branch
    path.pop()
    visited.remove(current)
    return False


def iterative_deepening_search(graph, start, target, max_depth=100):
    """
    Performs Iterative Deepening Search from 'start' to 'target'.
    Returns the shortest path as a list of nodes, or None if not found.
    """
    for depth in range(max_depth + 1):
        path = []
        visited = set()
        
        if depth_limited_search(graph, start, target, depth, path, visited):
            return path
            
    return None


# --- Example Usage ---
if __name__ == "__main__":
    # Adjacency list representation of a graph
    sample_graph = {
        'A': ['B', 'C'],
        'B': ['D', 'E'],
        'C': ['F', 'G'],
        'D': [],
        'E': ['H'],
        'F': [],
        'G': [],
        'H': []
    }

    start_node = 'A'
    target_node = 'H'

    result_path = iterative_deepening_search(sample_graph, start_node, target_node)

    if result_path:
        print(f"Path found from {start_node} to {target_node}: {' -> '.join(result_path)}")
    else:
        print(f"No path found from {start_node} to {target_node} within depth limit.")
