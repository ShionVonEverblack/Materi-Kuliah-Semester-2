from __future__ import annotations

import argparse
import heapq
import itertools
from dataclasses import dataclass
from typing import Callable, Dict, List, Tuple

Graph = Dict[str, Dict[str, int]]


ROAD_SEGMENTS: List[Tuple[str, str, int]] = [
    ("Arad", "Zerind", 75),
    ("Arad", "Timisoara", 118),
    ("Arad", "Sibiu", 140),
    ("Zerind", "Oradea", 71),
    ("Oradea", "Sibiu", 151),
    ("Timisoara", "Lugoj", 111),
    ("Lugoj", "Mehadia", 70),
    ("Mehadia", "Dobreta", 75),
    ("Dobreta", "Craiova", 120),
    ("Craiova", "Pitesti", 138),
    ("Craiova", "Rimnicu Vilcea", 146),
    ("Rimnicu Vilcea", "Sibiu", 80),
    ("Rimnicu Vilcea", "Pitesti", 97),
    ("Sibiu", "Fagaras", 99),
    ("Fagaras", "Bucharest", 211),
    ("Pitesti", "Bucharest", 101),
    ("Bucharest", "Giurgiu", 90),
    ("Bucharest", "Urziceni", 85),
    ("Urziceni", "Vaslui", 142),
    ("Vaslui", "Iasi", 92),
    ("Iasi", "Neamt", 87),
    ("Urziceni", "Hirsova", 98),
    ("Hirsova", "Eforie", 86),
]


SLD_TO_BUCHAREST: Dict[str, int] = {
    "Arad": 366,
    "Bucharest": 0,
    "Craiova": 160,
    "Dobreta": 242,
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


def build_graph(segments: List[Tuple[str, str, int]]) -> Graph:
    graph: Graph = {}
    for city_a, city_b, distance in segments:
        graph.setdefault(city_a, {})[city_b] = distance
        graph.setdefault(city_b, {})[city_a] = distance
    return graph


ROMANIA_ROAD_MAP = build_graph(ROAD_SEGMENTS)


@dataclass
class RouteProblem:
    initial_state: str
    goal_state: str
    road_map: Graph

    def actions(self, state: str) -> List[Tuple[str, int]]:
        neighbors = self.road_map.get(state, {})
        return sorted(neighbors.items(), key=lambda item: item[0])

    @staticmethod
    def result(action: Tuple[str, int]) -> str:
        return action[0]

    @staticmethod
    def step_cost(action: Tuple[str, int]) -> int:
        return action[1]

    def goal_test(self, state: str) -> bool:
        return state == self.goal_state


@dataclass
class SearchResult:
    path: List[str]
    total_cost: int
    expanded_order: List[str]


def best_first_search(
    problem: RouteProblem,
    heuristic: Callable[[str], int],
) -> SearchResult:
    frontier: List[Tuple[int, int, int, str, List[str]]] = []
    tie = itertools.count()
    start = problem.initial_state
    start_h = heuristic(start)
    heapq.heappush(frontier, (start_h, 0, next(tie), start, [start]))

    best_cost: Dict[str, int] = {start: 0}
    expanded_order: List[str] = []

    while frontier:
        f_score, g_score, _, state, path = heapq.heappop(frontier)
        del f_score  # f_score is not needed after popping from the queue.

        if g_score > best_cost.get(state, float("inf")):
            continue

        expanded_order.append(state)
        if problem.goal_test(state):
            return SearchResult(path=path, total_cost=g_score, expanded_order=expanded_order)

        for action in problem.actions(state):
            next_state = problem.result(action)
            candidate_cost = g_score + problem.step_cost(action)
            if candidate_cost < best_cost.get(next_state, float("inf")):
                best_cost[next_state] = candidate_cost
                h_score = heuristic(next_state)
                heapq.heappush(
                    frontier,
                    (candidate_cost + h_score, candidate_cost, next(tie), next_state, path + [next_state]),
                )

    raise ValueError(f"Tidak ada rute dari {problem.initial_state} ke {problem.goal_state}.")


def uniform_cost_search(problem: RouteProblem) -> SearchResult:
    return best_first_search(problem=problem, heuristic=lambda _: 0)


def a_star_search(problem: RouteProblem, heuristic_table: Dict[str, int]) -> SearchResult:
    return best_first_search(problem=problem, heuristic=lambda city: heuristic_table.get(city, 0))


class RationalRouteAgent:
    def __init__(self, road_map: Graph, heuristic_table: Dict[str, int], strategy: str = "astar") -> None:
        if strategy not in {"astar", "ucs"}:
            raise ValueError("Strategi tidak valid. Gunakan 'astar' atau 'ucs'.")
        self.road_map = road_map
        self.heuristic_table = heuristic_table
        self.strategy = strategy

    @staticmethod
    def formulate_goal(destination_city: str) -> str:
        return destination_city

    def formulate_problem(self, current_city: str, goal_city: str) -> RouteProblem:
        return RouteProblem(initial_state=current_city, goal_state=goal_city, road_map=self.road_map)

    def search(self, problem: RouteProblem) -> SearchResult:
        if self.strategy == "ucs":
            return uniform_cost_search(problem)
        return a_star_search(problem, heuristic_table=self.heuristic_table)

    def act(self, current_city: str, destination_city: str) -> SearchResult:
        goal = self.formulate_goal(destination_city)
        problem = self.formulate_problem(current_city, goal)
        return self.search(problem)


def city_name_lookup(road_map: Graph) -> Dict[str, str]:
    lookup: Dict[str, str] = {}
    for city in road_map:
        key = city.lower().replace("-", " ").strip()
        lookup[key] = city
    return lookup


def normalize_city(user_value: str, lookup: Dict[str, str]) -> str:
    normalized = user_value.lower().replace("-", " ").strip()
    if normalized not in lookup:
        valid = ", ".join(sorted(lookup.values()))
        raise ValueError(f"Kota '{user_value}' tidak ditemukan. Pilihan kota: {valid}")
    return lookup[normalized]


def to_actions(path: List[str], road_map: Graph) -> List[str]:
    actions: List[str] = []
    for idx in range(len(path) - 1):
        source = path[idx]
        target = path[idx + 1]
        distance = road_map[source][target]
        actions.append(f"{idx + 1}. Drive {source} -> {target} ({distance} km)")
    return actions


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Rational Agent untuk problem solving rute Arad ke Bucharest pada peta Romania."
    )
    parser.add_argument("--start", default="Arad", help="Kota awal")
    parser.add_argument("--goal", default="Bucharest", help="Kota tujuan")
    parser.add_argument(
        "--strategy",
        choices=["astar", "ucs"],
        default="astar",
        help="Strategi pencarian: astar (A*) atau ucs (Uniform Cost Search)",
    )
    args = parser.parse_args()

    lookup = city_name_lookup(ROMANIA_ROAD_MAP)
    start_city = normalize_city(args.start, lookup)
    goal_city = normalize_city(args.goal, lookup)

    agent = RationalRouteAgent(
        road_map=ROMANIA_ROAD_MAP,
        heuristic_table=SLD_TO_BUCHAREST,
        strategy=args.strategy,
    )

    result = agent.act(current_city=start_city, destination_city=goal_city)
    action_plan = to_actions(result.path, ROMANIA_ROAD_MAP)

    strategy_name = "A* Search" if args.strategy == "astar" else "Uniform Cost Search"
    print("=== Rational Agent: Romania Route Problem ===")
    print(f"Strategi         : {strategy_name}")
    print(f"Kota awal        : {start_city}")
    print(f"Kota tujuan      : {goal_city}")
    print(f"Rute terbaik     : {' -> '.join(result.path)}")
    print(f"Total jarak      : {result.total_cost} km")
    print(f"Node diekspansi  : {len(result.expanded_order)}")
    print(f"Urutan ekspansi  : {' -> '.join(result.expanded_order)}")
    print("\nRencana aksi:")
    for action in action_plan:
        print(action)


if __name__ == "__main__":
    main()

