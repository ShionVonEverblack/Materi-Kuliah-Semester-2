import csv
import os

KAPASITAS = 40
NAMA_FILE = "barang jualan TK.csv"

# Array paralel
nama_barang = [None] * KAPASITAS
kategori = [None] * KAPASITAS
harga = [0] * KAPASITAS
stok = [0] * KAPASITAS
batas_minimum_stok = [0] * KAPASITAS
hari_tidak_terjual = [0] * KAPASITAS

jumlah_data = 0


# ==========================================
# FUNGSI FILE CSV
# ==========================================

def buat_file_jika_belum_ada():
    """Membuat file CSV jika belum ada."""
    if not os.path.exists(NAMA_FILE):
        with open(NAMA_FILE, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow([
                "nama_barang",
                "kategori",
                "harga",
                "stok",
                "batas_minimum_stok",
                "hari_tidak_terjual"
            ])


def load_data_dari_csv():
    """Membaca data dari file CSV ke array paralel."""
    global jumlah_data

    buat_file_jika_belum_ada()
    jumlah_data = 0

    with open(NAMA_FILE, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if jumlah_data >= KAPASITAS:
                print("Peringatan: kapasitas array penuh, sebagian data CSV tidak dimuat.")
                break

            nama_barang[jumlah_data] = row["nama_barang"]
            kategori[jumlah_data] = row["kategori"]
            harga[jumlah_data] = int(row["harga"])
            stok[jumlah_data] = int(row["stok"])
            batas_minimum_stok[jumlah_data] = int(row["batas_minimum_stok"])
            hari_tidak_terjual[jumlah_data] = int(row["hari_tidak_terjual"])

            jumlah_data += 1


def simpan_data_ke_csv():
    """Menyimpan seluruh data dari array paralel ke file CSV."""
    with open(NAMA_FILE, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow([
            "nama_barang",
            "kategori",
            "harga",
            "stok",
            "batas_minimum_stok",
            "hari_tidak_terjual"
        ])

        for i in range(jumlah_data):
            writer.writerow([
                nama_barang[i],
                kategori[i],
                harga[i],
                stok[i],
                batas_minimum_stok[i],
                hari_tidak_terjual[i]
            ])


# ==========================================
# FUNGSI BANTU
# ==========================================

def cari_index(nama_dicari):
    """Mencari indeks barang berdasarkan nama."""
    for i in range(jumlah_data):
        if nama_barang[i].lower() == nama_dicari.lower():
            return i
    return -1


def data_kosong():
    """Mengecek apakah data kosong."""
    return jumlah_data == 0


def input_angka(prompt):
    """Input angka dengan validasi sederhana."""
    while True:
        try:
            nilai = int(input(prompt))
            return nilai
        except ValueError:
            print("Input harus berupa angka.")


# ==========================================
# OPERASI ARRAY
# ==========================================

def tambah_barang():
    """Menambahkan barang ke array lalu menyimpan ke CSV."""
    global jumlah_data

    if jumlah_data >= KAPASITAS:
        print("Data penuh, tidak bisa menambah barang.")
        return

    nama = input("Masukkan nama barang: ").strip()

    if cari_index(nama) != -1:
        print("Barang sudah ada.")
        return

    kat = input("Masukkan kategori barang: ").strip()
    hrg = input_angka("Masukkan harga barang: ")
    stk = input_angka("Masukkan jumlah stok: ")
    batas = input_angka("Masukkan batas minimum stok: ")
    hari = input_angka("Masukkan jumlah hari tidak terjual: ")

    nama_barang[jumlah_data] = nama
    kategori[jumlah_data] = kat
    harga[jumlah_data] = hrg
    stok[jumlah_data] = stk
    batas_minimum_stok[jumlah_data] = batas
    hari_tidak_terjual[jumlah_data] = hari

    jumlah_data += 1
    simpan_data_ke_csv()
    print("Barang berhasil ditambahkan dan disimpan ke dataset.")


def hapus_barang():
    """Menghapus barang dari array lalu menyimpan ke CSV."""
    global jumlah_data

    if data_kosong():
        print("Data barang masih kosong.")
        return

    nama = input("Masukkan nama barang yang akan dihapus: ").strip()
    index = cari_index(nama)

    if index == -1:
        print("Barang tidak ditemukan.")
        return

    for i in range(index, jumlah_data - 1):
        nama_barang[i] = nama_barang[i + 1]
        kategori[i] = kategori[i + 1]
        harga[i] = harga[i + 1]
        stok[i] = stok[i + 1]
        batas_minimum_stok[i] = batas_minimum_stok[i + 1]
        hari_tidak_terjual[i] = hari_tidak_terjual[i + 1]

    nama_barang[jumlah_data - 1] = None
    kategori[jumlah_data - 1] = None
    harga[jumlah_data - 1] = 0
    stok[jumlah_data - 1] = 0
    batas_minimum_stok[jumlah_data - 1] = 0
    hari_tidak_terjual[jumlah_data - 1] = 0

    jumlah_data -= 1
    simpan_data_ke_csv()
    print("Barang berhasil dihapus dan dataset diperbarui.")


def tampilkan_semua_barang():
    """Menampilkan semua data barang."""
    if data_kosong():
        print("Data barang masih kosong.")
        return

    print("\n=== DAFTAR BARANG ===")
    for i in range(jumlah_data):
        print(f"\nData ke-{i + 1}")
        print(f"Nama Barang         : {nama_barang[i]}")
        print(f"Kategori            : {kategori[i]}")
        print(f"Harga               : {harga[i]}")
        print(f"Stok                : {stok[i]}")
        print(f"Batas Minimum Stok  : {batas_minimum_stok[i]}")
        print(f"Hari Tidak Terjual  : {hari_tidak_terjual[i]}")


def cari_barang():
    """Mencari barang berdasarkan nama."""
    if data_kosong():
        print("Data barang masih kosong.")
        return

    nama = input("Masukkan nama barang yang dicari: ").strip()
    index = cari_index(nama)

    if index == -1:
        print("Barang tidak ditemukan.")
        return

    print("\n=== DATA BARANG DITEMUKAN ===")
    print(f"Nama Barang         : {nama_barang[index]}")
    print(f"Kategori            : {kategori[index]}")
    print(f"Harga               : {harga[index]}")
    print(f"Stok                : {stok[index]}")
    print(f"Batas Minimum Stok  : {batas_minimum_stok[index]}")
    print(f"Hari Tidak Terjual  : {hari_tidak_terjual[index]}")


def ubah_barang():
    """Mengubah data barang lalu menyimpan ke CSV."""
    if data_kosong():
        print("Data barang masih kosong.")
        return

    nama = input("Masukkan nama barang yang akan diubah: ").strip()
    index = cari_index(nama)

    if index == -1:
        print("Barang tidak ditemukan.")
        return

    print("\nPilih data yang ingin diubah:")
    print("1. Nama barang")
    print("2. Kategori")
    print("3. Harga")
    print("4. Stok")
    print("5. Batas minimum stok")
    print("6. Hari tidak terjual")

    pilihan = input("Masukkan pilihan: ").strip()

    if pilihan == "1":
        nama_baru = input("Masukkan nama barang baru: ").strip()
        if cari_index(nama_baru) != -1 and nama_baru.lower() != nama_barang[index].lower():
            print("Nama barang baru sudah dipakai barang lain.")
            return
        nama_barang[index] = nama_baru

    elif pilihan == "2":
        kategori[index] = input("Masukkan kategori baru: ").strip()

    elif pilihan == "3":
        harga[index] = input_angka("Masukkan harga baru: ")

    elif pilihan == "4":
        stok[index] = input_angka("Masukkan stok baru: ")

    elif pilihan == "5":
        batas_minimum_stok[index] = input_angka("Masukkan batas minimum stok baru: ")

    elif pilihan == "6":
        hari_tidak_terjual[index] = input_angka("Masukkan jumlah hari tidak terjual baru: ")

    else:
        print("Pilihan tidak valid.")
        return

    simpan_data_ke_csv()
    print("Data barang berhasil diubah dan dataset ikut diperbarui.")


def cek_restock():
    """Menampilkan barang yang perlu direstock."""
    if data_kosong():
        print("Data barang masih kosong.")
        return

    ditemukan = False
    print("\n=== BARANG YANG PERLU DIRESTOCK ===")
    for i in range(jumlah_data):
        if stok[i] <= batas_minimum_stok[i]:
            ditemukan = True
            print(f"- {nama_barang[i]} | Stok: {stok[i]} | Batas minimum: {batas_minimum_stok[i]}")

    if not ditemukan:
        print("Tidak ada barang yang perlu direstock.")


def cek_kurang_laku():
    """Menampilkan barang yang kurang laku."""
    if data_kosong():
        print("Data barang masih kosong.")
        return

    ditemukan = False
    print("\n=== BARANG YANG KURANG LAKU ===")
    for i in range(jumlah_data):
        if stok[i] > 15 and hari_tidak_terjual[i] > 7:
            ditemukan = True
            print(f"- {nama_barang[i]} | Stok: {stok[i]} | Hari tidak terjual: {hari_tidak_terjual[i]}")

    if not ditemukan:
        print("Tidak ada barang yang tergolong kurang laku.")


# ==========================================
# MENU
# ==========================================

def tampilkan_menu():
    print("\n===== MENU PROGRAM =====")
    print("1. Tambah barang")
    print("2. Hapus barang")
    print("3. Tampilkan seluruh data barang")
    print("4. Cari data barang")
    print("5. Ubah data barang")
    print("6. Cek barang yang perlu restock")
    print("7. Cek barang yang kurang laku")
    print("8. Reload data dari CSV")
    print("9. Keluar")


def main():
    load_data_dari_csv()
    print("Data berhasil dimuat dari dataset CSV.")

    while True:
        tampilkan_menu()
        pilihan = input("Masukkan pilihan menu: ").strip()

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
            print("Program selesai.")
            break
        else:
            print("Pilihan tidak valid.")


main()