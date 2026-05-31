"""Script penjelasan untuk kode A* pada peta Romania."""


def tampilkan_penjelasan():
    print("=" * 70)
    print("PENJELASAN KODE: A* SEARCH PADA PETA ROMANIA")
    print("=" * 70)

    print("\n1) TUJUAN PROGRAM")
    print("- Mencari rute dengan biaya paling kecil dari kota awal ke kota tujuan.")
    print("- Pada kode kamu: dari Arad ke Bucharest.")

    print("\n2) BAGIAN DATA")
    print("- graph  : berisi tetangga setiap kota + jarak jalan sebenarnya.")
    print("- h      : heuristic, yaitu perkiraan jarak garis lurus ke Bucharest.")

    print("\n3) IDE ALGORITMA A*")
    print("- A* memilih kota berdasarkan nilai f(n) terkecil.")
    print("- Rumus: f(n) = g(n) + h(n)")
    print("  g(n): biaya nyata dari start ke kota n")
    print("  h(n): perkiraan biaya dari n ke goal")

    print("\n4) STRUKTUR PENTING DI FUNGSI astar()")
    print("- open_heap : antrean prioritas (min-heap) berisi kandidat kota.")
    print("- g_cost    : menyimpan biaya terbaik sementara ke tiap kota.")
    print("- parent    : menyimpan asal kota untuk membentuk jalur akhir.")

    print("\n5) ALUR EKSEKUSI")
    print("1. Mulai dari start: g_cost[start] = 0.")
    print("2. Masukkan start ke heap dengan prioritas f = h(start).")
    print("3. Ulangi selama heap tidak kosong:")
    print("   - Ambil kota dengan f terkecil.")
    print("   - Jika kota itu goal, berhenti lalu rekonstruksi path.")
    print("   - Jika bukan, cek semua tetangganya.")
    print("   - Hitung tentative_g = g_cost[current] + jarak(current, tetangga).")
    print("   - Jika lebih baik, update g_cost, parent, dan masukkan ke heap.")
    print("4. Jika goal ditemukan, return path dan total cost.")

    print("\n6) HASIL DARI KODE KAMU")
    print("- Path: ['Arad', 'Sibiu', 'Rimnicu Vilcea', 'Pitesti', 'Bucharest']")
    print("- Cost: 418")

    print("\n7) CATATAN HEURISTIC")
    print("- Nilai heuristic di kode kamu adalah data referensi (hardcoded).")
    print("- Contoh h(Arad)=366 artinya estimasi jarak Arad ke Bucharest.")
    print("- Nilai ini membantu A* lebih cepat menuju goal.")

    print("\n" + "=" * 70)
    print("Selesai.")
    print("=" * 70)


if __name__ == "__main__":
    tampilkan_penjelasan()
