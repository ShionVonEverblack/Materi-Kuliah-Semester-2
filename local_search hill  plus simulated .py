"""
Program Local Search: Mencari Rute dari Oradea ke Eforie
=========================================================
Mata Kuliah : Konsep Dasar Kecerdasan Artifisial
Materi      : Pertemuan VI - Local Search

Algoritma yang diimplementasikan:
1. Hill Climbing (Steepest-Ascent / Greedy Local Search)
2. Simulated Annealing

Referensi: Peta Rumania (AIMA Textbook)
"""

import random
import math

# ============================================================
# 1. GRAPH PETA RUMANIA (Adjacency List + Jarak)
# ============================================================
# Setiap kota memiliki daftar tetangga beserta jarak (km)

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

# ============================================================
# 2. HEURISTIC: Straight-Line Distance (SLD) ke EFORIE
# ============================================================
# Estimasi jarak garis lurus dari setiap kota ke Eforie
# Digunakan sebagai fungsi evaluasi untuk local search
# (Semakin kecil = semakin dekat ke goal = semakin baik)

heuristic_to_eforie = {
    'Oradea':          730,
    'Zerind':          690,
    'Arad':            650,
    'Timisoara':       600,
    'Lugoj':           550,
    'Mehadia':         510,
    'Dobreta':         480,
    'Craiova':         380,
    'Sibiu':           530,
    'Fagaras':         430,
    'Rimnicu Vilcea':  410,
    'Pitesti':         300,
    'Bucharest':       200,
    'Giurgiu':         250,
    'Urziceni':        150,
    'Hirsova':         86,
    'Eforie':          0,
    'Vaslui':          335,
    'Iasi':            400,
    'Neamt':           440,
}


# ============================================================
# 3. HILL CLIMBING (Steepest-Ascent / Greedy Local Search)
# ============================================================
# Pseudocode (sesuai slide Pertemuan VI):
#
#   function HILL-CLIMBING(problem) returns a state (local maximum)
#       current ← MAKE-NODE(INITIAL-STATE[problem])
#       loop do
#           neighbor ← successor of current dengan nilai terbaik
#           if neighbor tidak lebih baik dari current then
#               return STATE[current]
#           current ← neighbor
#
# Untuk masalah rute, kita meminimasi heuristic (SLD ke Eforie)
# → pilih tetangga dengan heuristic terkecil

def hill_climbing(start, goal):
    """
    Hill Climbing: Greedy Local Search
    - Selalu pilih tetangga dengan heuristic terkecil (terdekat ke goal)
    - Berhenti jika sudah sampai goal atau stuck (tidak ada tetangga lebih baik)
    """
    current = start
    path = [current]
    total_distance = 0
    visited = {current}

    print("=" * 60)
    print("  HILL CLIMBING (Steepest-Ascent)")
    print("=" * 60)
    print(f"\n  Start : {start}")
    print(f"  Goal  : {goal}")
    print(f"\n  Proses pencarian:")
    print("-" * 60)

    step = 0
    while current != goal:
        step += 1
        neighbors = graph.get(current, [])

        # Cari tetangga terbaik (heuristic terkecil) yang belum dikunjungi
        best_neighbor = None
        best_heuristic = heuristic_to_eforie[current]
        best_distance = 0

        print(f"\n  Step {step}: Posisi saat ini = {current} "
              f"(h = {heuristic_to_eforie[current]})")
        print(f"  Tetangga yang tersedia:")

        for neighbor, distance in neighbors:
            h = heuristic_to_eforie[neighbor]
            status = ""
            if neighbor in visited:
                status = " [sudah dikunjungi]"
            print(f"    -> {neighbor:20s} | jarak = {distance:3d} km | h = {h}{status}")

            if neighbor not in visited and h < best_heuristic:
                best_neighbor = neighbor
                best_heuristic = h
                best_distance = distance

        if best_neighbor is None:
            print(f"\n  [!] STUCK! Tidak ada tetangga yang lebih baik.")
            print(f"      Hill Climbing berhenti di: {current}")
            break

        # Pindah ke tetangga terbaik
        visited.add(best_neighbor)
        total_distance += best_distance
        current = best_neighbor
        path.append(current)
        print(f"  >> Pilih: {best_neighbor} (h = {best_heuristic})")

    # Tampilkan hasil
    print("\n" + "=" * 60)
    if current == goal:
        print(f"  [V] BERHASIL! Rute ditemukan.")
    else:
        print(f"  [X] GAGAL! Terjebak di local minimum.")
    print(f"\n  Rute  : {' -> '.join(path)}")
    print(f"  Total jarak: {total_distance} km")
    print("=" * 60)

    return path, total_distance


# ============================================================
# 4. SIMULATED ANNEALING
# ============================================================
# Pseudocode (sesuai slide Pertemuan VI):
#
#   function SIMULATED-ANNEALING(problem, schedule) returns a solution state
#       current ← MAKE-NODE(INITIAL-STATE[problem])
#       for t = 1 to ∞ do
#           T ← schedule(t)
#           if T = 0 then return current
#           next ← randomly selected successor of current
#           ΔE ← VALUE[next] - VALUE[current]
#           if ΔE > 0 then current ← next            (perbaikan → langsung terima)
#           else current ← next with probability e^(ΔE/T)  (memburuk → terima dgn prob)
#
# Untuk masalah minimasi heuristic:
#   ΔE = h(current) - h(next)
#   Jika ΔE > 0 → next lebih baik → langsung pindah
#   Jika ΔE ≤ 0 → next lebih buruk → pindah dengan probabilitas e^(ΔE/T)

def simulated_annealing(start, goal, T_init=1000, cooling_rate=0.995, max_iter=10000):
    """
    Simulated Annealing:
    - Memungkinkan menerima langkah "buruk" dengan probabilitas tertentu
    - Suhu (T) berkurang seiring waktu → semakin lama semakin greedy
    - Lebih mampu keluar dari local minimum dibanding Hill Climbing
    """
    current = start
    path = [current]
    total_distance = 0
    T = T_init

    print("\n\n" + "=" * 60)
    print("  SIMULATED ANNEALING")
    print("=" * 60)
    print(f"\n  Start         : {start}")
    print(f"  Goal          : {goal}")
    print(f"  Suhu awal (T) : {T_init}")
    print(f"  Cooling rate  : {cooling_rate}")
    print(f"\n  Proses pencarian:")
    print("-" * 60)

    step = 0
    while current != goal and step < max_iter and T > 0.01:
        step += 1
        neighbors = graph.get(current, [])

        if not neighbors:
            break

        # Pilih tetangga secara ACAK
        next_city, distance = random.choice(neighbors)

        # Hitung ΔE = h(current) - h(next)
        # Positif berarti next lebih baik (heuristic lebih kecil)
        delta_e = heuristic_to_eforie[current] - heuristic_to_eforie[next_city]

        accepted = False
        if delta_e > 0:
            # Next lebih baik → langsung terima
            accepted = True
            reason = "lebih baik"
        else:
            # Next lebih buruk → terima dengan probabilitas e^(ΔE/T)
            probability = math.exp(delta_e / T)
            if random.random() < probability:
                accepted = True
                reason = f"diterima (prob = {probability:.4f})"
            else:
                reason = f"ditolak (prob = {probability:.4f})"

        if step <= 20 or (step % 50 == 0) or accepted and current != next_city:
            print(f"  Step {step:4d} | T = {T:8.2f} | {current:20s} -> "
                  f"{next_city:20s} | dE = {delta_e:+4d} | {reason}")

        if accepted:
            total_distance += distance
            current = next_city
            path.append(current)

        # Turunkan suhu (cooling schedule)
        T *= cooling_rate

    # Tampilkan hasil
    print("\n" + "=" * 60)
    if current == goal:
        print(f"  [V] BERHASIL! Rute ditemukan.")
    else:
        print(f"  [X] GAGAL! Tidak sampai ke tujuan.")
        print(f"  Berhenti di: {current} (T = {T:.4f})")

    # Simplifikasi path (hapus bolak-balik)
    simplified = simplify_path(path)
    simplified_dist = calculate_distance(simplified)

    print(f"\n  Rute lengkap ({len(path)} langkah):")
    print(f"    {' -> '.join(path)}")
    print(f"    Total jarak: {total_distance} km")
    print(f"\n  Rute tersederhanakan ({len(simplified)} kota):")
    print(f"    {' -> '.join(simplified)}")
    print(f"    Total jarak: {simplified_dist} km")
    print("=" * 60)

    return simplified, simplified_dist


def simplify_path(path):
    """Sederhanakan path dengan mengambil rute tanpa pengulangan."""
    if not path:
        return path

    # Ambil kemunculan terakhir setiap kota untuk menghilangkan loop
    last_occurrence = {}
    for i, city in enumerate(path):
        last_occurrence[city] = i

    simplified = []
    i = 0
    while i < len(path):
        city = path[i]
        simplified.append(city)
        # Lompat ke kemunculan terakhir kota ini
        i = last_occurrence[city] + 1

    return simplified


def calculate_distance(path):
    """Hitung total jarak dari sebuah path."""
    total = 0
    for i in range(len(path) - 1):
        current = path[i]
        next_city = path[i + 1]
        for neighbor, dist in graph[current]:
            if neighbor == next_city:
                total += dist
                break
    return total


# ============================================================
# 5. MAIN PROGRAM
# ============================================================
if __name__ == "__main__":
    START = "Oradea"
    GOAL = "Eforie"

    print()
    print("+" + "=" * 58 + "+")
    print("|  LOCAL SEARCH: Pencarian Rute Oradea -> Eforie           |")
    print("|  Mata Kuliah: Konsep Dasar Kecerdasan Artifisial        |")
    print("|  Materi: Pertemuan VI - Local Search                     |")
    print("+" + "=" * 58 + "+")

    # --- Jalankan Hill Climbing ---
    print("\n")
    hc_path, hc_dist = hill_climbing(START, GOAL)

    # --- Jalankan Simulated Annealing ---
    random.seed(42)  # Seed untuk reproducibility
    sa_path, sa_dist = simulated_annealing(START, GOAL)

    # --- Perbandingan Hasil ---
    print("\n\n" + "=" * 60)
    print("  PERBANDINGAN HASIL")
    print("=" * 60)
    print(f"\n  {'Algoritma':<25s} {'Rute':<35s} {'Jarak':>8s}")
    print(f"  {'-'*25} {'-'*35} {'-'*8}")
    print(f"  {'Hill Climbing':<25s} {' -> '.join(hc_path):<35s} {hc_dist:>5d} km")
    print(f"  {'Simulated Annealing':<25s} {' -> '.join(sa_path):<35s} {sa_dist:>5d} km")
    print()

    print("  Catatan:")
    print("  * Hill Climbing bersifat greedy -> selalu pilih yang terbaik")
    print("    saat itu, bisa terjebak di local minimum.")
    print("  * Simulated Annealing memungkinkan langkah 'buruk' ->")
    print("    lebih mampu mengeksplorasi dan keluar dari local minimum.")
    print("  * Simulated Annealing bersifat stokastik -> hasil bisa")
    print("    berbeda setiap kali dijalankan (kecuali seed sama).")
    print()
