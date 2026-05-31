import heapq  # Mengimpor modul heapq untuk priority queue (min-heap) pada algoritma A*.

graph = {  # Dictionary graph: tiap kota berisi tetangga dan jarak langsungnya.
    "Arad": {"Zerind": 75, "Sibiu": 140, "Timisoara": 118},  # Koneksi dari Arad ke kota tetangga.
    "Zerind": {"Arad": 75, "Oradea": 71},  # Koneksi dari Zerind.
    "Oradea": {"Zerind": 71, "Sibiu": 151},  # Koneksi dari Oradea.
    "Sibiu": {"Arad": 140, "Oradea": 151, "Fagaras": 99, "Rimnicu Vilcea": 80},  # Koneksi dari Sibiu.
    "Timisoara": {"Arad": 118, "Lugoj": 111},  # Koneksi dari Timisoara.
    "Lugoj": {"Timisoara": 111, "Mehadia": 70},  # Koneksi dari Lugoj.
    "Mehadia": {"Lugoj": 70, "Dobreta": 75},  # Koneksi dari Mehadia.
    "Dobreta": {"Mehadia": 75, "Craiova": 120},  # Koneksi dari Dobreta.
    "Craiova": {"Dobreta": 120, "Rimnicu Vilcea": 146, "Pitesti": 138},  # Koneksi dari Craiova.
    "Rimnicu Vilcea": {"Sibiu": 80, "Craiova": 146, "Pitesti": 97},  # Koneksi dari Rimnicu Vilcea.
    "Fagaras": {"Sibiu": 99, "Bucharest": 211},  # Koneksi dari Fagaras.
    "Pitesti": {"Rimnicu Vilcea": 97, "Craiova": 138, "Bucharest": 101},  # Koneksi dari Pitesti.
    "Bucharest": {"Fagaras": 211, "Pitesti": 101, "Giurgiu": 90, "Urziceni": 85},  # Koneksi dari Bucharest.
    "Giurgiu": {"Bucharest": 90},  # Koneksi dari Giurgiu.
    "Urziceni": {"Bucharest": 85, "Hirsova": 98, "Vaslui": 142},  # Koneksi dari Urziceni.
    "Hirsova": {"Urziceni": 98, "Eforie": 86},  # Koneksi dari Hirsova.
    "Eforie": {"Hirsova": 86},  # Koneksi dari Eforie.
    "Vaslui": {"Urziceni": 142, "Iasi": 92},  # Koneksi dari Vaslui.
    "Iasi": {"Vaslui": 92, "Neamt": 87},  # Koneksi dari Iasi.
    "Neamt": {"Iasi": 87},  # Koneksi dari Neamt.
}  # Akhir definisi graph.

h = {  # Dictionary heuristic h(n): estimasi jarak tiap kota ke Bucharest.
    "Arad": 366, "Bucharest": 0, "Craiova": 160, "Dobreta": 242, "Eforie": 161,  # Nilai heuristic sebagian kota.
    "Fagaras": 176, "Giurgiu": 77, "Hirsova": 151, "Iasi": 226, "Lugoj": 244,  # Lanjutan nilai heuristic.
    "Mehadia": 241, "Neamt": 234, "Oradea": 380, "Pitesti": 100, "Rimnicu Vilcea": 193,  # Lanjutan nilai heuristic.
    "Sibiu": 253, "Timisoara": 329, "Urziceni": 80, "Vaslui": 199, "Zerind": 374,  # Lanjutan nilai heuristic.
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

path, cost = astar(graph, h, "Arad", "Bucharest")  # Jalankan A* dari Arad ke Bucharest.
print("Path:", path)  # Tampilkan jalur yang ditemukan.
print("Cost:", cost)  # Tampilkan total biaya jalur.