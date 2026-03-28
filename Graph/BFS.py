# BFS is a graph traversal algorithm that explores all the neighbors of a node before moving on to the neighbors' neighbors. 
# It uses a queue data structure to keep track of the nodes to be explored. 
# The algorithm starts at a given node and explores all its neighbors before moving on to the next level of neighbors, and so on.

# Data Structure: Queue 
# Time Complexity: O(V + E) where V is the number of vertices and E is the number of edges in the graph
# Space Complexity: O(V) where V is the number of vertices in the graph(Queue)

from collections import deque

# Breadth-First Search (BFS) implementation
def bfs(graph, start):
    # Set to keep track of visited nodes
    visited = set()
    # Queue for BFS
    q = deque([start])

    # Check if the start node exists in the graph
    if start not in graph:
        print("Start node not in graph")
        return

    # BFS traversal
    while q:
        node = q.popleft()
        if node not in visited:
            # Process the current node (e.g., print it)
            print(node)
            visited.add(node)
            # Add all unvisited neighbors to the queue
            q.extend(neighbor for neighbor in graph[node] if neighbor not in visited)

# Example usage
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

    # Perform BFS starting from node 'A'
    bfs(graph, 'A')