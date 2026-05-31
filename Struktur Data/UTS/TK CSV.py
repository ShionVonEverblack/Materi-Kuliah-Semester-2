#kompleksitas waktu: O(n) untuk operasi pencarian, penambahan, penghapusan, dan perubahan data 
#karena menggunakan array paralel dengan traversal linear. Kompleksitas ruang: O(n) 
#untuk menyimpan data barang dalam 6 array paralel dengan kapasitas maksimal n=40.

# Import library yang dibutuhkan program
import csv
import os

# Konstanta konfigurasi: kapasitas maksimal array dan lokasi file CSV
KAPASITAS = 40
NAMA_FILE = "barang jualan TK.csv"
LOKASI_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), NAMA_FILE)

#Bagian penggunaaan Array terlihat disini, dengan 6 array paralel untuk 
#menyimpan atribut barang yang berbeda namun terkait berdasarkan index yang sama.
# Array paralel sebagai struktur data utama untuk menyimpan informasi barang
nama_barang = [None] * KAPASITAS
kategori = [None] * KAPASITAS
harga = [0] * KAPASITAS
stok = [0] * KAPASITAS
batas_minimum_stok = [0] * KAPASITAS
hari_tidak_terjual = [0] * KAPASITAS

# Pencacah jumlah data aktif di dalam array
jumlah_data = 0

# Membuat file CSV dengan header jika file belum ada atau masih kosong
def buat_file_jika_belum_ada():
    # Cek apakah file belum ada atau kosong, jika iya buat file baru dengan header
    if (not os.path.exists(LOKASI_FILE)) or os.path.getsize(LOKASI_FILE) == 0:
        with open(LOKASI_FILE, "w", newline="", encoding="utf-8") as file_csv:
            writer = csv.writer(file_csv)
            writer.writerow(
                [
                    "nama_barang",
                    "kategori",
                    "harga",
                    "stok",
                    "batas_minimum_stok",
                    "hari_tidak_terjual",
                ]
            )

# Mengosongkan satu slot data pada semua array paralel berdasarkan index
def kosongkan_slot(index):
    nama_barang[index] = None
    kategori[index] = None
    harga[index] = 0
    stok[index] = 0
    batas_minimum_stok[index] = 0
    hari_tidak_terjual[index] = 0

# Menghapus seluruh isi array dan mengatur ulang jumlah data ke nol
def reset_semua_array():
    global jumlah_data

    # === TRAVERSAL SEKUENSIAL (RESET) ===
    # Mengunjungi setiap slot array dari index 0 sampai KAPASITAS-1
    # untuk mengosongkan seluruh data. Kompleksitas: O(n)
    for i in range(KAPASITAS):
        kosongkan_slot(i)

    jumlah_data = 0

# Memuat data dari file CSV ke dalam array paralel dengan validasi setiap baris
def load_data_dari_csv():
    global jumlah_data

    # Pastikan file CSV ada dan reset array sebelum memuat data baru
    buat_file_jika_belum_ada()
    reset_semua_array()

    # Buka dan baca file CSV baris per baris
    with open(LOKASI_FILE, "r", newline="", encoding="utf-8") as file_csv:
        reader = csv.reader(file_csv)

        # === TRAVERSAL SEKUENSIAL (LOAD DATA) ===
        # Membaca setiap baris CSV secara berurutan dari atas ke bawah
        # lalu memasukkan data yang valid ke dalam array paralel. Kompleksitas: O(n)
        for nomor_baris, baris in enumerate(reader, start=1):
            # Lewati baris header
            if nomor_baris == 1 and len(baris) >= 6 and baris[0].strip().lower() == "nama_barang":
                continue

            # Validasi: lewati baris yang formatnya tidak lengkap
            if not baris or len(baris) < 6:
                if baris:
                    print(f"Baris CSV ke-{nomor_baris} dilewati karena formatnya tidak lengkap.")
                continue

            # Cek apakah array sudah penuh
            if jumlah_data >= KAPASITAS:
                print("Kapasitas array penuh, data CSV selebihnya tidak dapat dimuat.")
                break

            # Ambil nama dan kategori dari baris CSV
            nama = baris[0].strip()
            kat = baris[1].strip()

            # Validasi: lewati jika nama kosong
            if nama == "":
                print(f"Baris CSV ke-{nomor_baris} dilewati karena nama barang kosong.")
                continue

            # Validasi: lewati jika nama sudah ada (duplikat)
            # (Memanggil cari_index yang menggunakan LINEAR SEARCH untuk cek duplikat)
            if cari_index(nama) != -1:
                print(f"Baris CSV ke-{nomor_baris} dilewati karena nama barang duplikat: {nama}.")
                continue

            # Parsing data angka dengan penanganan error
            try:
                hrg = int(baris[2])
                stk = int(baris[3])
                batas = int(baris[4])
                hari = int(baris[5])
            except ValueError:
                print(f"Baris CSV ke-{nomor_baris} dilewati karena ada data angka yang tidak valid.")
                continue

            # Validasi: lewati jika ada angka negatif
            if hrg < 0 or stk < 0 or batas < 0 or hari < 0:
                print(f"Baris CSV ke-{nomor_baris} dilewati karena ada angka negatif.")
                continue

            # Simpan data yang valid ke dalam array paralel
            nama_barang[jumlah_data] = nama
            kategori[jumlah_data] = kat
            harga[jumlah_data] = hrg
            stok[jumlah_data] = stk
            batas_minimum_stok[jumlah_data] = batas
            hari_tidak_terjual[jumlah_data] = hari
            jumlah_data += 1

# Menyimpan seluruh isi array paralel ke file CSV (overwrite seluruh file)
def simpan_data_ke_csv():
    with open(LOKASI_FILE, "w", newline="", encoding="utf-8") as file_csv:
        writer = csv.writer(file_csv)
        # Tulis baris header
        writer.writerow(
            [
                "nama_barang",
                "kategori",
                "harga",
                "stok",
                "batas_minimum_stok",
                "hari_tidak_terjual",
            ]
        )

        # === TRAVERSAL SEKUENSIAL (SIMPAN DATA) ===
        # Mengunjungi setiap elemen array dari index 0 sampai jumlah_data-1
        # untuk menulis semua data barang ke file CSV. Kompleksitas: O(n)
        for i in range(jumlah_data):
            writer.writerow(
                [
                    nama_barang[i],
                    kategori[i],
                    harga[i],
                    stok[i],
                    batas_minimum_stok[i],
                    hari_tidak_terjual[i],
                ]
            )

# Mencari index barang berdasarkan nama (case-insensitive), return -1 jika tidak ketemu
def cari_index(nama_dicari):
    # Ubah input ke huruf kecil untuk pencarian case-insensitive
    nama_dicari = nama_dicari.strip().lower()

    # === LINEAR SEARCH (PENCARIAN LINEAR) ===
    # Menelusuri array dari index 0 ke jumlah_data-1 satu per satu.
    # Membandingkan setiap elemen dengan nama yang dicari.
    # Best case: O(1) jika ditemukan di index pertama.
    # Worst case: O(n) jika ditemukan di index terakhir atau tidak ditemukan.
    for i in range(jumlah_data):
        if nama_barang[i] is not None and nama_barang[i].strip().lower() == nama_dicari:
            return i  # Ditemukan, kembalikan index-nya

    # Return -1 jika tidak ditemukan setelah seluruh array ditelusuri
    return -1

# Mengecek apakah array masih kosong (belum ada data aktif)
def data_kosong():
    return jumlah_data == 0

# Membaca input integer non-negatif dari user dengan validasi berulang
def input_angka(prompt):
    # Loop terus sampai user memasukkan angka yang valid
    while True:
        nilai = input(prompt).strip()

        # Coba konversi ke integer dan validasi tidak negatif
        try:
            angka = int(nilai)
            if angka < 0:
                print("Input harus bilangan bulat dan tidak boleh negatif.")
            else:
                return angka
        except ValueError:
            print("Input tidak valid. Masukkan bilangan bulat.")

# Menampilkan detail lengkap satu barang berdasarkan index-nya di array
def tampilkan_detail_barang(index):
    print(f"Nama barang          : {nama_barang[index]}")
    print(f"Kategori             : {kategori[index]}")
    print(f"Harga                : Rp {harga[index]}")
    print(f"Stok                 : {stok[index]}")
    print(f"Batas minimum stok   : {batas_minimum_stok[index]}")
    print(f"Hari tidak terjual   : {hari_tidak_terjual[index]}")

# Menambahkan data barang baru ke array lalu menyimpannya ke CSV
def tambah_barang():
    global jumlah_data

    # Cek apakah array masih punya ruang kosong
    if jumlah_data >= KAPASITAS:
        print("Data penuh. Tidak bisa menambah barang baru.")
        return

    # Input nama barang dengan validasi tidak kosong dan tidak duplikat
    while True:
        nama = input("Masukkan nama barang: ").strip()
        if nama == "":
            print("Nama barang tidak boleh kosong.")
        elif cari_index(nama) != -1:  # Memanggil LINEAR SEARCH untuk cek duplikat
            print("Gagal menambah barang. Nama barang sudah ada.")
            return
        else:
            break

    # Input kategori dengan validasi tidak kosong
    while True:
        kat = input("Masukkan kategori: ").strip()
        if kat == "":
            print("Kategori tidak boleh kosong.")
        else:
            break

    # Input data angka (harga, stok, batas minimum, hari tidak terjual)
    hrg = input_angka("Masukkan harga: ")
    stk = input_angka("Masukkan stok: ")
    batas = input_angka("Masukkan batas minimum stok: ")
    hari = input_angka("Masukkan hari tidak terjual: ")

    # Simpan data baru ke slot berikutnya di array paralel
    nama_barang[jumlah_data] = nama
    kategori[jumlah_data] = kat
    harga[jumlah_data] = hrg
    stok[jumlah_data] = stk
    batas_minimum_stok[jumlah_data] = batas
    hari_tidak_terjual[jumlah_data] = hari
    jumlah_data += 1

    # Sinkronkan perubahan ke file CSV
    simpan_data_ke_csv()
    print("Barang berhasil ditambahkan dan disimpan ke CSV.")

# Menghapus data barang berdasarkan nama lalu menggeser elemen array ke kiri
def hapus_barang():
    global jumlah_data

    # Cek apakah ada data yang bisa dihapus
    if data_kosong():
        print("Data kosong. Belum ada barang yang bisa dihapus.")
        return

    # Cari barang berdasarkan nama yang diinput user
    nama = input("Masukkan nama barang yang akan dihapus: ").strip()
    index = cari_index(nama)  # Memanggil LINEAR SEARCH untuk mencari index barang

    if index == -1:
        print("Barang tidak ditemukan.")
        return

    nama_dihapus = nama_barang[index]

    # === TRAVERSAL GESER KIRI (LEFT-SHIFT) ===
    # Setelah elemen dihapus, elemen-elemen setelahnya digeser ke kiri
    # satu posisi untuk menutup celah kosong dan menjaga array tetap rapat.
    # Traversal dimulai dari index yang dihapus sampai elemen terakhir.
    # Kompleksitas: O(n) pada worst case (hapus elemen pertama).
    for i in range(index, jumlah_data - 1):
        nama_barang[i] = nama_barang[i + 1]
        kategori[i] = kategori[i + 1]
        harga[i] = harga[i + 1]
        stok[i] = stok[i + 1]
        batas_minimum_stok[i] = batas_minimum_stok[i + 1]
        hari_tidak_terjual[i] = hari_tidak_terjual[i + 1]

    # Kosongkan slot terakhir dan kurangi jumlah data
    kosongkan_slot(jumlah_data - 1)
    jumlah_data -= 1

    # Sinkronkan perubahan ke file CSV
    simpan_data_ke_csv()
    print(f"Barang '{nama_dihapus}' berhasil dihapus.")

# Menampilkan seluruh data barang dalam bentuk tabel dengan traversal array
def tampilkan_semua_barang():
    if data_kosong():
        print("Data kosong. Belum ada barang yang tersimpan.")
        return

    # Cetak header tabel
    print("\n" + "=" * 88)
    print("                             DAFTAR SELURUH DATA BARANG")    
    print("=" * 88)
    print(
        f"{'No':<4}{'Nama Barang':<22}{'Kategori':<16}{'Harga':<12}"
        f"{'Stok':<8}{'Min Stok':<12}{'Hari Tdk Terjual':<14}"
    )
    print("-" * 88)

    # === TRAVERSAL SEKUENSIAL (TAMPILKAN SEMUA) ===
    # Mengunjungi setiap elemen array dari index 0 sampai jumlah_data-1
    # untuk menampilkan seluruh data barang ke layar. Kompleksitas: O(n)
    for i in range(jumlah_data):
        print(
            f"{i + 1:<4}{nama_barang[i]:<22}{kategori[i]:<16}{harga[i]:<12}"
            f"{stok[i]:<8}{batas_minimum_stok[i]:<12}{hari_tidak_terjual[i]:<14}"
        )

    # Cetak footer tabel dengan total data
    print("-" * 88)
    print(f"Total data: {jumlah_data} barang")

# Mencari data barang berdasarkan nama dan menampilkan detail lengkapnya
def cari_barang():
    if data_kosong():
        print("Data kosong. Belum ada barang yang bisa dicari.")
        return

    # Cari barang berdasarkan nama yang diinput user
    nama = input("Masukkan nama barang yang dicari: ").strip()
    index = cari_index(nama)  # Memanggil LINEAR SEARCH untuk mencari barang

    if index == -1:
        print("Barang tidak ditemukan.")
        return

    # Tampilkan detail barang yang ditemukan
    print("\nData barang ditemukan:")
    tampilkan_detail_barang(index)

# Mengubah salah satu field data barang yang dipilih user lalu menyimpan ke CSV
def ubah_barang():
    if data_kosong():
        print("Data kosong. Belum ada barang yang bisa diubah.")
        return

    # Cari barang yang ingin diubah berdasarkan nama
    nama = input("Masukkan nama barang yang akan diubah: ").strip()
    index = cari_index(nama)  # Memanggil LINEAR SEARCH untuk mencari barang

    if index == -1:
        print("Barang tidak ditemukan.")
        return

    # Tampilkan submenu pilihan field yang bisa diubah
    print("\nPilih data yang ingin diubah:")
    print("1. Nama barang")
    print("2. Kategori")
    print("3. Harga")
    print("4. Stok")
    print("5. Batas minimum stok")
    print("6. Hari tidak terjual")

    pilihan = input("Masukkan pilihan: ").strip()
    perubahan_berhasil = False

    # Proses perubahan sesuai pilihan user
    if pilihan == "1":
        # Ubah nama barang dengan validasi tidak kosong dan tidak duplikat
        while True:
            nama_baru = input("Masukkan nama barang baru: ").strip()
            if nama_baru == "":
                print("Nama barang tidak boleh kosong.")
            else:
                index_lain = cari_index(nama_baru)  # LINEAR SEARCH cek duplikat nama baru
                if index_lain != -1 and index_lain != index:
                    print("Nama barang baru sudah dipakai barang lain.")
                    return
                nama_barang[index] = nama_baru
                perubahan_berhasil = True
                break
    elif pilihan == "2":
        # Ubah kategori dengan validasi tidak kosong
        while True:
            kategori_baru = input("Masukkan kategori baru: ").strip()
            if kategori_baru == "":
                print("Kategori tidak boleh kosong.")
            else:
                kategori[index] = kategori_baru
                perubahan_berhasil = True
                break
    elif pilihan == "3":
        harga[index] = input_angka("Masukkan harga baru: ")
        perubahan_berhasil = True
    elif pilihan == "4":
        stok[index] = input_angka("Masukkan stok baru: ")
        perubahan_berhasil = True
    elif pilihan == "5":
        batas_minimum_stok[index] = input_angka("Masukkan batas minimum stok baru: ")
        perubahan_berhasil = True
    elif pilihan == "6":
        hari_tidak_terjual[index] = input_angka("Masukkan hari tidak terjual baru: ")
        perubahan_berhasil = True
    else:
        print("Pilihan tidak valid.")

    # Jika ada perubahan, sinkronkan ke file CSV
    if perubahan_berhasil:
        simpan_data_ke_csv()
        print("Data barang berhasil diubah dan CSV sudah diperbarui.")

# Menampilkan daftar barang yang stoknya <= batas minimum (perlu restock)
def cek_restock():
    if data_kosong():
        print("Data kosong. Belum ada barang untuk dicek.")
        return

    ditemukan = False

    # Cetak header tabel restock (dengan kolom selisih untuk melihat kekurangan stok)
    print("\nBarang yang perlu restock:")
    print("-" * 78)
    print(f"{'No':<4}{'Nama Barang':<22}{'Stok':<10}{'Batas Minimum':<16}{'Selisih':<10}{'Kategori':<14}")
    print("-" * 78)

    # === TRAVERSAL SEKUENSIAL DENGAN FILTER (CEK RESTOCK) ===
    # Mengunjungi setiap elemen array dari index 0 sampai jumlah_data-1,
    # lalu menyaring (filter) hanya barang yang stoknya <= batas minimum.
    # Kompleksitas: O(n) karena harus mengecek semua elemen.
    nomor = 1
    for i in range(jumlah_data):
        if stok[i] <= batas_minimum_stok[i]:
            ditemukan = True
            # Hitung selisih: berapa unit yang kurang dari batas minimum
            selisih = batas_minimum_stok[i] - stok[i]
            print(
                f"{nomor:<4}{nama_barang[i]:<22}{stok[i]:<10}"
                f"{batas_minimum_stok[i]:<16}{selisih:<10}{kategori[i]:<14}"
            )
            nomor += 1

    if not ditemukan:
        print("Tidak ada barang yang perlu direstock.")

    print("-" * 78)

# Menampilkan barang yang kurang laku (stok > 15 dan > 7 hari tidak terjual)
def cek_kurang_laku():
    if data_kosong():
        print("Data kosong. Belum ada barang untuk dicek.")
        return

    ditemukan = False

    # Cetak header tabel barang kurang laku
    print("\nBarang yang kurang laku:")
    print("-" * 74)
    print(f"{'No':<4}{'Nama Barang':<22}{'Stok':<10}{'Hari Tidak Terjual':<22}{'Kategori':<14}")
    print("-" * 74)

    # === TRAVERSAL SEKUENSIAL DENGAN FILTER (CEK KURANG LAKU) ===
    # Mengunjungi setiap elemen array dari index 0 sampai jumlah_data-1,
    # lalu menyaring (filter) hanya barang dengan stok > 15 DAN > 7 hari tidak terjual.
    # Kompleksitas: O(n) karena harus mengecek semua elemen.
    nomor = 1
    for i in range(jumlah_data):
        if stok[i] > 15 and hari_tidak_terjual[i] > 7:
            ditemukan = True
            print(
                f"{nomor:<4}{nama_barang[i]:<22}{stok[i]:<10}"
                f"{hari_tidak_terjual[i]:<22}{kategori[i]:<14}"
            )
            nomor += 1

    if not ditemukan:
        print("Tidak ada barang yang termasuk kurang laku.")

    print("-" * 74)

# Menampilkan menu utama program ke layar console
def tampilkan_menu():
    print("\n" + "=" * 48)
    print("      SISTEM PENCATATAN STOK JAJANAN TK")
    print("=" * 48)
    print("1. Tambah barang")
    print("2. Hapus barang")
    print("3. Tampilkan seluruh data barang")
    print("4. Cari data barang")
    print("5. Ubah data barang")
    print("6. Cek barang yang perlu restock")
    print("7. Cek barang yang kurang laku")
    print("8. Reload data dari CSV")
    print("9. Keluar")

# Fungsi utama: memuat data awal dari CSV lalu menjalankan loop menu interaktif
def main():
    # Muat data awal dari file CSV ke array
    load_data_dari_csv()
    print(f"Data awal berhasil dimuat dari {NAMA_FILE}.")

    # Loop utama: tampilkan menu dan proses pilihan user
    while True:
        tampilkan_menu()
        pilihan = input("Masukkan pilihan menu: ").strip()

        # Arahkan ke fungsi yang sesuai berdasarkan pilihan menu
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
            load_data_dari_csv()
            print("Data berhasil dimuat ulang dari CSV.")
        elif pilihan == "9":
            print("Program selesai. Sampai jumpa.")
            break
        else:
            print("Pilihan menu tidak valid. Silakan pilih 1 sampai 9.")

# Entry point: menjalankan fungsi main jika file ini dieksekusi langsung
if __name__ == "__main__":
    main()