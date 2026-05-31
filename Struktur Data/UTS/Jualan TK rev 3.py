# Program ini mengelola stok jajanan/minuman sekolah dengan struktur data array paralel.
# Setiap indeks mewakili satu barang, sehingga nama, kategori, harga, dan data lain
# pada indeks yang sama dianggap sebagai satu data barang yang utuh.
KAPASITAS = 40

# Bagian ini menyiapkan array-array utama untuk menyimpan atribut tiap barang.
# Semua array dibuat dengan kapasitas tetap agar data bisa diakses lewat indeks yang sama.
nama_barang         = [None] * KAPASITAS
kategori            = [None] * KAPASITAS
harga               = [0]    * KAPASITAS
stok                = [0]    * KAPASITAS
batas_minimum_stok  = [0]    * KAPASITAS
hari_tidak_terjual  = [0]    * KAPASITAS

# Variabel ini dipakai untuk menandai berapa banyak data barang yang sedang aktif.
# Nilainya juga menjadi penunjuk posisi kosong berikutnya saat menambah data baru.
jumlah_data = 0


#Fungsi Utilitas
# Fungsi ini hanya menampilkan daftar menu utama agar user tahu fitur yang tersedia.
def tampilkan_menu():
    """Menampilkan menu utama program."""
    print("\n===== SISTEM PENCATATAN STOK BARANG =====")
    print("=====   Jajanan & Minuman Sekolah   =====")
    print("==========================================")
    print("1. Tambah barang")
    print("2. Hapus barang")
    print("3. Tampilkan seluruh data barang")
    print("4. Cari data barang")
    print("5. Ubah data barang")
    print("6. Cek barang yang perlu restock")
    print("7. Cek barang yang kurang laku")
    print("8. Keluar")
    print("==========================================")


# Fungsi pencarian ini dipakai ulang oleh beberapa fitur untuk menemukan posisi barang
# berdasarkan nama, sehingga proses cari, ubah, dan hapus tidak perlu menulis logika ulang.
def cari_index(nama_dicari):
    """
    Melakukan linear search pada array nama_barang.
    Perbandingan bersifat case-insensitive.
    Mengembalikan indeks jika ditemukan, -1 jika tidak.
    """
    global jumlah_data
    for i in range(jumlah_data):
        if nama_barang[i].lower() == nama_dicari.lower():
            return i
    return -1


# Fungsi sederhana ini berguna untuk mengecek apakah program masih belum punya data barang.
def data_kosong():
    """Mengecek apakah array paralel sedang kosong."""
    return jumlah_data == 0


# Fungsi validasi input angka ini memastikan data numerik yang masuk selalu aman dipakai
# karena nilainya harus berupa bilangan bulat dan tidak boleh negatif.
def input_angka_nonnegatif(pesan):
    """
    Membaca input integer non-negatif dari user.
    Terus meminta ulang jika input bukan angka atau bernilai negatif.
    """
    while True:
        masukan = input(pesan)
        try:
            nilai = int(masukan)
            if nilai < 0:
                print("  [!] Angka tidak boleh negatif. Silakan coba lagi.")
            else:
                return nilai
        except ValueError:
            print("  [!] Input harus berupa angka bulat. Silakan coba lagi.")


# -------------------- FUNGSI OPERASI UTAMA --------------------

# Bagian ini menangani proses penambahan barang baru, mulai dari validasi input
# sampai penyimpanan data ke posisi kosong berikutnya pada array paralel.
def tambah_barang():
    """
    Menambahkan data barang baru ke array paralel.
    Data ditulis pada indeks jumlah_data (posisi kosong berikutnya).
    """
    global jumlah_data

    # Cek apakah array sudah penuh
    if jumlah_data >= KAPASITAS:
        print("\n  [!] Data sudah penuh! Tidak bisa menambah barang baru.")
        return

    print("\n--- Tambah Barang Baru ---")

    # Input nama barang (tidak boleh kosong dan tidak boleh duplikat)
    while True:
        nama = input("  Nama barang        : ").strip()
        if nama == "":
            print("  [!] Nama barang tidak boleh kosong.")
        elif cari_index(nama) != -1:
            print("  [!] Barang dengan nama tersebut sudah ada.")
        else:
            break

    # Input kategori (tidak boleh kosong)
    while True:
        kat = input("  Kategori           : ").strip()
        if kat == "":
            print("  [!] Kategori tidak boleh kosong.")
        else:
            break

    # Input data numerik dengan validasi
    hrg     = input_angka_nonnegatif("  Harga (Rp)         : ")
    stk     = input_angka_nonnegatif("  Stok               : ")
    bts_min = input_angka_nonnegatif("  Batas minimum stok : ")
    hari_tt = input_angka_nonnegatif("  Hari tidak terjual : ")

    # Simpan ke array paralel pada indeks jumlah_data
    nama_barang[jumlah_data]        = nama
    kategori[jumlah_data]           = kat
    harga[jumlah_data]              = hrg
    stok[jumlah_data]               = stk
    batas_minimum_stok[jumlah_data] = bts_min
    hari_tidak_terjual[jumlah_data] = hari_tt

    jumlah_data = jumlah_data + 1

    print(f"\n  [v] Barang \"{nama}\" berhasil ditambahkan!")


# Bagian ini digunakan untuk menghapus barang yang dipilih user dari array.
# Setelah data ditemukan, elemen-elemen di belakangnya digeser agar susunan tetap rapat.
def hapus_barang():
    """
    Menghapus data barang dari array paralel.
    Penghapusan dilakukan dengan menggeser semua elemen setelah indeks
    yang dihapus ke kiri satu posisi, lalu mengosongkan elemen terakhir.
    """
    global jumlah_data

    if data_kosong():
        print("\n  [!] Belum ada data barang.")
        return

    print("\n--- Hapus Barang ---")
    nama = input("  Masukkan nama barang yang ingin dihapus: ").strip()
    idx = cari_index(nama)

    if idx == -1:
        print(f"  [!] Barang \"{nama}\" tidak ditemukan.")
        return

    # Konfirmasi penghapusan
    print(f"  Barang ditemukan: {nama_barang[idx]} (Kategori: {kategori[idx]})")
    konfirmasi = input("  Yakin ingin menghapus? (y/n): ").strip().lower()
    if konfirmasi != "y":
        print("  Penghapusan dibatalkan.")
        return

    nama_terhapus = nama_barang[idx]

    # Geser semua elemen setelah idx ke kiri (shift manual)
    for i in range(idx, jumlah_data - 1):
        nama_barang[i]        = nama_barang[i + 1]
        kategori[i]           = kategori[i + 1]
        harga[i]              = harga[i + 1]
        stok[i]               = stok[i + 1]
        batas_minimum_stok[i] = batas_minimum_stok[i + 1]
        hari_tidak_terjual[i] = hari_tidak_terjual[i + 1]

    # Kosongkan elemen terakhir setelah proses shift
    last = jumlah_data - 1
    nama_barang[last]        = None
    kategori[last]           = None
    harga[last]              = 0
    stok[last]               = 0
    batas_minimum_stok[last] = 0
    hari_tidak_terjual[last] = 0

    jumlah_data = jumlah_data - 1

    print(f"\n  [v] Barang \"{nama_terhapus}\" berhasil dihapus!")


# Fungsi ini menampilkan semua data barang dalam bentuk tabel supaya isi stok
# bisa dilihat secara menyeluruh dan lebih mudah diperiksa.
def tampilkan_semua_barang():
    """
    Menampilkan seluruh data barang yang tersimpan (traversal).
    Menggunakan format tabel sederhana agar mudah dibaca.
    """
    if data_kosong():
        print("\n  [!] Belum ada data barang.")
        return

    print("\n===== DAFTAR SELURUH BARANG =====")
    print("-" * 95)
    print(f"{'No':>3} | {'Nama Barang':<20} | {'Kategori':<12} | {'Harga':>10} | "
          f"{'Stok':>5} | {'Min Stok':>8} | {'Hari Tdk Jual':>14}")
    print("-" * 95)

    for i in range(jumlah_data):
        print(f"{i + 1:>3} | {nama_barang[i]:<20} | {kategori[i]:<12} | "
              f"Rp{harga[i]:>8,} | {stok[i]:>5} | {batas_minimum_stok[i]:>8} | "
              f"{hari_tidak_terjual[i]:>14}")

    print("-" * 95)
    print(f"  Total: {jumlah_data} barang")


# Fungsi pencarian detail ini dipakai saat user ingin melihat satu barang tertentu
# beserta seluruh informasi yang tersimpan untuk barang tersebut.
def cari_barang():
    """
    Mencari data barang berdasarkan nama menggunakan linear search.
    Jika ditemukan, menampilkan seluruh detail barang tersebut.
    """
    if data_kosong():
        print("\n  [!] Belum ada data barang.")
        return

    print("\n--- Cari Barang ---")
    nama = input("  Masukkan nama barang yang dicari: ").strip()
    idx = cari_index(nama)

    if idx == -1:
        print(f"  [!] Barang \"{nama}\" tidak ditemukan.")
        return

    # Tampilkan detail barang yang ditemukan
    print(f"\n  Barang ditemukan pada posisi ke-{idx + 1}:")
    print(f"  {'Nama Barang':<20} : {nama_barang[idx]}")
    print(f"  {'Kategori':<20} : {kategori[idx]}")
    print(f"  {'Harga':<20} : Rp{harga[idx]:,}")
    print(f"  {'Stok':<20} : {stok[idx]}")
    print(f"  {'Batas Minimum Stok':<20} : {batas_minimum_stok[idx]}")
    print(f"  {'Hari Tidak Terjual':<20} : {hari_tidak_terjual[idx]}")


# Bagian ini memungkinkan user mengubah satu atribut barang tanpa harus menginput ulang
# seluruh datanya, sehingga perbaikan data bisa dilakukan dengan lebih efisien.
def ubah_barang():
    """
    Mengubah salah satu atribut barang yang dipilih user.
    Pilihan atribut ditampilkan melalui sub-menu.
    """
    global jumlah_data

    if data_kosong():
        print("\n  [!] Belum ada data barang.")
        return

    print("\n--- Ubah Data Barang ---")
    nama = input("  Masukkan nama barang yang ingin diubah: ").strip()
    idx = cari_index(nama)

    if idx == -1:
        print(f"  [!] Barang \"{nama}\" tidak ditemukan.")
        return

    # Tampilkan data barang saat ini
    print(f"\n  Data saat ini untuk \"{nama_barang[idx]}\":")
    print(f"    1. Nama barang         : {nama_barang[idx]}")
    print(f"    2. Kategori            : {kategori[idx]}")
    print(f"    3. Harga               : Rp{harga[idx]:,}")
    print(f"    4. Stok                : {stok[idx]}")
    print(f"    5. Batas minimum stok  : {batas_minimum_stok[idx]}")
    print(f"    6. Hari tidak terjual  : {hari_tidak_terjual[idx]}")

    print("\n  Pilih atribut yang ingin diubah (1-6):")
    pilihan = input("  Pilihan: ").strip()

    if pilihan == "1":
        # Ubah nama barang (tidak boleh kosong dan tidak boleh duplikat)
        while True:
            nama_baru = input("  Nama barang baru: ").strip()
            if nama_baru == "":
                print("  [!] Nama barang tidak boleh kosong.")
            else:
                # Cek duplikat (abaikan diri sendiri)
                idx_duplikat = cari_index(nama_baru)
                if idx_duplikat != -1 and idx_duplikat != idx:
                    print("  [!] Nama tersebut sudah digunakan oleh barang lain.")
                else:
                    nama_barang[idx] = nama_baru
                    print(f"  [v] Nama barang berhasil diubah menjadi \"{nama_baru}\".")
                    break

    elif pilihan == "2":
        while True:
            kat_baru = input("  Kategori baru: ").strip()
            if kat_baru == "":
                print("  [!] Kategori tidak boleh kosong.")
            else:
                kategori[idx] = kat_baru
                print(f"  [v] Kategori berhasil diubah menjadi \"{kat_baru}\".")
                break

    elif pilihan == "3":
        harga_baru = input_angka_nonnegatif("  Harga baru (Rp): ")
        harga[idx] = harga_baru
        print(f"  [v] Harga berhasil diubah menjadi Rp{harga_baru:,}.")

    elif pilihan == "4":
        stok_baru = input_angka_nonnegatif("  Stok baru: ")
        stok[idx] = stok_baru
        print(f"  [v] Stok berhasil diubah menjadi {stok_baru}.")

    elif pilihan == "5":
        bts_baru = input_angka_nonnegatif("  Batas minimum stok baru: ")
        batas_minimum_stok[idx] = bts_baru
        print(f"  [v] Batas minimum stok berhasil diubah menjadi {bts_baru}.")

    elif pilihan == "6":
        hari_baru = input_angka_nonnegatif("  Hari tidak terjual baru: ")
        hari_tidak_terjual[idx] = hari_baru
        print(f"  [v] Hari tidak terjual berhasil diubah menjadi {hari_baru}.")

    else:
        print("  [!] Pilihan tidak valid.")


# Fungsi ini memfilter barang yang stoknya sudah menyentuh atau melewati batas minimum,
# sehingga user bisa cepat mengetahui barang mana yang perlu ditambah persediaannya.
def cek_restock():
    """
    Menampilkan barang yang perlu direstock.
    Kondisi: stok[i] <= batas_minimum_stok[i]
    """
    if data_kosong():
        print("\n  [!] Belum ada data barang.")
        return

    print("\n===== BARANG YANG PERLU DIRESTOCK =====")
    print("-" * 70)
    print(f"{'No':>3} | {'Nama Barang':<20} | {'Stok':>5} | {'Min Stok':>8} | {'Kekurangan':>10}")
    print("-" * 70)

    ditemukan = 0  # penghitung barang yang memenuhi kondisi
    for i in range(jumlah_data):
        if stok[i] <= batas_minimum_stok[i]:
            ditemukan = ditemukan + 1
            selisih = batas_minimum_stok[i] - stok[i]
            print(f"{ditemukan:>3} | {nama_barang[i]:<20} | {stok[i]:>5} | "
                  f"{batas_minimum_stok[i]:>8} | {selisih:>10}")

    if ditemukan == 0:
        print("  Tidak ada barang yang perlu direstock.")
    else:
        print("-" * 70)
        print(f"  Total: {ditemukan} barang perlu direstock.")


# Fungsi ini membantu mengevaluasi barang yang penjualannya lambat dengan melihat
# kombinasi stok yang masih tinggi dan lama tidak terjual.
def cek_kurang_laku():
    """
    Menampilkan barang yang tergolong kurang laku.
    Kondisi: stok[i] > 15 DAN hari_tidak_terjual[i] > 7
    """
    if data_kosong():
        print("\n  [!] Belum ada data barang.")
        return

    print("\n===== BARANG YANG KURANG LAKU =====")
    print("-" * 75)
    print(f"{'No':>3} | {'Nama Barang':<20} | {'Kategori':<12} | "
          f"{'Stok':>5} | {'Hari Tdk Jual':>14}")
    print("-" * 75)

    ditemukan = 0  # penghitung barang yang memenuhi kondisi
    for i in range(jumlah_data):
        if stok[i] > 15 and hari_tidak_terjual[i] > 7:
            ditemukan = ditemukan + 1
            print(f"{ditemukan:>3} | {nama_barang[i]:<20} | {kategori[i]:<12} | "
                  f"{stok[i]:>5} | {hari_tidak_terjual[i]:>14}")

    if ditemukan == 0:
        print("  Tidak ada barang yang tergolong kurang laku.")
    else:
        print("-" * 75)
        print(f"  Total: {ditemukan} barang kurang laku.")


# -------------------- FUNGSI UTAMA --------------------

# Fungsi utama bertindak sebagai pengendali alur program:
# menampilkan menu, membaca pilihan user, lalu memanggil fitur yang sesuai.
def main():
    """
    Loop utama program. Menampilkan menu, membaca pilihan user,
    dan memanggil fungsi yang sesuai sampai user memilih keluar.
    """
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu (1-8): ").strip()

        if pilihan == "1":
            tambah_barang()
        elif pilihan == "2":
            hapus_barang()
        elif pilihan == "3":
            tampilkan_semua_barang()
        elif pilihan == "4":
            cari_barang()
        elif pilihan == "5":
            ubah_barang()
        elif pilihan == "6":
            cek_restock()
        elif pilihan == "7":
            cek_kurang_laku()
        elif pilihan == "8":
            print("\nProgram selesai. Terima kasih!")
            break
        else:
            print("\n  [!] Pilihan tidak valid. Silakan masukkan angka 1-8.")


# Bagian entry point memastikan program utama hanya berjalan saat file ini
# dieksekusi langsung, bukan ketika file diimpor dari file Python lain.
# -------------------- ENTRY POINT --------------------

if __name__ == "__main__":
    main()
