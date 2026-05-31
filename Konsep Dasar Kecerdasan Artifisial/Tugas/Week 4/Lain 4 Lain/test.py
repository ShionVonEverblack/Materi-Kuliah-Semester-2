from collections import deque
from typing import Deque, Dict, List, Optional, Set, Tuple


Graph = Dict[str, List[str]]


def bfs_route(graph: Graph, start: str, goal: str) -> Tuple[Optional[List[str]], List[str]]:
    if start not in graph or goal not in graph:
        return None, []

    queue: Deque[List[str]] = deque([[start]])
    visited: Set[str] = {start}
    explored_order: List[str] = []

    while queue:
        path = queue.popleft()
        node = path[-1]
        explored_order.append(node)

        if node == goal:
            return path, explored_order

        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(path + [neighbor])

    return None, explored_order


class RationalRouteAgent:
    def __init__(self, graph: Graph, goal: str):
        self.graph = graph
        self.goal = goal
        self.current_location: Optional[str] = None

    def perceive(self, location: str) -> None:
        self.current_location = location

    def choose_action(self) -> Tuple[str, Optional[List[str]], List[str]]:
        if self.current_location is None:
            return "Agen belum menerima lokasi awal.", None, []

        route, explored_order = bfs_route(
            graph=self.graph,
            start=self.current_location,
            goal=self.goal,
        )

        if route is None:
            return "Rute tidak ditemukan.", None, explored_order

        if len(route) == 1:
            return "Agen sudah berada di tujuan.", route, explored_order

        next_action = f"Pergi ke {route[1]}"
        return next_action, route, explored_order


def main() -> None:
    graph: Graph = {
        "UNESA Ketintang": ["Ketintang Exit"],
        "Ketintang Exit": ["UNESA Ketintang", "Ahmad Yani"],
        "Ahmad Yani": ["Ketintang Exit", "Wonokromo", "Mayjen Sungkono"],
        "Wonokromo": ["Ahmad Yani", "Diponegoro"],
        "Diponegoro": ["Wonokromo", "Mayjen Sungkono"],
        "Mayjen Sungkono": ["Diponegoro", "Ahmad Yani", "Satelit"],
        "Satelit": ["Mayjen Sungkono", "Wiyung", "Babatan"],
        "Wiyung": ["Satelit", "Babatan", "Lakarsantri"],
        "Babatan": ["Satelit", "Wiyung", "Lidah Kulon"],
        "Lakarsantri": ["Wiyung", "Lidah Kulon"],
        "Lidah Kulon": ["Lakarsantri", "Babatan", "UNESA Lidah Wetan"],
        "UNESA Lidah Wetan": ["Lidah Kulon"],
    }

    start = "UNESA Ketintang"
    goal = "UNESA Lidah Wetan"

    agent = RationalRouteAgent(graph=graph, goal=goal)
    agent.perceive(start)

    action, route, explored_order = agent.choose_action()

    print("=== HASIL RATIONAL AGENT (BFS) ===")
    print("Lokasi awal:", start)
    print("Tujuan:", goal)
    print("Aksi pertama agen:", action)

    if route:
        print("Rute terpendek:", " -> ".join(route))
        print("Jumlah langkah:", len(route) - 1)
        print("Urutan node dieksplor:", " -> ".join(explored_order))


if __name__ == "__main__":
    main()
