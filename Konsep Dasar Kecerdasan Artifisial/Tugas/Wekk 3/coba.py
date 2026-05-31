from __future__ import annotations
import heapq
from dataclasses import dataclass
from typing import Dict, List, Tuple, Optional

# =========================
# 1) Environment: Peta Rumania (Graph berbobot)
# =========================

def build_romania_graph() -> Dict[str, Dict[str, int]]:
    """
    Representasi peta sebagai adjacency dict:
    graph[A][B] = jarak A->B (km)
    """
    edges = [
        ("Arad", "Zerind", 75),
        ("Arad", "Timisoara", 118),
        ("Arad", "Sibiu", 140),
        ("Zerind", "Oradea", 71),
        ("Oradea", "Sibiu", 151),
        ("Sibiu", "Fagaras", 99),
        ("Sibiu", "Rimnicu Vilcea", 80),
        ("Rimnicu Vilcea", "Pitesti", 97),
        ("Rimnicu Vilcea", "Craiova", 146),
        ("Pitesti", "Bucharest", 101),
        ("Fagaras", "Bucharest", 211),
        ("Timisoara", "Lugoj", 111),
        ("Lugoj", "Mehadia", 70),
        ("Mehadia", "Drobeta", 75),
        ("Drobeta", "Craiova", 120),
        ("Craiova", "Pitesti", 138),
        ("Bucharest", "Giurgiu", 90),
        ("Bucharest", "Urziceni", 85),
        ("Urziceni", "Hirsova", 98),
        ("Hirsova", "Eforie", 86),
        ("Urziceni", "Vaslui", 142),
        ("Vaslui", "Iasi", 92),
        ("Iasi", "Neamt", 87),
    ]

    graph: Dict[str, Dict[str, int]] = {}
    for a, b, d in edges:
        graph.setdefault(a, {})[b] = d
        graph.setdefault(b, {})[a] = d
    return graph


# =========================
# 2) Heuristic: Straight-Line Distance (SLD) ke Bucharest
#    (dipakai A* agar lebih efisien)
# =========================

SLD_TO_BUCHAREST: Dict[str, int] = {
    "Arad": 366,
    "Bucharest": 0,
    "Craiova": 160,
    "Drobeta": 242,
    "Eforie": 161,
    "Fagaras": 176,
    "Giurgiu": 77,
    "Hirsova": 151,
    "Iasi": 226,
    "Lugoj": 244,
    "Mehadia": 241,
    "Neamt": 234,
    "Oradea": 380,
    "Pitesti": 100,
    "Rimnicu Vilcea": 193,
    "Sibiu": 253,
    "Timisoara": 329,
    "Urziceni": 80,
    "Vaslui": 199,
    "Zerind": 374,
}

# Kalau penulisan kota di tugas berbeda (mis: "Dobreta"), bisa ditambah alias:
ALIASES = {
    "Dobreta": "Drobeta",
    "Rimnicu Vilcea": "Rimnicu Vilcea",  # biar konsisten
}

def normalize_city(name: str) -> str:
    name = name.strip()
    return ALIASES.get(name, name)


# =========================
# 3) A* Search (Planner)
# =========================

@dataclass(frozen=True)
class PlanResult:
    path: List[str]
    total_cost: int
    expanded_nodes: int

def astar_search(
    graph: Dict[str, Dict[str, int]],
    start: str,
    goal: str,
    heuristic: Dict[str, int],
) -> PlanResult:
    start = normalize_city(start)
    goal = normalize_city(goal)

    if start not in graph:
        raise ValueError(f"Kota start '{start}' tidak ada di graph.")
    if goal not in graph:
        raise ValueError(f"Kota goal '{goal}' tidak ada di graph.")

    # Priority queue item: (f, tie, current)
    pq: List[Tuple[int, int, str]] = []
    tie = 0

    g_cost: Dict[str, int] = {start: 0}
    parent: Dict[str, Optional[str]] = {start: None}

    h0 = heuristic.get(start, 0)
    heapq.heappush(pq, (h0, tie, start))

    expanded = 0

    while pq:
        f, _, current = heapq.heappop(pq)
        expanded += 1

        if current == goal:
            # Reconstruct path
            path: List[str] = []
            node = goal
            while node is not None:
                path.append(node)
                node = parent[node]
            path.reverse()
            return PlanResult(path=path, total_cost=g_cost[goal], expanded_nodes=expanded)

        for nxt, dist in graph[current].items():
            tentative_g = g_cost[current] + dist
            if nxt not in g_cost or tentative_g < g_cost[nxt]:
                g_cost[nxt] = tentative_g
                parent[nxt] = current
                h = heuristic.get(nxt, 0)
                tie += 1
                heapq.heappush(pq, (tentative_g + h, tie, nxt))

    raise RuntimeError("Tidak ditemukan rute dari start ke goal.")


# =========================
# 4) Rational Agent (Goal-Based + Utility)
#    - Utility/performance: minimalkan total jarak
#    - Rasional: pilih aksi sesuai rencana optimal (A*)
# =========================

class RationalRouteAgent:
    def __init__(self, graph: Dict[str, Dict[str, int]], heuristic: Dict[str, int]):
        self.graph = graph
        self.heuristic = heuristic
        self.plan: List[str] = []
        self.plan_cost: int = 0
        self.expanded_nodes: int = 0

    def formulate_goal(self, goal: str) -> str:
        return normalize_city(goal)

    def formulate_problem(self, start: str, goal: str) -> Tuple[str, str]:
        return normalize_city(start), self.formulate_goal(goal)

    def search(self, start: str, goal: str) -> None:
        # Planning dengan A* (rasional untuk jarak minimum + heuristik admissible)
        result = astar_search(self.graph, start, goal, self.heuristic)
        self.plan = result.path
        self.plan_cost = result.total_cost
        self.expanded_nodes = result.expanded_nodes

    def act(self) -> List[str]:
        # Mengembalikan urutan kota yang akan dilalui
        return self.plan[:]


# =========================
# 5) Demo eksekusi
# =========================

def main():
    graph = build_romania_graph()
    agent = RationalRouteAgent(graph, SLD_TO_BUCHAREST)

    start, goal = "Arad", "Bucharest"
    agent.search(start, goal)

    route = agent.act()

    print("=== Rational Agent: Rute Mobil Arad -> Bucharest (A*) ===")
    print("Rute:", " -> ".join(route))
    print("Total jarak:", agent.plan_cost, "km")
    print("Node diekspansi (indikator usaha pencarian):", agent.expanded_nodes)

    # Simulasi 'mengemudi' langkah demi langkah
    print("\nSimulasi perjalanan:")
    total = 0
    for i in range(len(route) - 1):
        a, b = route[i], route[i + 1]
        d = graph[a][b]
        total += d
        print(f"- Dari {a} ke {b}: {d} km (total sementara: {total} km)")

if __name__ == "__main__":
    main()