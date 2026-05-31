# Membuat dictionary graph yang merepresentasikan peta Romania, berisi kota-kota sebagai key
graph = {
    # Kota Oradea terhubung ke Zerind (jarak 71) dan Sibiu (jarak 151)
    'Oradea': [('Zerind', 71), ('Sibiu', 151)],
    # Kota Zerind terhubung ke Oradea (jarak 71) dan Arad (jarak 75)
    'Zerind': [('Oradea', 71), ('Arad', 75)],
    # Kota Arad terhubung ke Zerind (jarak 75), Sibiu (jarak 140), dan Timisoara (jarak 118)
    'Arad': [('Zerind', 75), ('Sibiu', 140), ('Timisoara', 118)],
    # Kota Timisoara terhubung ke Arad (jarak 118) dan Lugoj (jarak 111)
    'Timisoara': [('Arad', 118), ('Lugoj', 111)],
    # Kota Lugoj terhubung ke Timisoara (jarak 111) dan Mehadia (jarak 70)
    'Lugoj': [('Timisoara', 111), ('Mehadia', 70)],
    # Kota Mehadia terhubung ke Lugoj (jarak 70) dan Dobreta (jarak 75)
    'Mehadia': [('Lugoj', 70), ('Dobreta', 75)],
    # Kota Dobreta terhubung ke Mehadia (jarak 75) dan Craiova (jarak 120)
    'Dobreta': [('Mehadia', 75), ('Craiova', 120)],
    # Kota Craiova terhubung ke Dobreta (jarak 120), Rimnicu Vilcea (jarak 146), dan Pitesti (jarak 138)
    'Craiova': [('Dobreta', 120), ('Rimnicu Vilcea', 146), ('Pitesti', 138)],
    # Kota Sibiu terhubung ke Oradea (jarak 151), Arad (jarak 140), Fagaras (jarak 99), dan Rimnicu Vilcea (jarak 80)
    'Sibiu': [('Oradea', 151), ('Arad', 140), ('Fagaras', 99), ('Rimnicu Vilcea', 80)],
    # Kota Fagaras terhubung ke Sibiu (jarak 99) dan Bucharest (jarak 211)
    'Fagaras': [('Sibiu', 99), ('Bucharest', 211)],
    # Kota Rimnicu Vilcea terhubung ke Sibiu (jarak 80), Craiova (jarak 146), dan Pitesti (jarak 97)
    'Rimnicu Vilcea': [('Sibiu', 80), ('Craiova', 146), ('Pitesti', 97)],
    # Kota Pitesti terhubung ke Rimnicu Vilcea (jarak 97), Craiova (jarak 138), dan Bucharest (jarak 101)
    'Pitesti': [('Rimnicu Vilcea', 97), ('Craiova', 138), ('Bucharest', 101)],
    # Kota Bucharest terhubung ke Fagaras (jarak 211), Pitesti (jarak 101), Giurgiu (jarak 90), dan Urziceni (jarak 85)
    'Bucharest': [('Fagaras', 211), ('Pitesti', 101), ('Giurgiu', 90), ('Urziceni', 85)],
    # Kota Giurgiu terhubung ke Bucharest (jarak 90)
    'Giurgiu': [('Bucharest', 90)],
    # Kota Urziceni terhubung ke Bucharest (jarak 85), Hirsova (jarak 98), dan Vaslui (jarak 142)
    'Urziceni': [('Bucharest', 85), ('Hirsova', 98), ('Vaslui', 142)],
    # Kota Hirsova terhubung ke Urziceni (jarak 98) dan Eforie (jarak 86)
    'Hirsova': [('Urziceni', 98), ('Eforie', 86)],
    # Kota Eforie terhubung ke Hirsova (jarak 86)
    'Eforie': [('Hirsova', 86)],
    # Kota Vaslui terhubung ke Urziceni (jarak 142) dan Iasi (jarak 92)
    'Vaslui': [('Urziceni', 142), ('Iasi', 92)],
    # Kota Iasi terhubung ke Vaslui (jarak 92) dan Neamt (jarak 87)
    'Iasi': [('Vaslui', 92), ('Neamt', 87)],
    # Kota Neamt terhubung ke Iasi (jarak 87)
    'Neamt': [('Iasi', 87)],
}

# Membuat dictionary heuristik (h) yang berisi perkiraan jarak dari setiap kota ke kota tujuan (Eforie)
h = {
    "Arad": 650, "Bucharest": 200, "Craiova": 380, "Dobreta": 480, "Eforie": 0,
    "Fagaras": 430, "Giurgiu": 250, "Hirsova": 86, "Iasi": 400, "Lugoj": 550,
    "Mehadia": 510, "Neamt": 440, "Oradea": 730, "Pitesti": 300, "Rimnicu Vilcea": 410,
    "Sibiu": 530, "Timisoara": 600, "Urziceni": 150, "Vaslui": 335, "Zerind": 690,
}

# Mendefinisikan fungsi hill_climbing yang menerima parameter kota awal (start) dan kota tujuan (goal)
def hill_climbing(start, goal):
    # Menyimpan posisi kota saat ini, dimulai dari kota awal
    current = start
    # Membuat list path untuk menyimpan rute perjalanan, diisi kota awal
    path = [current]
    # Menginisialisasi total jarak tempuh dengan nilai 0
    total_distance = 0
    # Membuat set visited untuk menyimpan kota yang sudah dikunjungi agar tidak dikunjungi lagi
    visited = {current}

    # Menampilkan kota awal perjalanan
    print(f"\n  dari : {start}")
    # Menampilkan kota tujuan perjalanan
    print(f"  ke  : {goal}")

    # Menginisialisasi penghitung langkah dengan nilai 0
    langkah = 0
    # Memulai loop selama kota saat ini belum sama dengan kota tujuan
    while current != goal:
        # Menambah penghitung langkah sebanyak 1
        langkah += 1
        # Mengambil daftar kota tetangga dari kota saat ini beserta jaraknya
        neighbors = graph[current]

        # Menginisialisasi variabel untuk menyimpan tetangga terbaik (belum ditemukan)
        best_neighbor = None
        # Menyimpan nilai heuristik kota saat ini sebagai pembanding awal
        best_heuristic = h[current]
        # Menginisialisasi jarak ke tetangga terbaik dengan nilai 0
        best_distance = 0

        # Menampilkan informasi langkah ke berapa dan posisi kota saat ini beserta nilai heuristiknya
        print(f"\nLangkah ke {langkah}: posisi sekarang ada di {current} (h = {h[current]})")
        # Menampilkan teks header daftar tetangga
        print(f"node tetangga yang ada")

        # Melakukan loop untuk setiap tetangga beserta jaraknya dari kota saat ini
        for neighbor, distance in neighbors:
            # Mengambil nilai heuristik dari kota tetangga
            htetangga = h[neighbor]
            # Menginisialisasi string status kosong untuk menandai apakah tetangga sudah dikunjungi
            status = ""
            # Mengecek apakah kota tetangga sudah pernah dikunjungi
            if neighbor in visited:
                # Jika sudah dikunjungi, beri tanda status "(dah disini)"
                status = "(dah disini)"
            # Menampilkan informasi tetangga: nama kota, jarak, nilai heuristik, dan status kunjungan
            print(f"-{neighbor} jarak={distance} h={htetangga}{status}")

            # Mengecek apakah tetangga belum dikunjungi DAN nilai heuristiknya lebih kecil dari yang terbaik saat ini
            if neighbor not in visited and htetangga < best_heuristic:
                # Jika ya, simpan tetangga ini sebagai tetangga terbaik
                best_neighbor = neighbor
                # Perbarui nilai heuristik terbaik dengan nilai heuristik tetangga ini
                best_heuristic = htetangga
                # Simpan jarak ke tetangga terbaik ini
                best_distance = distance

        # Mengecek apakah tidak ditemukan tetangga yang lebih baik (tetap None)
        if best_neighbor == None:
            # Menampilkan pesan bahwa tidak ada tetangga yang lebih baik
            print(f"\nTidak ada node ttangga yang lebih baik")
            # Menampilkan pesan bahwa hill climbing berhenti di kota saat ini
            print(f"hill clim stop : {current}")
            # Menghentikan loop while karena tidak bisa melanjutkan
            break

        # Menambahkan tetangga terbaik ke dalam set visited (sudah dikunjungi)
        visited.add(best_neighbor)
        # Menambahkan jarak ke tetangga terbaik ke total jarak tempuh
        total_distance += best_distance
        # Memperbarui posisi kota saat ini ke tetangga terbaik
        current = best_neighbor
        # Menambahkan kota saat ini ke dalam list rute perjalanan
        path.append(current)
        # Menampilkan pesan bahwa belum sampai tujuan dan pindah ke kota tetangga terbaik
        print(f"belum ketemu, lanjut pindah ke: {best_neighbor} h = {best_heuristic}")

    # Mengecek apakah kota saat ini sudah sama dengan kota tujuan (berhasil sampai)
    if current == goal:
        # Menampilkan pesan berhasil menemukan rute
        print(f"titing!!!, rute dari oradea ke eforie ketemu YEY")
    # Jika tidak berhasil sampai ke tujuan
    else:
        # Menampilkan pesan gagal karena terjebak di local optimum
        print(f"tetot, ga ada node tetangga yang lebih baik/optimum, jadi stop disnii")
    # Menampilkan rute perjalanan yang ditempuh dengan format kota dipisahkan tanda "-"
    print(f"\nrute:{'-'.join(path)}")
    # Menampilkan total jarak dari kota awal ke kota tujuan
    print(f"total jarak dari oradea ke eforie:{total_distance}")

# Menentukan kota awal perjalanan yaitu Oradea
start = "Oradea"
# Menentukan kota tujuan perjalanan yaitu Eforie
goal = "Eforie"
# Memanggil fungsi hill_climbing dengan parameter kota awal dan kota tujuan
hill_climbing(start, goal)
# Mencetak baris kosong sebagai pemisah di akhir program
print()