graph = {
    'Oradea':          [('Zerind', 71), ('Sibiu', 151)],
    'Zerind':          [('Oradea', 71), ('Arad', 75)],
    'Arad':            [('Zerind', 75), ('Sibiu', 140), ('Timisoara', 118)],
    'Timisoara':       [('Arad', 118), ('Lugoj', 111)],
    'Lugoj':           [('Timisoara', 111), ('Mehadia', 70)],
    'Mehadia':         [('Lugoj', 70), ('Dobreta', 75)],
    'Dobreta':         [('Mehadia', 75), ('Craiova', 120)],
    'Craiova':         [('Dobreta', 120), ('Rimnicu Vilcea', 146), ('Pitesti', 138)],
    'Sibiu':           [('Oradea', 151), ('Arad', 140), ('Fagaras', 99), ('Rimnicu Vilcea', 80)],
    'Fagaras':         [('Sibiu', 99), ('Bucharest', 211)],
    'Rimnicu Vilcea':  [('Sibiu', 80), ('Craiova', 146), ('Pitesti', 97)],
    'Pitesti':         [('Rimnicu Vilcea', 97), ('Craiova', 138), ('Bucharest', 101)],
    'Bucharest':       [('Fagaras', 211), ('Pitesti', 101), ('Giurgiu', 90), ('Urziceni', 85)],
    'Giurgiu':         [('Bucharest', 90)],
    'Urziceni':        [('Bucharest', 85), ('Hirsova', 98), ('Vaslui', 142)],
    'Hirsova':         [('Urziceni', 98), ('Eforie', 86)],
    'Eforie':          [('Hirsova', 86)],
    'Vaslui':          [('Urziceni', 142), ('Iasi', 92)],
    'Iasi':            [('Vaslui', 92), ('Neamt', 87)],
    'Neamt':           [('Iasi', 87)],
}

h = {
    "Arad": 650, "Bucharest": 200, "Craiova": 380, "Dobreta": 480, "Eforie": 0,
    "Fagaras": 430, "Giurgiu": 250, "Hirsova": 86, "Iasi": 400, "Lugoj": 550,
    "Mehadia": 510, "Neamt": 440, "Oradea": 730, "Pitesti": 300, "Rimnicu Vilcea": 410,
    "Sibiu": 530, "Timisoara": 600, "Urziceni": 150, "Vaslui": 335, "Zerind": 690,
}

def hill_climbing(start, goal):
    current = start
    path = [current]
    total_distance = 0
    visited = {current}

    print(f"\n  dari : {start}")
    print(f"  ke  : {goal}")

    langkah = 0
    while current != goal:
        langkah += 1
        neighbors = graph.get(current, [])

        best_neighbor = None
        best_heuristic = h[current]
        best_distance = 0

        print(f"\n  Langkah ke {langkah}: posisi sekarang ada di {current} "
              f"(h = {h[current]})")
        print(f"    node tetangga yang ada")

        for neighbor, distance in neighbors:
            htetangga = h[neighbor]
            status = ""
            if neighbor in visited:
                status = " dah disini"
            print(f"    -{neighbor:20s}jarak={distance:3d} h={htetangga}{status}")

            if neighbor not in visited and htetangga < best_heuristic:
                best_neighbor = neighbor
                best_heuristic = htetangga
                best_distance = distance

        if best_neighbor is None:
            print(f"\n  Tidak ada node ttangga yang lebih baik")
            print(f"      hill clim stop : {current}")
            break

        visited.add(best_neighbor)
        total_distance += best_distance
        current = best_neighbor
        path.append(current)
        print(f"  belum ketemu, lanjut pindah ke: {best_neighbor} h = {best_heuristic}")

    if current == goal:
        print(f"  titing!!!, rute dari {start} ke {goal} ketemu YEY")
    else:
        print(f"  tetot, ga ada node tetangga yang lebih baik/optimum, jadi stop disnii")
    print(f"\n  rute:{'-'.join(path)}")
    print(f"  total jarak:{total_distance}")

    return path, total_distance

if __name__ == "__main__":
    START = "Oradea"
    GOAL = "Eforie"

    hc_path, hc_dist = hill_climbing(START, GOAL)
    print()

