from backend.ds.min_heap import MinHeap

def dijkstra(graph, sources, target, blocked_vertices=None):
    v_count = graph.vertex_count()
    is_blocked = [False] * v_count
    parent_vertex = [-1] * v_count
    parent_edge = [-1] * v_count
    heap = MinHeap()
    INF = float("inf")
    dist = [INF] * v_count

    if blocked_vertices is not None:
        for v in blocked_vertices:
            if 0<= v < v_count:
                is_blocked[v] = True

    if target < 0 or target >= v_count or is_blocked[target]:
        return {"reachable": False, "vertices": [], "road_count": 0, "edges": [], "total_weight": None}

    for s in sources:
        if 0 <= s < v_count and not is_blocked[s]:
            heap.insert((0, s))
            dist[s] = 0
            
    while not heap.is_empty():
        d, u = heap.extract_min()
        if not d == dist[u]:
            continue
        if u == target:
            break
        for edge in graph.get_incident_edges(u):
            if edge.owner is not None:
                continue
            v = edge.other(u)
            if is_blocked[v]:
                continue
            new_dist = d + edge.weight
            if new_dist < dist[v]:
                dist[v] = new_dist
                parent_vertex[v] = u
                parent_edge[v] = edge.edge_id
                heap.insert((new_dist, v))
    if dist[target] == INF:
        return {"reachable": False, "vertices": [], "road_count": 0, "edges": [], "total_weight": None}
    
    vertices = []
    edges = []
    curr = target
    
    while not curr == -1:
        vertices.append(curr)
        if not parent_edge[curr] == -1:
            edges.append(parent_edge[curr])
        curr = parent_vertex[curr]
    vertices.reverse()
    edges.reverse()
    return {"reachable": True, "vertices": vertices, "road_count": len(edges), "edges": edges, "total_weight": dist[target]}