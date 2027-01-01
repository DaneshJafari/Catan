from backend.ds.dynamic_array import DynamicArray


def find_longest_road(graph, player_id, blocked_vertices=None):
    v_count = graph.vertex_count()
    e_count = graph.edge_count()

    is_blocked = [False] * v_count
    if blocked_vertices is not None:
        for v in blocked_vertices:
            if 0 <= v < v_count:
                is_blocked[v] = True

    visited_edges = [False] * e_count
    current_path = DynamicArray()
    best_path = DynamicArray()

    for v in range(v_count):
        has_own_road = False
        for edge in graph.get_incident_edges(v):
            if edge.owner == player_id:
                has_own_road = True
                break
        if not has_own_road:
            continue

        _dfs(
            graph=graph,
            current_vertex=v,
            player_id=player_id,
            is_blocked=is_blocked,
            visited_edges=visited_edges,
            current_path=current_path,
            best_path=best_path,
        )

    return len(best_path), list(best_path)


def _dfs(
    graph,
    current_vertex,
    player_id,
    is_blocked,
    visited_edges,
    current_path,
    best_path,
):
    for edge in graph.get_incident_edges(current_vertex):
        if edge.owner != player_id:
            continue
        if visited_edges[edge.edge_id]:
            continue

        next_vertex = edge.other(current_vertex)

        visited_edges[edge.edge_id] = True
        current_path.append(edge.edge_id)

        if len(current_path) > len(best_path):
            best_path.clear()
            for i in range(len(current_path)):
                best_path.append(current_path[i])

        if not is_blocked[next_vertex]:
            _dfs(
                graph,
                next_vertex,
                player_id,
                is_blocked,
                visited_edges,
                current_path,
                best_path,
            )

        current_path.pop()
        visited_edges[edge.edge_id] = False
