# Graph Traversal for Autonomous Room Cleaning Robot
# Using Adjacency List Representation

from collections import deque

class Graph:
    def __init__(self):
        # Adjacency list to store graph
        self.graph = {}

    # Add edge between two nodes (undirected graph)
    def add_edge(self, u, v):
        if u not in self.graph:
            self.graph[u] = []
        if v not in self.graph:
            self.graph[v] = []
        
        self.graph[u].append(v)
        self.graph[v].append(u)

    # Breadth First Search (Shortest Path / Nearest Dirt)
    def bfs(self, start):
        visited = set()
        queue = deque()

        visited.add(start)
        queue.append(start)

        traversal = []

        while queue:
            node = queue.popleft()
            traversal.append(node)

            for neighbor in self.graph[node]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)

        return traversal

    # Depth First Search (Explore All Paths)
    def dfs(self, start):
        visited = set()
        traversal = []

        def dfs_util(node):
            visited.add(node)
            traversal.append(node)

            for neighbor in self.graph[node]:
                if neighbor not in visited:
                    dfs_util(neighbor)

        dfs_util(start)
        return traversal


# ---------------- MAIN PROGRAM ----------------

if __name__ == "__main__":
    g = Graph()

    # Example room layout (nodes = positions)
    edges = [
        ('A', 'B'), ('A', 'C'),
        ('B', 'D'), ('B', 'E'),
        ('C', 'F'),
        ('E', 'F')
    ]

    # Add edges to graph
    for u, v in edges:
        g.add_edge(u, v)

    start_node = 'A'  # Robot starting position

    print("Room Layout (Adjacency List):")
    for node in g.graph:
        print(node, "->", g.graph[node])

    # BFS Traversal
    bfs_result = g.bfs(start_node)
    print("\nBFS Traversal (Shortest Path Exploration):")
    print(" -> ".join(bfs_result))

    # DFS Traversal
    dfs_result = g.dfs(start_node)
    print("\nDFS Traversal (Full Exploration):")
    print(" -> ".join(dfs_result))