# ==========================================
# PROGRAM PENCATATAN STOK JAJANAN DAN MINUMAN
# Struktur Data: Array Paralel
# ==========================================

KAPASITAS = 40

# Array paralel
nama_barang = [None] * KAPASITAS
kategori = [None] * KAPASITAS
harga = [0] * KAPASITAS
stok = [0] * KAPASITAS
batas_minimum_stok = [0] * KAPASITAS
hari_tidak_terjual = [0] * KAPASITAS

# Jumlah data yang sedang terisi
jumlah_data = 0


# ==========================================
# FUNGSI BANTU
# ==========================================

def cari_index(nama_dicari):
    """Mencari indeks barang berdasarkan nama barang."""
    global jumlah_data
    for i in range(jumlah_data):
        if nama_barang[i].lower() == nama_dicari.lower():
            return i
    return -1


def data_kosong():
    """Mengecek apakah data barang kosong."""
    return jumlah_data == 0


# ==========================================
# FUNGSI MENU
# ==========================================

def tambah_barang():
    """Menambahkan data barang baru ke array."""
    global jumlah_data

    if jumlah_data >= KAPASITAS:
        print("Data penuh, tidak bisa menambah barang baru.")
        return

    nama = input("Masukkan nama barang: ")

    if cari_index(nama) != -1:
        print("Barang sudah ada.")
        return

    kat = input("Masukkan kategori barang: ")
    hrg = int(input("Masukkan harga barang: "))
    stk = int(input("Masukkan jumlah stok: "))
    batas = int(input("Masukkan batas minimum stok: "))
    hari = int(input("Masukkan jumlah hari tidak terjual: "))

    nama_barang[jumlah_data] = nama
    kategori[jumlah_data] = kat
    harga[jumlah_data] = hrg
    stok[jumlah_data] = stk
    batas_minimum_stok[jumlah_data] = batas
    hari_tidak_terjual[jumlah_data] = hari

    jumlah_data += 1
    print("Barang berhasil ditambahkan.")


def hapus_barang():
    """Menghapus data barang berdasarkan nama, lalu menggeser elemen ke kiri."""
    global jumlah_data

    if data_kosong():
        print("Data barang masih kosong.")
        return

    nama = input("Masukkan nama barang yang akan dihapus: ")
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

    # Kosongkan data terakhir
    nama_barang[jumlah_data - 1] = None
    kategori[jumlah_data - 1] = None
    harga[jumlah_data - 1] = 0
    stok[jumlah_data - 1] = 0
    batas_minimum_stok[jumlah_data - 1] = 0
    hari_tidak_terjual[jumlah_data - 1] = 0

    jumlah_data -= 1
    print("Barang berhasil dihapus.")


def tampilkan_semua_barang():
    """Menampilkan seluruh data barang."""
    if data_kosong():
        print("Data barang masih kosong.")
        return

    print("\n=== DAFTAR BARANG ===")
    for i in range(jumlah_data):
        print(f"\nData ke-{i + 1}")
        print(f"Nama Barang          : {nama_barang[i]}")
        print(f"Kategori             : {kategori[i]}")
        print(f"Harga                : {harga[i]}")
        print(f"Stok                 : {stok[i]}")
        print(f"Batas Minimum Stok   : {batas_minimum_stok[i]}")
        print(f"Hari Tidak Terjual   : {hari_tidak_terjual[i]}")


def cari_barang():
    """Mencari dan menampilkan data barang tertentu."""
    if data_kosong():
        print("Data barang masih kosong.")
        return

    nama = input("Masukkan nama barang yang dicari: ")
    index = cari_index(nama)

    if index == -1:
        print("Barang tidak ditemukan.")
        return

    print("\n=== DATA BARANG DITEMUKAN ===")
    print(f"Nama Barang          : {nama_barang[index]}")
    print(f"Kategori             : {kategori[index]}")
    print(f"Harga                : {harga[index]}")
    print(f"Stok                 : {stok[index]}")
    print(f"Batas Minimum Stok   : {batas_minimum_stok[index]}")
    print(f"Hari Tidak Terjual   : {hari_tidak_terjual[index]}")


def ubah_barang():
    """Mengubah data barang tertentu."""
    if data_kosong():
        print("Data barang masih kosong.")
        return

    nama = input("Masukkan nama barang yang akan diubah: ")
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

    pilihan = input("Masukkan pilihan: ")

    if pilihan == "1":
        nama_baru = input("Masukkan nama barang baru: ")
        nama_barang[index] = nama_baru
    elif pilihan == "2":
        kategori_baru = input("Masukkan kategori baru: ")
        kategori[index] = kategori_baru
    elif pilihan == "3":
        harga_baru = int(input("Masukkan harga baru: "))
        harga[index] = harga_baru
    elif pilihan == "4":
        stok_baru = int(input("Masukkan stok baru: "))
        stok[index] = stok_baru
    elif pilihan == "5":
        batas_baru = int(input("Masukkan batas minimum stok baru: "))
        batas_minimum_stok[index] = batas_baru
    elif pilihan == "6":
        hari_baru = int(input("Masukkan jumlah hari tidak terjual baru: "))
        hari_tidak_terjual[index] = hari_baru
    else:
        print("Pilihan tidak valid.")
        return

    print("Data barang berhasil diubah.")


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
            print(f"- {nama_barang[i]} | Stok: {stok[i]} | Batas Minimum: {batas_minimum_stok[i]}")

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


def tampilkan_menu():
    """Menampilkan menu utama program."""
    print("\n===== MENU PROGRAM =====")
    print("1. Tambah barang")
    print("2. Hapus barang")
    print("3. Tampilkan seluruh data barang")
    print("4. Cari data barang")
    print("5. Ubah data barang")
    print("6. Cek barang yang perlu restock")
    print("7. Cek barang yang kurang laku")
    print("8. Keluar")


# ==========================================
# PROGRAM UTAMA
# ==========================================

def main():
    while True:
        tampilkan_menu()
        pilihan = input("Masukkan pilihan menu: ")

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
            print("Program selesai.")
            break
        else:
            print("Pilihan tidak valid.")


main()