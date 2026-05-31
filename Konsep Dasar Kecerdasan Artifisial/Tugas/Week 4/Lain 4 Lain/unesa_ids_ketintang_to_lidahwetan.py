import os
from typing import Any, Callable, Dict, List, Optional, Tuple

import matplotlib.pyplot as plt


START = "UNESA Ketintang"
GOAL = "UNESA Lidah Wetan"

CUT_OFF = "__cutoff__"
FAILURE = "__failure__"


COORD: Dict[str, Tuple[float, float]] = {
    "UNESA Ketintang": (-7.313248, 112.728332),
    "W1 Ketintang Exit": (-7.3122, 112.7248),
    "W2 Ahmad Yani": (-7.3110, 112.7195),
    "W3 Wonokromo": (-7.3096, 112.7135),
    "W4 Diponegoro": (-7.3077, 112.7072),
    "W5 Mayjen Sungkono": (-7.3064, 112.7008),
    "W6 Satelit": (-7.3049, 112.6948),
    "W7 Wiyung": (-7.3034, 112.6889),
    "W8 Babatan": (-7.3022, 112.6838),
    "W9 Lakarsantri": (-7.3016, 112.6782),
    "W10 Lidah Kulon": (-7.3010, 112.6755),
    "UNESA Lidah Wetan": (-7.3006159, 112.6727593),
}


EDGE_LIST: List[Tuple[str, str]] = [
    ("UNESA Ketintang", "W1 Ketintang Exit"),
    ("W1 Ketintang Exit", "W2 Ahmad Yani"),
    ("W2 Ahmad Yani", "W3 Wonokromo"),
    ("W3 Wonokromo", "W4 Diponegoro"),
    ("W4 Diponegoro", "W5 Mayjen Sungkono"),
    ("W2 Ahmad Yani", "W5 Mayjen Sungkono"),
    ("W5 Mayjen Sungkono", "W6 Satelit"),
    ("W6 Satelit", "W7 Wiyung"),
    ("W7 Wiyung", "W8 Babatan"),
    ("W6 Satelit", "W8 Babatan"),
    ("W7 Wiyung", "W9 Lakarsantri"),
    ("W9 Lakarsantri", "W10 Lidah Kulon"),
    ("W8 Babatan", "W10 Lidah Kulon"),
    ("W10 Lidah Kulon", "UNESA Lidah Wetan"),
]


def build_graph(edge_list: List[Tuple[str, str]], nodes: List[str]) -> Dict[str, List[str]]:
    graph_raw: Dict[str, set] = {node: set() for node in nodes}
    for u, v in edge_list:
        graph_raw.setdefault(u, set()).add(v)
        graph_raw.setdefault(v, set()).add(u)
    return {k: sorted(v) for k, v in graph_raw.items()}


GRAPH = build_graph(EDGE_LIST, list(COORD.keys()))


def validate_graph(graph: Dict[str, List[str]], coord: Dict[str, Tuple[float, float]]) -> bool:
    errors: List[str] = []
    for node, neighbors in graph.items():
        if node not in coord:
            errors.append(f"Node '{node}' ada di GRAPH tetapi tidak ada di COORD")
        for nb in neighbors:
            if nb == node:
                errors.append(f"Self-loop terdeteksi pada node '{node}'")
            if nb not in coord:
                errors.append(f"Neighbor '{nb}' dari '{node}' tidak ada di COORD")
            if nb not in graph:
                errors.append(f"Neighbor '{nb}' dari '{node}' tidak ada sebagai key GRAPH")
            elif node not in graph[nb]:
                errors.append(f"Edge tidak konsisten undirected: '{node}' -> '{nb}' tanpa balik")

    if errors:
        raise ValueError("Validasi GRAPH gagal:\n" + "\n".join(errors))
    return True


def recursive_dls(
    node: str,
    goal: str,
    limit: int,
    path: List[str],
    graph: Dict[str, List[str]],
    on_expand: Optional[Callable[..., None]],
):
    if on_expand:
        on_expand(node=node, limit=limit, path=path)
    if node == goal:
        return path
    if limit == 0:
        return CUT_OFF

    cutoff_occurred = False
    for nb in graph[node]:
        if nb in path:
            continue
        result = recursive_dls(nb, goal, limit - 1, path + [nb], graph, on_expand)
        if result == CUT_OFF:
            cutoff_occurred = True
        elif result != FAILURE:
            return result

    return CUT_OFF if cutoff_occurred else FAILURE


def depth_limited_search(
    graph: Dict[str, List[str]],
    start: str,
    goal: str,
    limit: int,
    *,
    on_expand: Optional[Callable[..., None]] = None,
):
    return recursive_dls(start, goal, limit, [start], graph, on_expand)


def iterative_deepening_search(
    graph: Dict[str, List[str]],
    start: str,
    goal: str,
    *,
    max_depth: Optional[int] = None,
    viz_callback: Optional[Callable[..., None]] = None,
):
    if max_depth is None:
        max_depth = len(graph) - 1

    global_step = 0
    all_logs: List[Dict[str, Any]] = []

    for depth in range(0, max_depth + 1):
        iteration_expands = 0

        def on_expand(node: str, limit: int, path: List[str]):
            nonlocal iteration_expands, global_step
            iteration_expands += 1
            global_step += 1

            row = {
                "global_step": global_step,
                "depth_limit": depth,
                "node": node,
                "remaining_limit": limit,
                "path": list(path),
            }
            all_logs.append(row)

            if viz_callback:
                viz_callback(
                    global_step=global_step,
                    depth_limit=depth,
                    current=node,
                    path=list(path),
                    visited_nodes=set(path),
                    frontier_nodes=None,
                )

        result = depth_limited_search(graph, start, goal, depth, on_expand=on_expand)
        result_label = "FOUND" if isinstance(result, list) else result
        print(f"[IDS] depth_limit={depth} expands={iteration_expands} result={result_label}")

        if result != CUT_OFF:
            return result, all_logs

    return FAILURE, all_logs


def unique_undirected_edges(graph: Dict[str, List[str]]) -> List[Tuple[str, str]]:
    edges = set()
    for u, neighbors in graph.items():
        for v in neighbors:
            if u == v:
                continue
            a, b = sorted((u, v))
            edges.add((a, b))
    return sorted(edges)


def draw_map_step(
    *,
    coord: Dict[str, Tuple[float, float]],
    graph_edges: List[Tuple[str, str]],
    current: str,
    path: List[str],
    start: str,
    goal: str,
    depth_limit: int,
    global_step: int,
    out_png_path: Optional[str] = None,
) -> None:
    fig, ax = plt.subplots(figsize=(12, 8), dpi=120)
    ax.set_title(f"IDS Step {global_step} | depth_limit={depth_limit} | current={current}")

    for u, v in graph_edges:
        lat_u, lon_u = coord[u]
        lat_v, lon_v = coord[v]
        ax.plot([lon_u, lon_v], [lat_u, lat_v], color="#9AA0A6", linewidth=1.6, zorder=1)

    path_set = set(path)
    if len(path) > 1:
        path_lats = [coord[n][0] for n in path]
        path_lons = [coord[n][1] for n in path]
        ax.plot(path_lons, path_lats, color="#0057FF", linewidth=3.8, zorder=2)

    lats = [lat for lat, _ in coord.values()]
    lons = [lon for _, lon in coord.values()]
    lat_pad = max((max(lats) - min(lats)) * 0.08, 0.0015)
    lon_pad = max((max(lons) - min(lons)) * 0.08, 0.0015)
    text_dx = lon_pad * 0.15
    text_dy = lat_pad * 0.12

    for node, (lat, lon) in coord.items():
        if node == start:
            color, size, label = "#16A34A", 120, "START"
        elif node == goal:
            color, size, label = "#DC2626", 120, "GOAL"
        elif node == current:
            color, size, label = "#EA580C", 130, "CURRENT"
        elif node in path_set:
            color, size, label = "#2563EB", 95, "PATH"
        else:
            color, size, label = "#6B7280", 70, "NODE"

        ax.scatter(lon, lat, s=size, c=color, edgecolors="black", linewidths=0.45, zorder=3)
        ax.text(
            lon + text_dx,
            lat + text_dy,
            f"{node} ({label})",
            fontsize=7,
            color="#111827",
            zorder=4,
        )

    ax.set_xlabel("Longitude")
    ax.set_ylabel("Latitude")
    ax.set_xlim(min(lons) - lon_pad, max(lons) + lon_pad)
    ax.set_ylim(min(lats) - lat_pad, max(lats) + lat_pad)
    ax.grid(True, linestyle="--", linewidth=0.5, alpha=0.5)
    fig.tight_layout()

    if out_png_path:
        out_dir = os.path.dirname(out_png_path)
        if out_dir:
            os.makedirs(out_dir, exist_ok=True)
        fig.savefig(out_png_path, bbox_inches="tight")

    plt.close(fig)


def main() -> None:
    validate_graph(GRAPH, COORD)
    num_edges = sum(len(v) for v in GRAPH.values()) // 2
    print(f"Graph validation OK. Nodes={len(GRAPH)}, Edges={num_edges}")

    output_dir = "output_ids_steps_py_png"
    os.makedirs(output_dir, exist_ok=True)
    graph_edges = unique_undirected_edges(GRAPH)
    saved_steps: List[Dict[str, Any]] = []

    def viz_callback(
        *,
        global_step: int,
        depth_limit: int,
        current: str,
        path: List[str],
        visited_nodes=None,
        frontier_nodes=None,
    ):
        step_file = os.path.join(output_dir, f"step_{global_step:04d}_limit_{depth_limit:02d}.png")
        draw_map_step(
            coord=COORD,
            graph_edges=graph_edges,
            current=current,
            path=path,
            start=START,
            goal=GOAL,
            depth_limit=depth_limit,
            global_step=global_step,
            out_png_path=step_file,
        )
        saved_steps.append(
            {
                "global_step": global_step,
                "depth_limit": depth_limit,
                "current": current,
                "path": list(path),
                "file": step_file,
            }
        )

    result_path, all_logs = iterative_deepening_search(
        GRAPH,
        START,
        GOAL,
        max_depth=None,
        viz_callback=viz_callback,
    )

    print("\nTotal expand:", len(all_logs))
    print("Total file PNG step:", len(saved_steps))

    if isinstance(result_path, list):
        print("PATH FINAL (FOUND):")
        print(result_path)
        goal_log = next((row for row in reversed(all_logs) if row["node"] == GOAL), None)
        if goal_log:
            print(
                f"Goal ditemukan pada global_step={goal_log['global_step']} "
                f"depth_limit={goal_log['depth_limit']}"
            )
    else:
        print("HASIL:", result_path)
        print("Graf tidak memiliki rute dari START ke GOAL.")

    print("\nContoh log detail (10 pertama):")
    for row in all_logs[:10]:
        print(
            f"step={row['global_step']:03d} depth={row['depth_limit']} "
            f"node={row['node']} rem={row['remaining_limit']} path={row['path']}"
        )

    if isinstance(result_path, list):
        final_png = os.path.join(output_dir, "final_route.png")
        final_depth = all_logs[-1]["depth_limit"] if all_logs else 0
        final_step = all_logs[-1]["global_step"] if all_logs else 0
        draw_map_step(
            coord=COORD,
            graph_edges=graph_edges,
            current=result_path[-1],
            path=result_path,
            start=START,
            goal=GOAL,
            depth_limit=final_depth,
            global_step=final_step,
            out_png_path=final_png,
        )
        print(f"Final route PNG disimpan di: {os.path.abspath(final_png)}")

    print(f"Semua PNG langkah ekspansi disimpan di: {os.path.abspath(output_dir)}")


if __name__ == "__main__":
    main()
