# menentukan jumlah maksimal barang yang bisa disimpan.
KAPASITAS = 40

# Setiap array menyimpan satu atribut barang, dan elemen pada indeks yang
# sama di semua array merepresentasikan satu barang yang sama.
nama_barang         = [None] * KAPASITAS
kategori            = [None] * KAPASITAS
harga               = [0]    * KAPASITAS
stok                = [0]    * KAPASITAS
batas_minimum_stok  = [0]    * KAPASITAS
hari_tidak_terjual  = [0]    * KAPASITAS

# melacak berapa banyak barang yang sudah terisi di array.
jumlah_data = 0

# Fungsi untuk menampilkan daftar menu
# Dipanggil setiap iterasi di loop utama agar pengguna tahu opsi apa saja
# yang tersedia dalam program.
def tampilkan_menu():
    print("\nSISTEM PENCATATAN STOK BARANG")
    print("Jajanan & Minuman Sekolah")
    print("1. Tambah barang")
    print("2. Hapus barang")
    print("3. Tampilkan seluruh data barang")
    print("4. Cari data barang")
    print("5. Ubah data barang")
    print("6. Cek barang yang perlu restock")
    print("7. Cek barang yang kurang laku")
    print("8. Keluar")

# Fungsi pencarian (linear search) untuk menemukan indeks suatu barang
# berdasarkan namanya. Digunakan hampir di semua operasi (hapus, cari,
# ubah) untuk menemukan posisi barang di dalam array paralel.
# Mengembalikan indeks jika ketemu, atau -1 jika tidak ditemukan.
def cari_index(nama_dicari):
    global jumlah_data
    for i in range(jumlah_data):
        if nama_barang[i].lower() == nama_dicari.lower():
            return i
    return -1

# Fungsi untuk mengecek apakah array paralel sedang kosong (tidak ada data).
# Dipakai sebagai pengecekan awal di fungsi hapus, tampil, cari, ubah, dll.
# agar tidak memproses data yang belum ada.
def data_kosong():
    return jumlah_data == 0


# Fungsi validasi input angka dari pengguna.
# Memastikan input berupa bilangan bulat (integer) dan tidak negatif.
# Akan terus meminta ulang input jika pengguna memasukkan huruf atau
# angka negatif, sehingga program tidak error karena input yang salah.
def input_angka_nonnegatif(pesan):
    while True:
        masukan = input(pesan)
        try:
            nilai = int(masukan)
            if nilai < 0:
                print("  Angka tidak boleh negatif. Silakan coba lagi.")
            else:
                return nilai
        except ValueError:
            print("  Input harus berupa angka bulat. Silakan coba lagi.")

# Fungsi untuk menambahkan barang baru ke dalam array paralel.
# Meminta semua data barang dari pengguna (nama, kategori, harga, stok, dll),
# lalu menyimpannya di posisi kosong berikutnya (indeks jumlah_data).
# Dilengkapi validasi: nama tidak boleh kosong, tidak boleh duplikat,
# dan array tidak boleh sudah penuh.
def tambah_barang():
    global jumlah_data

    # Cek apakah array sudah penuh
    if jumlah_data >= KAPASITAS:
        print("\n  Data sudah penuh! Tidak bisa menambah barang baru.")
        return

    print("\nTambah Barang Baru")

    # Input nama barang (tidak boleh kosong dan tidak boleh duplikat)
    while True:
        nama = input("  Nama barang        : ").strip()
        if nama == "":
            print("  Nama barang tidak boleh kosong.")
        elif cari_index(nama) != -1:
            print("  Barang dengan nama tersebut sudah ada.")
        else:
            break

    # Input kategori (tidak boleh kosong)
    while True:
        kat = input("  Kategori           : ").strip()
        if kat == "":
            print(" Kategori tidak boleh kosong.")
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

    print(f"\n  Barang \"{nama}\" berhasil ditambahkan!")


# Fungsi untuk menghapus data barang dari array paralel berdasarkan nama.
# Proses penghapusan dilakukan dengan cara menggeser (shift) semua elemen
# setelah indeks yang dihapus ke kiri satu posisi, kemudian mengosongkan
# elemen terakhir. Dilengkapi konfirmasi sebelum menghapus.
def hapus_barang():
    global jumlah_data

    if data_kosong():
        print("\n  Belum ada data barang.")
        return

    print("\n Hapus Barang ")
    nama = input("  Masukkan nama barang yang ingin dihapus: ").strip()
    idx = cari_index(nama)

    if idx == -1:
        print(f"  Barang \"{nama}\" tidak ditemukan.")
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

    print(f"\n  Barang \"{nama_terhapus}\" berhasil dihapus!")

# Fungsi untuk menampilkan (traversal) seluruh data barang yang tersimpan
# di array paralel dalam bentuk tabel yang rapi dan mudah dibaca.
# Menampilkan nomor urut, nama, kategori, harga, stok, batas minimum stok,
# dan jumlah hari tidak terjual untuk setiap barang.
def tampilkan_semua_barang():
    if data_kosong():
        print("\n Belum ada data barang.")
        return

    print("\n DAFTAR SELURUH BARANG ")
    print("-" * 95) # Untuk membuat tabel biar rapi
    print(f"{'No':>3} | {'Nama Barang':<20} | {'Kategori':<12} | {'Harga':>10} | "
          f"{'Stok':>5} | {'Min Stok':>8} | {'Hari Tdk Jual':>14}")
    print("-" * 95) # Untuk membuat tabel biar rapi

    for i in range(jumlah_data):
        print(f"{i + 1:>3} | {nama_barang[i]:<20} | {kategori[i]:<12} | "
              f"Rp{harga[i]:>8,} | {stok[i]:>5} | {batas_minimum_stok[i]:>8} | "
              f"{hari_tidak_terjual[i]:>14}")

    print("-" * 95)
    print(f"  Total: {jumlah_data} barang")

# Fungsi untuk mencari satu barang berdasarkan nama menggunakan linear search.
# Jika barang ditemukan, seluruh detail/atribut barang tersebut akan
# ditampilkan ke layar. Berguna untuk melihat informasi lengkap suatu barang
# tanpa harus menampilkan semua data.
def cari_barang():
    if data_kosong():
        print("\n  Belum ada data barang.")
        return

    print("\n--- Cari Barang ---")
    nama = input("  Masukkan nama barang yang dicari: ").strip()
    idx = cari_index(nama)

    if idx == -1:
        print(f"  Barang \"{nama}\" tidak ditemukan.")
        return

    # Tampilkan detail barang yang ditemukan
    print(f"\n  Barang ditemukan pada posisi ke-{idx + 1}:")
    print(f"  {'Nama Barang':<20} : {nama_barang[idx]}")
    print(f"  {'Kategori':<20} : {kategori[idx]}")
    print(f"  {'Harga':<20} : Rp{harga[idx]:,}")
    print(f"  {'Stok':<20} : {stok[idx]}")
    print(f"  {'Batas Minimum Stok':<20} : {batas_minimum_stok[idx]}")
    print(f"  {'Hari Tidak Terjual':<20} : {hari_tidak_terjual[idx]}")


# Fungsi untuk mengubah/memperbarui salah satu atribut dari barang tertentu.
# Pengguna memilih barang berdasarkan nama, lalu memilih atribut mana yang
# ingin diubah melalui sub-menu (nama, kategori, harga, stok, batas minimum,
# atau hari tidak terjual). Dilengkapi validasi untuk setiap jenis atribut.
def ubah_barang():
    """
    Mengubah salah satu atribut barang yang dipilih user.
    Pilihan atribut ditampilkan melalui sub-menu.
    """
    global jumlah_data

    if data_kosong():
        print("\n  Belum ada data barang.")
        return

    print("\n Ubah Data Barang ---")
    nama = input("  Masukkan nama barang yang ingin diubah: ").strip()
    idx = cari_index(nama)

    if idx == -1:
        print(f"  Barang \"{nama}\" tidak ditemukan.")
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
                print("  Nama barang tidak boleh kosong.")
            else:
                # Cek duplikat (abaikan diri sendiri)
                idx_duplikat = cari_index(nama_baru)
                if idx_duplikat != -1 and idx_duplikat != idx:
                    print("  Nama tersebut sudah digunakan oleh barang lain.")
                else:
                    nama_barang[idx] = nama_baru
                    print(f"  Nama barang berhasil diubah menjadi \"{nama_baru}\".")
                    break

    elif pilihan == "2":
        while True:
            kat_baru = input("  Kategori baru: ").strip()
            if kat_baru == "":
                print("  Kategori tidak boleh kosong.")
            else:
                kategori[idx] = kat_baru
                print(f"  Kategori berhasil diubah menjadi \"{kat_baru}\".")
                break

    elif pilihan == "3":
        harga_baru = input_angka_nonnegatif("  Harga baru (Rp): ")
        harga[idx] = harga_baru
        print(f"  Harga berhasil diubah menjadi Rp{harga_baru:,}.")

    elif pilihan == "4":
        stok_baru = input_angka_nonnegatif("  Stok baru: ")
        stok[idx] = stok_baru
        print(f"  Stok berhasil diubah menjadi {stok_baru}.")

    elif pilihan == "5":
        bts_baru = input_angka_nonnegatif("  Batas minimum stok baru: ")
        batas_minimum_stok[idx] = bts_baru
        print(f"  Batas minimum stok berhasil diubah menjadi {bts_baru}.")

    elif pilihan == "6":
        hari_baru = input_angka_nonnegatif("  Hari tidak terjual baru: ")
        hari_tidak_terjual[idx] = hari_baru
        print(f"  Hari tidak terjual berhasil diubah menjadi {hari_baru}.")

    else:
        print("  Pilihan tidak valid.")


# Fungsi untuk memeriksa dan menampilkan barang-barang yang perlu direstock.
# Barang dianggap perlu restock jika stoknya kurang dari atau sama dengan
# batas minimum stok yang telah ditentukan (stok <= batas_minimum_stok).
# Menampilkan juga selisih kekurangan stok agar pengguna tahu berapa banyak
# barang yang harus ditambah.
def cek_restock():
    """
    Menampilkan barang yang perlu direstock.
    Kondisi: stok[i] <= batas_minimum_stok[i]
    """
    if data_kosong():
        print("\n  Belum ada data barang.")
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


# Fungsi untuk memeriksa dan menampilkan barang-barang yang kurang laku.
# Barang dianggap kurang laku jika stoknya masih banyak (> 15) DAN sudah
# lama tidak terjual (> 7 hari). Informasi ini berguna untuk pengambilan
# keputusan seperti memberi diskon atau menghentikan pembelian barang tersebut.
def cek_kurang_laku():
    """
    Menampilkan barang yang tergolong kurang laku.
    Kondisi: stok[i] > 15 DAN hari_tidak_terjual[i] > 7
    """
    if data_kosong():
        print("\n  Belum ada data barang.")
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


# ==================== FUNGSI UTAMA (MAIN) ====================
# Fungsi main() adalah pusat kendali program. Berisi loop utama (while True)
# yang terus menampilkan menu, membaca pilihan pengguna, dan memanggil
# fungsi yang sesuai berdasarkan pilihan. Loop berhenti ketika pengguna
# memilih opsi "Keluar" (menu 8).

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
            print("\n  Pilihan tidak valid. Silakan masukkan angka 1-8.")

#ENTRY POINT
# Bagian ini memastikan fungsi main() hanya dijalankan ketika file ini
# dieksekusi langsung (bukan saat di-import sebagai modul oleh file lain).
if __name__ == "__main__":
    main()
