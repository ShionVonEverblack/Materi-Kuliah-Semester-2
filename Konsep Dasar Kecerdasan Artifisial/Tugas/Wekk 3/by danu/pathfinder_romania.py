import heapq
from math import inf


def build_graph() -> dict[str, dict[str, int]]:
    edges = [
        ("Arad", "Zerind", 75),
        ("Arad", "Sibiu", 140),
        ("Arad", "Timisoara", 118),
        ("Zerind", "Oradea", 71),
        ("Oradea", "Sibiu", 151),
        ("Timisoara", "Lugoj", 111),
        ("Lugoj", "Mehadia", 70),
        ("Mehadia", "Dobreta", 75),
        ("Dobreta", "Craiova", 120),
        ("Craiova", "Rimnicu Vilcea", 146),
        ("Craiova", "Pitesti", 138),
        ("Rimnicu Vilcea", "Sibiu", 80),
        ("Rimnicu Vilcea", "Pitesti", 97),
        ("Sibiu", "Fagaras", 99),
        ("Fagaras", "Bucharest", 211),
        ("Pitesti", "Bucharest", 101),
        ("Bucharest", "Giurgiu", 90),
        ("Bucharest", "Urziceni", 85),
        ("Urziceni", "Hirsova", 98),
        ("Hirsova", "Eforie", 86),
        ("Urziceni", "Vaslui", 142),
        ("Vaslui", "Iasi", 92),
        ("Iasi", "Neamt", 87),
    ]

    graph: dict[str, dict[str, int]] = {}
    for city_a, city_b, distance in edges:
        graph.setdefault(city_a, {})[city_b] = distance
        graph.setdefault(city_b, {})[city_a] = distance
    return graph


def dijkstra_path(
    graph: dict[str, dict[str, int]], start: str, goal: str
) -> tuple[list[str] | None, int | None]:
    if start not in graph or goal not in graph:
        return None, None

    pq: list[tuple[int, str, list[str]]] = [(0, start, [start])]
    best_distance: dict[str, int] = {start: 0}

    while pq:
        total_distance, city, path = heapq.heappop(pq)

        if total_distance > best_distance.get(city, inf):
            continue

        if city == goal:
            return path, total_distance

        for neighbor, distance in graph[city].items():
            new_distance = total_distance + distance
            if new_distance < best_distance.get(neighbor, inf):
                best_distance[neighbor] = new_distance
                heapq.heappush(pq, (new_distance, neighbor, path + [neighbor]))

    return None, None


if __name__ == "__main__":
    graph = build_graph()
    start = "Arad"
    goal = "Bucharest"

    if start not in graph or goal not in graph:
        print(f"Invalid city name: start='{start}', goal='{goal}'")
    else:
        path, total_distance = dijkstra_path(graph, start, goal)
        if path is None or total_distance is None:
            print(f"No path found from {start} to {goal}.")
        else:
            print(f"Path: {' -> '.join(path)}")
            print(f"Total distance: {total_distance} km")
