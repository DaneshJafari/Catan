from backend.ds.dynamic_array import DynamicArray

class GraphEdge:

    def __init__(self, edge_id, u, v, weight=1, owner=None):
        if weight <= 0:
            raise ValueError("weight must be positive")
        self.edge_id = edge_id
        self.u = u
        self.v = v
        self.weight = weight
        self.owner = owner

    def other(self, vertex_id):
        if vertex_id == self.u:
            return self.v
        elif vertex_id == self.v:
            return self.u
        else:
            raise ValueError("vertex_id is not part of this edge")

class Graph:

    def __init__(self):
        self._vertices = DynamicArray()
        self._edges = DynamicArray()
        self._adjacency = DynamicArray()
        
    def vertex_count(self):
        return self._vertices.size()

    def edge_count(self):
        return self._edges.size()

    def _validate_vertex(self, vertex_id):
        if vertex_id < 0 or vertex_id >= self.vertex_count():
            raise IndexError("vertex_id out of range")

    def add_vertex(self, data=None):
        self._vertices.append(data)
        self._adjacency.append(DynamicArray())
        return self.vertex_count() - 1

    def get_vertex_data(self, vertex_id):
        self._validate_vertex(vertex_id)
        return self._vertices[vertex_id]

    def set_vertex_data(self, vertex_id, data):
        self._validate_vertex(vertex_id)
        self._vertices[vertex_id] = data

    def add_edge(self, u, v, weight=1, owner=None):
        self._validate_vertex(u)
        self._validate_vertex(v)
        if u == v:
            raise ValueError("Cannot add self-loop edge")
        if weight <= 0:
            raise ValueError("weight must be positive")
        if self.has_edge(u, v):
            raise ValueError("Edge already exists between u and v")
        edge_id = self.edge_count()
        edge = GraphEdge(edge_id, u, v, weight, owner)
        self._edges.append(edge)
        self._adjacency[u].append(edge)
        self._adjacency[v].append(edge)
        return edge

    def get_edge(self, edge_id):
        if edge_id < 0 or edge_id >= self.edge_count():
            raise IndexError("edge_id out of range")
        return self._edges[edge_id]

    def get_edge_between(self, u, v):
        self._validate_vertex(u)
        self._validate_vertex(v)
        for edge in self._adjacency[u]:
            if edge.other(u) == v:
                return edge
        return None

    def has_edge(self, u, v):
        return self.get_edge_between(u, v) is not None

    def get_incident_edges(self, u):
        self._validate_vertex(u)
        return self._adjacency[u]

    def get_neighbors(self, u):
        self._validate_vertex(u)
        return [edge.other(u) for edge in self._adjacency[u]]

    def degree(self, u):
        self._validate_vertex(u)
        return len(self._adjacency[u])

