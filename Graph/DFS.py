# DFS is a graph traversal algorithm that explores as far as possible along each branch before backtracking. 
# It uses a stack data structure (either explicitly or through recursion) to keep track of the nodes to be explored. 
# The algorithm starts at a given node and explores its neighbors before moving on to the neighbors' neighbors, and so on.

# Data Structure: Stack / Recursion 
# Time Complexity: O(V + E) where V is the number of vertices and E is the number of edges in the graph
# Space Complexity: O(V) where V is the number of vertices in the graph(Recursive Stack)

# Depth-First Search (DFS) implementation
def dfs(graph, node, visited=None):
    if visited is None:
        visited = set()

    # Check if the node has already been visited
    if node not in visited:
        # Process the current node (e.g., print it)
        print(node)
        visited.add(node)

        # Recursively visit all unvisited neighbors
        for neighbor in graph.get(node, []):
            dfs(graph, neighbor, visited)


if __name__ == "__main__":
    # Define a sample graph as an adjacency list
    graph = {
        'A': ['B', 'C'],
        'B': ['A', 'D', 'E'],
        'C': ['A', 'F'],
        'D': ['B'],
        'E': ['B', 'F'],
        'F': ['C', 'E']
    }

    # Perform DFS starting from node 'A'
    dfs(graph, 'A')