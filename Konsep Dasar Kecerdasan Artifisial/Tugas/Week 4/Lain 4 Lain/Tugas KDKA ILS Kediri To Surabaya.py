# pip install folium

import folium
import heapq

nodes = {
    'KEDIRI': (-7.7799760, 112.2265670),
    'MALANG': (-7.9657170, 112.6341819),
    'BLITAR': (-8.0956730, 112.1607916),
    'MOJOKERTO': (-7.4703822, 112.4400890),
    'SURABAYA': (-7.2579026, 112.7514749),
    'BATU': (-7.8829088, 112.5334618),
    'JOMBANG': (-7.5579527, 112.2330786),
    'KAMPUS': (-7.3152547, 112.7271127),
    'SIDOARJO': (-7.4478, 112.7183),
}

edges = [
    ('KEDIRI', 'BLITAR', 48),
    ('KEDIRI', 'BATU', 50),
    ('KEDIRI', 'JOMBANG', 31),
    ('BATU', 'MALANG', 17),
    ('BLITAR', 'MALANG', 79),
    ('JOMBANG', 'MOJOKERTO', 29),
    ('MOJOKERTO', 'SURABAYA', 53),
    ('MOJOKERTO', 'SIDOARJO', 38),
    ('SIDOARJO', 'SURABAYA', 25),
    ('MALANG', 'SIDOARJO', 66),
    ('SURABAYA', 'KAMPUS', 5),
]

graph = {}
for n in nodes:
    graph[n] = []
for a, b, dist in edges:
    graph[a].append((b, dist))
    graph[b].append((a, dist))

def best_first_limited_cost_search(graph, start, goal, cost_limit):

    frontier = [(0, start, [start])]
    reached = {start: 0}
    next_cost_limit = float('inf')
    found_over_limit = False

    while frontier:
        cost, current, path = heapq.heappop(frontier)

        if current == goal:
            return path, cost

        for neighbor, edge_cost in graph[current]:
            new_cost = cost + edge_cost

            if new_cost > cost_limit:
                if new_cost < next_cost_limit:
                    next_cost_limit = new_cost
                found_over_limit = True
            elif neighbor not in reached or new_cost < reached[neighbor]:
                reached[neighbor] = new_cost
                heapq.heappush(frontier, (new_cost, neighbor, path + [neighbor]))

    if found_over_limit:
        return 'cost_limit_reached', next_cost_limit
    return None, None


def iterative_lengthening_search(graph, start, goal):
    cost_limit = 0
    iteration = 0

    print(f"=== Iterative Lengthening Search: {start} -> {goal} ===")
    print()

    while True:
        result, cost_or_limit = best_first_limited_cost_search(graph, start, goal, cost_limit)

        if result is None:
            print(f"No path exists from {start} to {goal}")
            return None, None

        if result == 'cost_limit_reached':
            iteration += 1
            print(f"Iterasi {iteration}: Biaya Limit = {cost_limit} -> Terpenuhi, Limit Selanjutnya = {cost_or_limit}")
            cost_limit = cost_or_limit
        else:
            iteration += 1
            print(f"Iterassi {iteration}: Biaya Limit = {cost_limit} -> GOAL TERCAPAI (horee!)")
            print(f"\nPath : {' - '.join(result)}")
            print(f"Biaya : {cost_or_limit} km")
            print(f"Total Iterasi: {iteration}")
            return result, cost_or_limit

ils_path, ils_cost = iterative_lengthening_search(graph, 'KEDIRI', 'KAMPUS')

path_edges = set()
if ils_path:
    for i in range(len(ils_path) - 1):
        a, b = ils_path[i], ils_path[i + 1]
        path_edges.add((a, b))
        path_edges.add((b, a))

center_lat = sum(c[0] for c in nodes.values()) / len(nodes)
center_lon = sum(c[1] for c in nodes.values()) / len(nodes)
m = folium.Map(location=[center_lat, center_lon], zoom_start=9)

for a, b, dist in edges:
    coords = [nodes[a], nodes[b]]
    is_path = (a, b) in path_edges
    folium.PolyLine(
        coords,
        color='red' if is_path else 'gray',
        weight=5 if is_path else 2,
        opacity=0.9 if is_path else 0.5,
        tooltip=f"{a} \u2194 {b} ({dist} km)",
    ).add_to(m)

for name, (lat, lon) in nodes.items():
    is_start = (name == 'KEDIRI')
    is_goal = (name == 'KAMPUS')
    is_on_path = ils_path and name in ils_path

    if is_start:
        color = 'green'
        icon = 'play'
    elif is_goal:
        color = 'red'
        icon = 'flag'
    elif is_on_path:
        color = 'orange'
        icon = 'info-sign'
    else:
        color = 'blue'
        icon = 'info-sign'

    folium.Marker(
        location=[lat, lon],
        tooltip=name,
        popup=f"<b>{name}</b><br>Lat: {lat}<br>Lon: {lon}",
        icon=folium.Icon(color=color, icon=icon),
    ).add_to(m)

m
