# ============================================================
# Program Pencatatan Stok Jajanan & Minuman - Penjual TK
# Struktur Data Utama: Array Paralel
# Penyimpanan Eksternal: CSV (barang.csv)
# ============================================================

import csv
import os

# ============================================================
# STRUKTUR DATA UTAMA: ARRAY PARALEL
# Setiap indeks ke-i pada semua array mewakili barang yang sama
# ============================================================
KAPASITAS = 40

nama_barang         = [None] * KAPASITAS
kategori            = [None] * KAPASITAS
harga               = [0]    * KAPASITAS
stok                = [0]    * KAPASITAS
batas_minimum_stok  = [0]    * KAPASITAS
hari_tidak_terjual  = [0]    * KAPASITAS

jumlah_data = 0  # jumlah elemen valid saat ini

# Nama file CSV (penyimpanan eksternal)
NAMA_FILE_CSV = "barang.csv"


# ============================================================
# FUNGSI UTILITAS FILE CSV
# ============================================================

def buat_file_jika_belum_ada():
    """Membuat file CSV baru dengan header jika file belum ada."""
    if not os.path.exists(NAMA_FILE_CSV):
        with open(NAMA_FILE_CSV, mode="w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([
                "nama_barang", "kategori", "harga",
                "stok", "batas_minimum_stok", "hari_tidak_terjual"
            ])
        print(f"[INFO] File '{NAMA_FILE_CSV}' berhasil dibuat.")


def load_data_dari_csv():
    """
    Membaca isi file CSV ke array paralel.
    Dipanggil saat program pertama kali dijalankan
    dan saat menu 'Reload data dari CSV' dipilih.
    """
    global jumlah_data

    # Reset seluruh array
    for i in range(KAPASITAS):
        nama_barang[i]        = None
        kategori[i]           = None
        harga[i]              = 0
        stok[i]               = 0
        batas_minimum_stok[i] = 0
        hari_tidak_terjual[i] = 0
    jumlah_data = 0

    # Baca file CSV
    if not os.path.exists(NAMA_FILE_CSV):
        return

    with open(NAMA_FILE_CSV, mode="r", newline="") as f:
        reader = csv.reader(f)
        header = next(reader, None)  # lewati header

        if header is None:
            return

        for baris in reader:
            if len(baris) < 6:
                continue  # lewati baris tidak valid

            if jumlah_data >= KAPASITAS:
                print("[PERINGATAN] Kapasitas array penuh saat load CSV. "
                      "Data selebihnya diabaikan.")
                break

            nama_barang[jumlah_data]        = baris[0]
            kategori[jumlah_data]           = baris[1]
            harga[jumlah_data]              = int(baris[2])
            stok[jumlah_data]               = int(baris[3])
            batas_minimum_stok[jumlah_data] = int(baris[4])
            hari_tidak_terjual[jumlah_data] = int(baris[5])
            jumlah_data += 1


def simpan_data_ke_csv():
    """
    Menyimpan ulang SELURUH isi array paralel ke file CSV.
    Dipanggil setiap kali ada operasi tambah, ubah, atau hapus.
    """
    with open(NAMA_FILE_CSV, mode="w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([
            "nama_barang", "kategori", "harga",
            "stok", "batas_minimum_stok", "hari_tidak_terjual"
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


# ============================================================
# FUNGSI UTILITAS UMUM
# ============================================================

def cari_index(nama_dicari):
    """
    Mencari indeks barang berdasarkan nama (case-insensitive).
    Mengembalikan indeks jika ditemukan, atau -1 jika tidak.
    """
    for i in range(jumlah_data):
        if nama_barang[i].lower() == nama_dicari.lower():
            return i
    return -1


def data_kosong():
    """Mengecek apakah data barang kosong."""
    return jumlah_data == 0


def input_angka(prompt):
    """
    Meminta input integer dari pengguna dengan validasi.
    Akan terus meminta ulang jika input bukan bilangan bulat.
    """
    while True:
        nilai = input(prompt)
        try:
            return int(nilai)
        except ValueError:
            print("[ERROR] Input harus berupa bilangan bulat. Silakan coba lagi.")


# ============================================================
# FUNGSI MENU UTAMA
# ============================================================

def tambah_barang():
    """Menu 1: Menambah barang baru ke array paralel dan CSV."""
    global jumlah_data

    # Cek kapasitas
    if jumlah_data >= KAPASITAS:
        print("\n[GAGAL] Array penuh! Tidak bisa menambah barang baru.")
        print(f"        Kapasitas maksimal: {KAPASITAS}")
        return

    print("\n=== TAMBAH BARANG BARU ===")

    # Input nama barang (harus unik)
    nama = input("Nama barang  : ").strip()
    if nama == "":
        print("[GAGAL] Nama barang tidak boleh kosong.")
        return
    if cari_index(nama) != -1:
        print(f"[GAGAL] Barang '{nama}' sudah ada di daftar.")
        return

    # Input data lainnya
    kat    = input("Kategori     : ").strip()
    hrg    = input_angka("Harga        : ")
    stk    = input_angka("Stok         : ")
    bts    = input_angka("Batas min stok: ")
    hari   = input_angka("Hari tidak terjual: ")

    # Simpan ke array paralel di indeks jumlah_data
    nama_barang[jumlah_data]        = nama
    kategori[jumlah_data]           = kat
    harga[jumlah_data]              = hrg
    stok[jumlah_data]               = stk
    batas_minimum_stok[jumlah_data] = bts
    hari_tidak_terjual[jumlah_data] = hari

    jumlah_data += 1

    # Simpan ke CSV
    simpan_data_ke_csv()

    print(f"\n[SUKSES] Barang '{nama}' berhasil ditambahkan.")
    print(f"         Jumlah data sekarang: {jumlah_data}")


def hapus_barang():
    """Menu 2: Menghapus barang dengan shifting manual ke kiri."""
    global jumlah_data

    if data_kosong():
        print("\n[INFO] Data barang masih kosong. Tidak ada yang bisa dihapus.")
        return

    print("\n=== HAPUS BARANG ===")
    nama = input("Masukkan nama barang yang ingin dihapus: ").strip()

    idx = cari_index(nama)
    if idx == -1:
        print(f"[GAGAL] Barang '{nama}' tidak ditemukan.")
        return

    nama_terhapus = nama_barang[idx]

    # Shifting manual ke kiri mulai dari indeks yang dihapus
    for i in range(idx, jumlah_data - 1):
        nama_barang[i]        = nama_barang[i + 1]
        kategori[i]           = kategori[i + 1]
        harga[i]              = harga[i + 1]
        stok[i]               = stok[i + 1]
        batas_minimum_stok[i] = batas_minimum_stok[i + 1]
        hari_tidak_terjual[i] = hari_tidak_terjual[i + 1]

    # Kosongkan slot terakhir
    last = jumlah_data - 1
    nama_barang[last]        = None
    kategori[last]           = None
    harga[last]              = 0
    stok[last]               = 0
    batas_minimum_stok[last] = 0
    hari_tidak_terjual[last] = 0

    jumlah_data -= 1

    # Simpan ke CSV
    simpan_data_ke_csv()

    print(f"\n[SUKSES] Barang '{nama_terhapus}' berhasil dihapus.")
    print(f"         Jumlah data sekarang: {jumlah_data}")


def tampilkan_semua_barang():
    """Menu 3: Menampilkan seluruh data barang dalam format tabel."""
    if data_kosong():
        print("\n[INFO] Data barang masih kosong.")
        return

    print("\n" + "=" * 105)
    print(" DAFTAR SELURUH BARANG ".center(105, "="))
    print("=" * 105)
    print(f"{'No':<4} {'Nama Barang':<20} {'Kategori':<15} {'Harga':<10} "
          f"{'Stok':<6} {'Min Stok':<10} {'Hari Tdk Terjual':<17}")
    print("-" * 105)

    for i in range(jumlah_data):
        print(f"{i+1:<4} {nama_barang[i]:<20} {kategori[i]:<15} "
              f"{harga[i]:<10} {stok[i]:<6} {batas_minimum_stok[i]:<10} "
              f"{hari_tidak_terjual[i]:<17}")

    print("-" * 105)
    print(f"Total data: {jumlah_data}")
    print("=" * 105)


def cari_barang():
    """Menu 4: Mencari dan menampilkan detail barang berdasarkan nama."""
    if data_kosong():
        print("\n[INFO] Data barang masih kosong.")
        return

    print("\n=== CARI DATA BARANG ===")
    nama = input("Masukkan nama barang yang dicari: ").strip()

    idx = cari_index(nama)
    if idx == -1:
        print(f"[GAGAL] Barang '{nama}' tidak ditemukan.")
        return

    print("\n--- Detail Barang ---")
    print(f"  Nama Barang       : {nama_barang[idx]}")
    print(f"  Kategori          : {kategori[idx]}")
    print(f"  Harga             : {harga[idx]}")
    print(f"  Stok              : {stok[idx]}")
    print(f"  Batas Minimum Stok: {batas_minimum_stok[idx]}")
    print(f"  Hari Tidak Terjual: {hari_tidak_terjual[idx]}")
    print("---------------------")


def ubah_barang():
    """Menu 5: Mengubah data barang berdasarkan field yang dipilih."""
    if data_kosong():
        print("\n[INFO] Data barang masih kosong.")
        return

    print("\n=== UBAH DATA BARANG ===")
    nama = input("Masukkan nama barang yang ingin diubah: ").strip()

    idx = cari_index(nama)
    if idx == -1:
        print(f"[GAGAL] Barang '{nama}' tidak ditemukan.")
        return

    # Tampilkan data saat ini
    print(f"\n  Data saat ini:")
    print(f"  1. Nama Barang       : {nama_barang[idx]}")
    print(f"  2. Kategori          : {kategori[idx]}")
    print(f"  3. Harga             : {harga[idx]}")
    print(f"  4. Stok              : {stok[idx]}")
    print(f"  5. Batas Minimum Stok: {batas_minimum_stok[idx]}")
    print(f"  6. Hari Tidak Terjual: {hari_tidak_terjual[idx]}")

    print("\n  Pilih field yang ingin diubah:")
    print("  1. Nama Barang")
    print("  2. Kategori")
    print("  3. Harga")
    print("  4. Stok")
    print("  5. Batas Minimum Stok")
    print("  6. Hari Tidak Terjual")

    pilihan = input("\n  Pilihan (1-6): ").strip()

    if pilihan == "1":
        nama_baru = input("  Nama baru: ").strip()
        if nama_baru == "":
            print("  [GAGAL] Nama barang tidak boleh kosong.")
            return
        # Cek keunikan nama baru (case-insensitive)
        idx_cek = cari_index(nama_baru)
        if idx_cek != -1 and idx_cek != idx:
            print(f"  [GAGAL] Nama '{nama_baru}' sudah digunakan barang lain.")
            return
        nama_barang[idx] = nama_baru
        print(f"  [SUKSES] Nama barang diubah menjadi '{nama_baru}'.")

    elif pilihan == "2":
        kat_baru = input("  Kategori baru: ").strip()
        kategori[idx] = kat_baru
        print(f"  [SUKSES] Kategori diubah menjadi '{kat_baru}'.")

    elif pilihan == "3":
        hrg_baru = input_angka("  Harga baru: ")
        harga[idx] = hrg_baru
        print(f"  [SUKSES] Harga diubah menjadi {hrg_baru}.")

    elif pilihan == "4":
        stk_baru = input_angka("  Stok baru: ")
        stok[idx] = stk_baru
        print(f"  [SUKSES] Stok diubah menjadi {stk_baru}.")

    elif pilihan == "5":
        bts_baru = input_angka("  Batas minimum stok baru: ")
        batas_minimum_stok[idx] = bts_baru
        print(f"  [SUKSES] Batas minimum stok diubah menjadi {bts_baru}.")

    elif pilihan == "6":
        hari_baru = input_angka("  Hari tidak terjual baru: ")
        hari_tidak_terjual[idx] = hari_baru
        print(f"  [SUKSES] Hari tidak terjual diubah menjadi {hari_baru}.")

    else:
        print("  [GAGAL] Pilihan tidak valid.")
        return

    # Simpan perubahan ke CSV
    simpan_data_ke_csv()


def cek_restock():
    """Menu 6: Menampilkan barang yang stok-nya <= batas minimum stok."""
    if data_kosong():
        print("\n[INFO] Data barang masih kosong.")
        return

    print("\n" + "=" * 80)
    print(" BARANG YANG PERLU DIRESTOCK ".center(80, "="))
    print("=" * 80)
    print(f"{'No':<4} {'Nama Barang':<20} {'Stok':<6} {'Min Stok':<10} {'Selisih':<8}")
    print("-" * 80)

    nomor = 0
    for i in range(jumlah_data):
        if stok[i] <= batas_minimum_stok[i]:
            nomor += 1
            selisih = batas_minimum_stok[i] - stok[i]
            print(f"{nomor:<4} {nama_barang[i]:<20} {stok[i]:<6} "
                  f"{batas_minimum_stok[i]:<10} {selisih:<8}")

    if nomor == 0:
        print("  Tidak ada barang yang perlu direstock saat ini.")
    else:
        print("-" * 80)
        print(f"Total barang perlu restock: {nomor}")

    print("=" * 80)


def cek_kurang_laku():
    """
    Menu 7: Menampilkan barang yang kurang laku.
    Kriteria: stok > 15 DAN hari_tidak_terjual > 7
    """
    if data_kosong():
        print("\n[INFO] Data barang masih kosong.")
        return

    print("\n" + "=" * 80)
    print(" BARANG YANG KURANG LAKU ".center(80, "="))
    print("=" * 80)
    print(f"{'No':<4} {'Nama Barang':<20} {'Stok':<6} {'Hari Tdk Terjual':<17}")
    print("-" * 80)

    nomor = 0
    for i in range(jumlah_data):
        if stok[i] > 15 and hari_tidak_terjual[i] > 7:
            nomor += 1
            print(f"{nomor:<4} {nama_barang[i]:<20} {stok[i]:<6} "
                  f"{hari_tidak_terjual[i]:<17}")

    if nomor == 0:
        print("  Tidak ada barang yang terdeteksi kurang laku.")
    else:
        print("-" * 80)
        print(f"Total barang kurang laku: {nomor}")

    print("=" * 80)


# ============================================================
# FUNGSI MENU & MAIN
# ============================================================

def tampilkan_menu():
    """Menampilkan menu utama program."""
    print("\n" + "=" * 50)
    print(" SISTEM PENCATATAN STOK JAJANAN TK ".center(50, "="))
    print("=" * 50)
    print("  1. Tambah barang")
    print("  2. Hapus barang")
    print("  3. Tampilkan seluruh data barang")
    print("  4. Cari data barang")
    print("  5. Ubah data barang")
    print("  6. Cek barang yang perlu restock")
    print("  7. Cek barang yang kurang laku")
    print("  8. Reload data dari CSV")
    print("  9. Keluar")
    print("=" * 50)


def main():
    """Fungsi utama program."""
    # Pastikan file CSV ada
    buat_file_jika_belum_ada()

    # Load data awal dari CSV ke array paralel
    load_data_dari_csv()
    print(f"[INFO] Data berhasil di-load dari '{NAMA_FILE_CSV}'. "
          f"Jumlah data: {jumlah_data}")

    while True:
        tampilkan_menu()
        pilihan = input("\nPilih menu (1-9): ").strip()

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
            print(f"\n[SUKSES] Data berhasil di-reload dari '{NAMA_FILE_CSV}'. "
                  f"Jumlah data: {jumlah_data}")
        elif pilihan == "9":
            print("\nTerima kasih! Program selesai.")
            break
        else:
            print("\n[ERROR] Pilihan tidak valid. Silakan masukkan angka 1-9.")


if __name__ == "__main__":
    main()
