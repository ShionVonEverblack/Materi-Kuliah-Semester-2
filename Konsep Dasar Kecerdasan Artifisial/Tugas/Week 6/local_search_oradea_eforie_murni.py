import math  # Dipakai untuk menghitung jarak garis lurus (heuristic) dari posisi kota pada peta.

# Graph peta Romania: tiap kota menyimpan tetangga dan jarak langsungnya.
graph = {
    "Arad": {"Zerind": 75, "Sibiu": 140, "Timisoara": 118},
    "Zerind": {"Arad": 75, "Oradea": 71},
    "Oradea": {"Zerind": 71, "Sibiu": 151},
    "Sibiu": {"Arad": 140, "Oradea": 151, "Fagaras": 99, "Rimnicu Vilcea": 80},
    "Timisoara": {"Arad": 118, "Lugoj": 111},
    "Lugoj": {"Timisoara": 111, "Mehadia": 70},
    "Mehadia": {"Lugoj": 70, "Dobreta": 75},
    "Dobreta": {"Mehadia": 75, "Craiova": 120},
    "Craiova": {"Dobreta": 120, "Rimnicu Vilcea": 146, "Pitesti": 138},
    "Rimnicu Vilcea": {"Sibiu": 80, "Craiova": 146, "Pitesti": 97},
    "Fagaras": {"Sibiu": 99, "Bucharest": 211},
    "Pitesti": {"Rimnicu Vilcea": 97, "Craiova": 138, "Bucharest": 101},
    "Bucharest": {"Fagaras": 211, "Pitesti": 101, "Giurgiu": 90, "Urziceni": 85},
    "Giurgiu": {"Bucharest": 90},
    "Urziceni": {"Bucharest": 85, "Hirsova": 98, "Vaslui": 142},
    "Hirsova": {"Urziceni": 98, "Eforie": 86},
    "Eforie": {"Hirsova": 86},
    "Vaslui": {"Urziceni": 142, "Iasi": 92},
    "Iasi": {"Vaslui": 92, "Neamt": 87},
    "Neamt": {"Iasi": 87},
}

# Koordinat perkiraan posisi kota pada peta Romania yang dilampirkan.
# Koordinat ini dipakai hanya untuk membentuk heuristic garis lurus ke goal.
coordinates = {
    "Arad": (267, 337),
    "Zerind": (302, 262),
    "Oradea": (344, 187),
    "Sibiu": (491, 402),
    "Timisoara": (273, 491),
    "Lugoj": (407, 553),
    "Mehadia": (406, 629),
    "Dobreta": (408, 706),
    "Craiova": (575, 730),
    "Rimnicu Vilcea": (539, 492),
    "Fagaras": (678, 419),
    "Pitesti": (706, 575),
    "Bucharest": (857, 648),
    "Giurgiu": (810, 754),
    "Urziceni": (968, 609),
    "Hirsova": (1118, 609),
    "Eforie": (1169, 716),
    "Vaslui": (1067, 427),
    "Iasi": (999, 311),
    "Neamt": (868, 252),
}


def build_heuristic_to_goal(coords, goal):
    """
    Menghitung heuristic h(n) = estimasi jarak garis lurus dari setiap kota ke goal.
    Ini murni perhitungan geometri sederhana dari posisi pada peta,
    bukan hasil algoritma pencarian lain seperti A* atau Dijkstra.
    """
    gx, gy = coords[goal]
    h = {}
    for city, (x, y) in coords.items():
        h[city] = int(round(math.sqrt((x - gx) ** 2 + (y - gy) ** 2)))
    return h


def hill_climbing_min(graph, h, start, goal):
    """
    Local Search (Hill Climbing versi minimum).

    Prinsip:
    - Hanya menyimpan current state.
    - Dari current state, cek semua tetangga.
    - Pilih tetangga dengan nilai heuristic paling kecil.
    - Berhenti jika goal tercapai atau jika tidak ada tetangga yang lebih baik.

    Catatan:
    Path tetap disimpan hanya untuk keperluan output agar hasil mudah dibaca.
    """
    current = start
    path = [current]
    total_cost = 0

    print(f"Mulai dari: {current} | h({current}) = {h[current]}")

    while current != goal:
        neighbors = graph[current]

        print(f"\nTetangga dari {current}:")
        for city, cost in neighbors.items():
            print(f"- {city:15} | biaya = {cost:3} | h({city}) = {h[city]}")

        # Cari successor dengan heuristic minimum.
        best_neighbor = min(neighbors, key=lambda city: h[city])
        best_value = h[best_neighbor]
        current_value = h[current]

        # Versi minimum: harus pindah ke state yang nilainya lebih kecil.
        if best_value >= current_value:
            print("\nBerhenti: terjebak pada local minimum / plateau.")
            return path, total_cost, False

        move_cost = neighbors[best_neighbor]
        total_cost += move_cost
        current = best_neighbor
        path.append(current)

        print(
            f"Pilih -> {best_neighbor} "
            f"(karena h paling kecil = {best_value}, biaya langkah = {move_cost})"
        )

    return path, total_cost, True


start = "Oradea"
goal = "Eforie"

# Heuristic dibentuk langsung dari posisi kota pada peta.
h = build_heuristic_to_goal(coordinates, goal)

print("Heuristic ke Eforie (estimasi garis lurus dari peta):")
for city in sorted(h):
    print(f"{city:15} : {h[city]}")

print("\n" + "=" * 60)
print(f"Local Search Hill Climbing dari {start} ke {goal}")
print("=" * 60)

path, cost, found = hill_climbing_min(graph, h, start, goal)

print("\n" + "=" * 60)
if found:
    print("Status : Goal tercapai")
else:
    print("Status : Goal tidak tercapai")
print("Path   :", " -> ".join(path))
print("Cost   :", cost)
