import abc
from typing import List

class Graph(abc.ABC):
    """
    Base (abstract) Graph class.
    """
    def __init__(self, num_vertices: int, directed: bool = False) -> None:
        """
        Parameters:
        num_vertices (int): number of vertices in the graph
        directed (bool): True for directed graph, False for undirected
        """
        self.num_vertices = num_vertices
        self.directed = directed

    @abc.abstractmethod
    def add_edge(self, v1: int, v2: int, weight: int = 1) -> None:
        """Connects two vertices and assigns weight to the edge."""
        raise NotImplementedError

    @abc.abstractmethod
    def get_adjacent_vertices(self, v: int) -> List[int]:
        """Returns list of neighboring vertices."""
        raise NotImplementedError
            
    @abc.abstractmethod
    def get_indegree(self, v: int) -> int:
        """Returns indegree of vertex v."""
        raise NotImplementedError

    @abc.abstractmethod
    def get_edge_weight(self, v1: int, v2: int) -> float:
        """Returns weight of edge between v1 and v2."""
        raise NotImplementedError

    @abc.abstractmethod
    def display(self) -> None:
        """Prints the whole graph."""
        raise NotImplementedError


class AdjacencyMatrixGraph(Graph):
    """
    Graph implementation using an adjacency matrix.
    """

    def __init__(self, num_vertices: int, directed: bool = False) -> None:
        super().__init__(num_vertices, directed)
        self.matrix = [[0 for _ in range(num_vertices)] for _ in range(num_vertices)]

    def add_edge(self, v1: int, v2: int, weight: int = 1) -> None:
        """Connects two vertices."""
        if v1 >= self.num_vertices or v2 >= self.num_vertices or v1 < 0 or v2 < 0:
            raise ValueError(f"Vertices {v1} and {v2} are out of bounds")
        
        if weight < 1:
            raise ValueError("An edge cannot have weight < 1")

        self.matrix[v1][v2] = weight
        if not self.directed:
            self.matrix[v2][v1] = weight

    def get_adjacent_vertices(self, v: int) -> List[int]:
        """Returns list of neighboring vertices."""
        if v < 0 or v >= self.num_vertices:
            raise ValueError(f"Cannot access vertex {v}")
        
        adjacent_vertices: List[int] = []
        for i in range(self.num_vertices):
            if self.matrix[v][i] > 0:
                adjacent_vertices.append(i)
        return adjacent_vertices

    def get_indegree(self, v: int) -> int:
        """Returns indegree of vertex v."""
        if v < 0 or v >= self.num_vertices:
            raise ValueError(f"Cannot access vertex {v}")

        indegree = 0
        for i in range(self.num_vertices):
            if self.matrix[i][v] > 0:
                indegree += 1
        return indegree
        
    def get_edge_weight(self, v1: int, v2: int) -> float:
        """Returns weight of edge between two vertices."""
        return self.matrix[v1][v2]

    def display(self) -> None:
        """Prints the whole graph."""
        for i in range(self.num_vertices):
            for v in self.get_adjacent_vertices(i):
                print(i, "--->", v)


def bfs(graph: Graph, start_vertex: int) -> List[int]:
    """BFS traversal implementation"""
    if start_vertex < 0 or start_vertex >= graph.num_vertices:
        raise ValueError(f"Cannot access vertex {start_vertex}")    
    visited = [False] * graph.num_vertices
    result = []
    queue = [start_vertex]
    visited[start_vertex] = True
    
    while queue:
        vertex = queue.pop(0)
        result.append(vertex)
        for neighbor in graph.get_adjacent_vertices(vertex):
            if not visited[neighbor]:
                visited[neighbor] = True
                queue.append(neighbor)
    return result


def dfs(graph: Graph, start_vertex: int, visited: List[bool] = None, result: List[int] = None) -> List[int]:
    """DFS Traversal Implementation (recursive)"""
    if visited is None:
        visited = [False] * graph.num_vertices
    if result is None:
        result = []
    
    if start_vertex < 0 or start_vertex >= graph.num_vertices:
        raise ValueError(f"Vertex {start_vertex} is out of bounds")
    
    visited[start_vertex] = True
    result.append(start_vertex)
    
    for neighbor in graph.get_adjacent_vertices(start_vertex):
        if not visited[neighbor]:
            dfs(graph, neighbor, visited, result)
    
    return result


def dfs_iterative(graph: Graph, start_vertex: int) -> List[int]:
    """DFS Traversal Implementation (iterative using stack)"""
    if start_vertex < 0 or start_vertex >= graph.num_vertices:
        raise ValueError(f"Vertex {start_vertex} is out of bounds")    
    visited = [False] * graph.num_vertices
    result = []
    stack = [start_vertex]
    
    while stack:
        vertex = stack.pop()
        if not visited[vertex]:
            visited[vertex] = True
            result.append(vertex)
            neighbors = graph.get_adjacent_vertices(vertex)
            for neighbor in reversed(neighbors):
                if not visited[neighbor]:
                    stack.append(neighbor)    
    return result


if __name__ == "__main__":
    print("Creating graph with 9 vertices (0-8)...")
    g = AdjacencyMatrixGraph(9, directed=False)
    g.add_edge(0, 1)
    g.add_edge(0, 3)
    g.add_edge(0, 4)
    g.add_edge(1, 2)
    g.add_edge(1, 4)
    g.add_edge(2, 5)
    g.add_edge(3, 4)
    g.add_edge(3, 6)
    g.add_edge(4, 5)
    g.add_edge(4, 7)
    g.add_edge(5, 8)
    g.add_edge(6, 7)
    g.add_edge(7, 8)
    print("\nGraph structure:")
    g.display()    
    print("\n" + "="*50)
    print("BFS Traversal starting from vertex 0:")
    bfs_result = bfs(g, 0)
    print(bfs_result)
    print("\n" + "="*50)
    print("DFS Traversal (recursive) starting from vertex 0:")
    dfs_result = dfs(g, 0)
    print(dfs_result)   
    print("\n" + "="*50)
    print("DFS Traversal (iterative) starting from vertex 0:")
    dfs_iter_result = dfs_iterative(g, 0)
    print(dfs_iter_result)
    print("\n" + "="*50)
    print("TESTING WITH DIFFERENT STARTING NODES")
    print("="*50)
    for start in [3, 5, 8]:
        print(f"\nStarting from node {start}:")
        print(f"  BFS: {bfs(g, start)}")
        print(f"  DFS: {dfs(g, start)}")