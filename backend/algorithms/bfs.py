from backend.ds.circular_queue import CircularQueue


def bfs(graph, sources, target, blocked_vertices=None):
    v_count = graph.vertex_count()
    is_blocked = [False] * v_count
    if blocked_vertices is not None:
        for v in blocked_vertices:
            if 0 <= v < v_count:
                is_blocked[v] = True

    if target < 0 or target >= v_count or is_blocked[target]:
        return {
            "reachable": False,
            "vertices": [],
            "road_count": 0,
            "edges": [],
            "total_weight": None,
        }

    visited = [False] * v_count
    parent_vertex = [-1] * v_count
    parent_edge = [-1] * v_count
    queue = CircularQueue()

    for s in sources:
        if 0 <= s < v_count and not is_blocked[s] and not visited[s]:
            visited[s] = True
            queue.enqueue(s)

    while not queue.is_empty():
        u = queue.dequeue()
        if u == target:
            break

        for edge in graph.get_incident_edges(u):
            if edge.owner is not None:
                continue
            v = edge.other(u)
            if is_blocked[v] or visited[v]:
                continue
            visited[v] = True
            parent_vertex[v] = u
            parent_edge[v] = edge.edge_id
            queue.enqueue(v)

    if not visited[target]:
        return {
            "reachable": False,
            "vertices": [],
            "road_count": 0,
            "edges": [],
            "total_weight": None,
        }

    vertices = []
    edges = []
    curr = target
    while curr != -1:
        vertices.append(curr)
        if parent_edge[curr] != -1:
            edges.append(parent_edge[curr])
        curr = parent_vertex[curr]

    vertices.reverse()
    edges.reverse()

    total_weight = 0
    for eid in edges:
        total_weight += graph.get_edge(eid).weight

    return {
        "reachable": True,
        "vertices": vertices,
        "road_count": len(edges),
        "edges": edges,
        "total_weight": total_weight,
    }
