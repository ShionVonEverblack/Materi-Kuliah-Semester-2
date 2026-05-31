import heapq  # Mengimpor modul heapq untuk priority queue (min-heap) pada algoritma A*.

graph = {  # Dictionary graph: tiap node berisi tetangga dan jarak langsungnya (km perkiraan).
    "UNESA Ketintang": {"Ketintang Exit": 0.4},
    "Ketintang Exit": {"UNESA Ketintang": 0.4, "Ahmad Yani": 0.8},
    "Ahmad Yani": {"Ketintang Exit": 0.8, "Wonokromo": 1.2, "Mayjen Sungkono": 2.0},
    "Wonokromo": {"Ahmad Yani": 1.2, "Diponegoro": 1.4},
    "Diponegoro": {"Wonokromo": 1.4, "Mayjen Sungkono": 1.1},
    "Mayjen Sungkono": {"Diponegoro": 1.1, "Ahmad Yani": 2.0, "Satelit": 2.5},
    "Satelit": {"Mayjen Sungkono": 2.5, "Wiyung": 1.6, "Babatan": 1.7},
    "Wiyung": {"Satelit": 1.6, "Babatan": 1.2, "Lakarsantri": 1.5},
    "Babatan": {"Satelit": 1.7, "Wiyung": 1.2, "Lidah Kulon": 1.3},
    "Lakarsantri": {"Wiyung": 1.5, "Lidah Kulon": 1.0},
    "Lidah Kulon": {"Lakarsantri": 1.0, "Babatan": 1.3, "UNESA Lidah Wetan": 0.9},
    "UNESA Lidah Wetan": {"Lidah Kulon": 0.9},
}  # Akhir definisi graph.

h = {  # Dictionary heuristic h(n): estimasi jarak ke UNESA Lidah Wetan (km perkiraan garis lurus).
    "UNESA Ketintang": 7.0,
    "Ketintang Exit": 6.6,
    "Ahmad Yani": 5.8,
    "Wonokromo": 5.0,
    "Diponegoro": 4.5,
    "Mayjen Sungkono": 4.0,
    "Satelit": 2.8,
    "Wiyung": 2.1,
    "Babatan": 1.4,
    "Lakarsantri": 1.1,
    "Lidah Kulon": 0.6,
    "UNESA Lidah Wetan": 0.0,
}  # Akhir definisi heuristic.

def astar(graph, h, start, goal):  # Fungsi A* untuk mencari rute dari start ke goal.
    open_heap = []  # Priority queue berisi node yang akan dieksplorasi (berdasarkan f terkecil).
    g_cost = {}  # Menyimpan biaya aktual terbaik dari start ke setiap node (g).
    parent = {}  # Menyimpan parent tiap node untuk rekonstruksi jalur akhir.

    g_cost[start] = 0  # Biaya dari start ke dirinya sendiri adalah 0.
    parent[start] = None  # Start tidak punya parent.
    heapq.heappush(open_heap, (h[start], start))  # Masukkan start ke heap dengan f = g + h = 0 + h[start].

    while open_heap:  # Ulangi selama masih ada node dalam open list.
        f, current = heapq.heappop(open_heap)  # Ambil node dengan nilai f paling kecil.

        if current == goal:  # Jika node saat ini adalah tujuan,
            path = []  # Siapkan list untuk menampung jalur.
            node = current  # Mulai rekonstruksi dari goal.
            while node is not None:  # Telusuri parent sampai node awal.
                path.append(node)  # Tambahkan node ke jalur (urutan terbalik).
                node = parent[node]  # Pindah ke parent node sebelumnya.
            path.reverse()  # Balik urutan agar jalur dari start ke goal.
            return path, g_cost[current]  # Kembalikan jalur dan total biaya akhirnya.

        for neighbor, dist in graph[current].items():  # Iterasi semua tetangga node saat ini.
            tentative_g = g_cost[current] + dist  # Hitung biaya baru ke tetangga melalui current.

            if neighbor not in g_cost or tentative_g < g_cost[neighbor]:  # Jika belum pernah dikunjungi atau biaya baru lebih murah,
                g_cost[neighbor] = tentative_g  # Perbarui biaya terbaik tetangga.
                parent[neighbor] = current  # Set parent tetangga menjadi current.
                heapq.heappush(open_heap, (tentative_g + h[neighbor], neighbor))  # Masukkan tetangga ke heap dengan prioritas f = g + h.

    return None, float("inf")  # Jika goal tidak ditemukan, kembalikan path None dan biaya tak hingga.

path, cost = astar(graph, h, "UNESA Ketintang", "UNESA Lidah Wetan")  # Jalankan A* dari Ketintang ke Lidah Wetan.
print("Path:", path)  # Tampilkan jalur yang ditemukan.
print("Cost (km perkiraan):", cost)  # Tampilkan total biaya jalur.
