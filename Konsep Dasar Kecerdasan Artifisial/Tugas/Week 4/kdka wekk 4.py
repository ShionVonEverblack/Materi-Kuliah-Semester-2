from __future__ import annotations

from collections import deque
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple

try:
    import folium
except ImportError:
    folium = None

Node = str
WeightedGraph = Dict[Node, List[Tuple[Node, float]]]

# -------------------------
# 1) DATA: koordinat kota
# -------------------------
COORDS: Dict[Node, Tuple[float, float]] = {
    "Kediri": (-7.8167, 112.0167),
    "Nganjuk": (-7.599122, 111.910515),
    "Jombang": (-7.546839, 112.226479),
    "Mojokerto": (-7.4664, 112.4338),
    "Sidoarjo": (-7.4478, 112.7183),
    "Surabaya": (-7.24917, 112.75083),
    "Malang": (-7.9797, 112.6304),
    "Blitar": (-8.0983, 112.1681),
}

# -------------------------
# 2) DATA: edge + jarak (km)
# -------------------------
EDGES: List[Tuple[Node, Node, float]] = [
    ("Kediri", "Nganjuk", 31.23),
    ("Kediri", "Jombang", 45.82),
    ("Nganjuk", "Mojokerto", 72.5),
    ("Jombang", "Mojokerto", 27.6),
    ("Mojokerto", "Sidoarjo", 38.4),
    ("Sidoarjo", "Surabaya", 23.5),
    ("Mojokerto", "Surabaya", 51.7),
    ("Kediri", "Malang", 98.7),
    ("Malang", "Surabaya", 96.9),
    ("Kediri", "Blitar", 44.21),
    ("Blitar", "Malang", 78.11),
]

# Urutan tetangga agar manual dan program konsisten
NEIGHBOR_ORDER: Dict[Node, List[Node]] = {
    "Kediri": ["Nganjuk", "Jombang", "Blitar", "Malang"],
    "Nganjuk": ["Kediri", "Mojokerto"],
    "Jombang": ["Kediri", "Mojokerto"],
    "Mojokerto": ["Nganjuk", "Jombang", "Sidoarjo", "Surabaya"],
    "Sidoarjo": ["Mojokerto", "Surabaya"],
    "Blitar": ["Kediri", "Malang"],
    "Malang": ["Kediri", "Blitar", "Surabaya"],
    "Surabaya": ["Mojokerto", "Sidoarjo", "Malang"],
}


def build_graph(edges: List[Tuple[Node, Node, float]]) -> WeightedGraph:
    graph: WeightedGraph = {}
    for a, b, dist in edges:
        graph.setdefault(a, []).append((b, dist))
        graph.setdefault(b, []).append((a, dist))
    return graph


def apply_neighbor_order(graph: WeightedGraph, order: Dict[Node, List[Node]]) -> None:
    for node, neighbors in graph.items():
        weight_by_neighbor = {nbr: w for nbr, w in neighbors}
        preferred = order.get(node, [])
        ordered = [(nbr, weight_by_neighbor[nbr]) for nbr in preferred if nbr in weight_by_neighbor]
        extras = sorted([nbr for nbr in weight_by_neighbor if nbr not in preferred])
        ordered.extend((nbr, weight_by_neighbor[nbr]) for nbr in extras)
        graph[node] = ordered


def reconstruct_path(parent: Dict[Node, Optional[Node]], goal: Node) -> Optional[List[Node]]:
    if goal not in parent:
        return None
    path: List[Node] = []
    current: Optional[Node] = goal
    while current is not None:
        path.append(current)
        current = parent[current]
    path.reverse()
    return path


def bfs(graph: WeightedGraph, start: Node, goal: Node) -> Tuple[Optional[List[Node]], List[Node]]:
    queue: deque[Node] = deque([start])
    visited: Set[Node] = {start}
    parent: Dict[Node, Optional[Node]] = {start: None}
    visit_order: List[Node] = []

    while queue:
        node = queue.popleft()
        visit_order.append(node)
        if node == goal:
            break
        for neighbor, _ in graph.get(node, []):
            if neighbor in visited:
                continue
            visited.add(neighbor)
            parent[neighbor] = node
            queue.append(neighbor)

    return reconstruct_path(parent, goal), visit_order


def dfs(graph: WeightedGraph, start: Node, goal: Node) -> Tuple[Optional[List[Node]], List[Node]]:
    parent: Dict[Node, Optional[Node]] = {start: None}
    visit_order: List[Node] = []
    visited: Set[Node] = set()

    def _dfs(node: Node) -> bool:
        visited.add(node)
        visit_order.append(node)
        if node == goal:
            return True
        for neighbor, _ in graph.get(node, []):
            if neighbor in visited:
                continue
            parent[neighbor] = node
            if _dfs(neighbor):
                return True
        return False

    found = _dfs(start)
    if not found:
        return None, visit_order
    return reconstruct_path(parent, goal), visit_order


def dls(
    graph: WeightedGraph,
    node: Node,
    goal: Node,
    limit: int,
    path: List[Node],
) -> Optional[List[Node]]:
    if node == goal:
        return path
    if limit == 0:
        return None

    for neighbor, _ in graph.get(node, []):
        if neighbor in path:
            continue
        found = dls(graph, neighbor, goal, limit - 1, path + [neighbor])
        if found is not None:
            return found
    return None


def ids(
    graph: WeightedGraph,
    start: Node,
    goal: Node,
    max_depth: int,
) -> Tuple[Optional[List[Node]], List[str]]:
    logs: List[str] = []
    for depth in range(max_depth + 1):
        result = dls(graph, start, goal, depth, [start])
        if result:
            msg = f"Limit={depth} -> FOUND: {' -> '.join(result)}"
            logs.append(msg)
            return result, logs
        logs.append(f"Limit={depth} -> Not found")
    return None, logs


def edge_weight(graph: WeightedGraph, a: Node, b: Node) -> float:
    for neighbor, dist in graph.get(a, []):
        if neighbor == b:
            return dist
    raise ValueError(f"Edge tidak ditemukan: {a} - {b}")


def path_distance_km(graph: WeightedGraph, path: List[Node]) -> float:
    return sum(edge_weight(graph, path[i], path[i + 1]) for i in range(len(path) - 1))


def draw_path_layer(
    m: Any,
    graph: WeightedGraph,
    coords: Dict[Node, Tuple[float, float]],
    path: Optional[List[Node]],
    name: str,
    color: str,
) -> None:
    group = folium.FeatureGroup(name=name)
    if path and len(path) >= 2:
        for i in range(len(path) - 1):
            a, b = path[i], path[i + 1]
            dist = edge_weight(graph, a, b)
            folium.PolyLine(
                locations=[coords[a], coords[b]],
                tooltip=f"{name}: {a} -> {b} ({dist:.2f} km)",
                color=color,
                weight=7,
                opacity=0.9,
            ).add_to(group)
    group.add_to(m)


def make_map(
    graph: WeightedGraph,
    coords: Dict[Node, Tuple[float, float]],
    edges: List[Tuple[Node, Node, float]],
    bfs_path: Optional[List[Node]],
    dfs_path: Optional[List[Node]],
    ids_path: Optional[List[Node]],
    out_html: str = "peta_rute_kediri_surabaya.html",
) -> None:
    if folium is None:
        raise RuntimeError("Folium belum terpasang. Jalankan: pip install folium")

    center_lat = sum(lat for lat, _ in coords.values()) / len(coords)
    center_lon = sum(lon for _, lon in coords.values()) / len(coords)
    m = folium.Map(location=[center_lat, center_lon], zoom_start=9)

    base_edges = folium.FeatureGroup(name="Semua Edge")
    for a, b, dist in edges:
        folium.PolyLine(
            locations=[coords[a], coords[b]],
            tooltip=f"{a} - {b}: {dist:.2f} km",
            color="gray",
            weight=3,
            opacity=0.65,
        ).add_to(base_edges)
    base_edges.add_to(m)

    for city, (lat, lon) in coords.items():
        marker_color = "blue"
        if city == "Kediri":
            marker_color = "green"
        elif city == "Surabaya":
            marker_color = "red"
        folium.Marker(
            location=[lat, lon],
            popup=city,
            tooltip=city,
            icon=folium.Icon(color=marker_color),
        ).add_to(m)

    draw_path_layer(m, graph, coords, bfs_path, "Path BFS", "blue")
    draw_path_layer(m, graph, coords, dfs_path, "Path DFS", "purple")
    draw_path_layer(m, graph, coords, ids_path, "Path IDS", "red")

    folium.LayerControl(collapsed=False).add_to(m)
    m.save(out_html)


def print_result(name: str, graph: WeightedGraph, path: Optional[List[Node]], order: List[Node]) -> None:
    print(f"\n=== {name} ===")
    print("Urutan kunjungan:", " -> ".join(order))
    if path:
        distance = path_distance_km(graph, path)
        print("Path:", " -> ".join(path))
        print(f"Total jarak: {distance:.2f} km")
    else:
        print("Path: Tidak ditemukan")


if __name__ == "__main__":
    start_node = "Kediri"
    goal_node = "Surabaya"
    max_depth_ids = 10

    graph_data = build_graph(EDGES)
    apply_neighbor_order(graph_data, NEIGHBOR_ORDER)

    bfs_path_result, bfs_order = bfs(graph_data, start_node, goal_node)
    dfs_path_result, dfs_order = dfs(graph_data, start_node, goal_node)
    ids_path_result, ids_logs = ids(graph_data, start_node, goal_node, max_depth_ids)

    print("START:", start_node)
    print("GOAL :", goal_node)

    print_result("BFS", graph_data, bfs_path_result, bfs_order)
    print_result("DFS", graph_data, dfs_path_result, dfs_order)

    print("\n=== IDS (Iterative Deepening Search) ===")
    for line in ids_logs:
        print(line)
    if ids_path_result:
        ids_distance = path_distance_km(graph_data, ids_path_result)
        print("Final Path:", " -> ".join(ids_path_result))
        print(f"Total jarak: {ids_distance:.2f} km")
    else:
        print("Final Path: Tidak ditemukan sampai batas kedalaman.")

    output_file = Path(__file__).with_name("peta_rute_kediri_surabaya.html")
    if folium is not None:
        make_map(
            graph_data,
            COORDS,
            EDGES,
            bfs_path_result,
            dfs_path_result,
            ids_path_result,
            out_html=str(output_file),
        )
        print(f"\nMap disimpan ke: {output_file}")
    else:
        print("\nMap belum dibuat karena Folium tidak tersedia.")
        print("Install dulu: pip install folium")
