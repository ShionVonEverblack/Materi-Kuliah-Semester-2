"""
Week 6 - Local Search pada peta Romania.

Acuan utama lokal:
1. Tugas/Wekk 3/Tugas KDKA Week 3 peta rumania.py
2. Materi/Pertemuan VI Local Search.pdf
3. Materi/AI_Russell_Norvig.pdf (Bab local search / hill-climbing)

Catatan:
- Algoritma yang dipakai adalah Hill-Climbing (minimum version).
- Karena folder materi tidak menyediakan heuristic ke Eforie secara langsung,
  nilai heuristic dihitung dari graph yang sama sebagai estimasi sisa jarak
  ke goal. Setelah itu hill-climbing selalu memilih tetangga dengan nilai h
  paling kecil.
"""

from __future__ import annotations

import heapq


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


def hitung_heuristic_ke_goal(graph, goal):
    """Menghitung estimasi sisa jarak ke goal dari setiap kota."""
    heuristic = {city: float("inf") for city in graph}
    heuristic[goal] = 0
    priority_queue = [(0, goal)]

    while priority_queue:
        current_cost, current_city = heapq.heappop(priority_queue)

        if current_cost > heuristic[current_city]:
            continue

        for neighbor, distance in graph[current_city].items():
            new_cost = current_cost + distance
            if new_cost < heuristic[neighbor]:
                heuristic[neighbor] = new_cost
                heapq.heappush(priority_queue, (new_cost, neighbor))

    return heuristic


def hitung_total_biaya(graph, path):
    total = 0
    for i in range(len(path) - 1):
        total += graph[path[i]][path[i + 1]]
    return total


def hill_climbing_local_search(graph, heuristic, start, goal):
    """
    Minimum-version hill climbing:
    selalu memilih tetangga dengan nilai heuristic paling kecil.
    """
    current = start
    path = [current]
    logs = []
    visited = {current}

    while current != goal:
        candidates = []
        for neighbor, distance in graph[current].items():
            if neighbor in visited:
                continue
            candidates.append(
                {
                    "city": neighbor,
                    "distance": distance,
                    "heuristic": heuristic[neighbor],
                }
            )

        candidates.sort(key=lambda item: (item["heuristic"], item["distance"], item["city"]))

        log_entry = {
            "current": current,
            "current_h": heuristic[current],
            "candidates": candidates,
        }

        if not candidates:
            log_entry["status"] = "Gagal: tidak ada tetangga baru yang bisa dievaluasi."
            logs.append(log_entry)
            return None, float("inf"), logs

        best_neighbor = candidates[0]
        log_entry["chosen"] = best_neighbor

        if best_neighbor["heuristic"] >= heuristic[current]:
            log_entry["status"] = "Gagal: terjebak di local minimum / plateau."
            logs.append(log_entry)
            return None, float("inf"), logs

        log_entry["status"] = "Berhasil pindah ke tetangga dengan h terkecil."
        logs.append(log_entry)

        current = best_neighbor["city"]
        path.append(current)
        visited.add(current)

    return path, hitung_total_biaya(graph, path), logs


def tampilkan_log(logs):
    for iteration, log in enumerate(logs, start=1):
        print(f"\nIterasi {iteration}")
        print(f"Kota sekarang : {log['current']}")
        print(f"Nilai h       : {log['current_h']} km")
        print("Tetangga yang dievaluasi:")

        for candidate in log["candidates"]:
            print(
                f"- {candidate['city']:<16} | jarak = {candidate['distance']:>3} km"
                f" | h = {candidate['heuristic']:>3} km"
            )

        chosen = log.get("chosen")
        if chosen is not None:
            print(
                f"Pilihan terbaik: {chosen['city']} "
                f"(jarak {chosen['distance']} km, h = {chosen['heuristic']} km)"
            )
        print(f"Status        : {log['status']}")


def tampilkan_heuristic_rute(path, heuristic):
    print("\nNilai heuristic pada rute yang dipilih:")
    for city in path:
        print(f"- {city:<16} -> h = {heuristic[city]} km")


def main():
    start = "Oradea"
    goal = "Eforie"

    if start not in graph or goal not in graph:
        raise ValueError("Kota awal atau kota tujuan tidak ada di dalam graph.")

    heuristic = hitung_heuristic_ke_goal(graph, goal)
    path, cost, logs = hill_climbing_local_search(graph, heuristic, start, goal)

    print("=== Local Search Romania: Hill-Climbing ===")
    print(f"Start : {start}")
    print(f"Goal  : {goal}")
    print("Evaluasi state: pilih tetangga dengan heuristic terkecil menuju goal.")

    tampilkan_log(logs)

    print("\n=== Hasil Akhir ===")
    if path is None:
        print("Rute tidak ditemukan karena hill-climbing terjebak di local minimum.")
        return

    print("Rute :", " -> ".join(path))
    print(f"Biaya total rute : {cost} km")
    tampilkan_heuristic_rute(path, heuristic)


if __name__ == "__main__":
    main()
