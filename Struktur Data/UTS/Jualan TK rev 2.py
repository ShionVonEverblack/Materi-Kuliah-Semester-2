KAPASITAS = 40

nama_barang = [None] * KAPASITAS
kategori = [None] * KAPASITAS
harga = [0] * KAPASITAS
stok = [0] * KAPASITAS
batas_minimum_stok = [0] * KAPASITAS
hari_tidak_terjual = [0] * KAPASITAS
jumlah_data = 0


def tampilkan_menu():
    print("\n" + "=" * 55)
    print("PROGRAM PENCATATAN STOK JAJANAN DAN MINUMAN SEKOLAH")
    print("=" * 55)
    print("1. Tambah barang")
    print("2. Hapus barang")
    print("3. Tampilkan seluruh data barang")
    print("4. Cari data barang")
    print("5. Ubah data barang")
    print("6. Cek barang yang perlu restock")
    print("7. Cek barang yang kurang laku")
    print("8. Keluar")


def input_teks(prompt):
    while True:
        nilai = input(prompt).strip()
        if nilai == "":
            print("Input tidak boleh kosong. Silakan coba lagi.")
        else:
            return nilai


def input_angka(prompt):
    while True:
        nilai = input(prompt).strip()
        try:
            angka = int(nilai)
            if angka < 0:
                print("Input tidak boleh negatif. Silakan coba lagi.")
            else:
                return angka
        except ValueError:
            print("Input harus berupa angka bulat. Silakan coba lagi.")


def format_harga(nilai):
    return "Rp{:,.0f}".format(nilai).replace(",", ".")


def tampilkan_detail_barang(index, nomor=None):
    if nomor is not None:
        print(f"Data ke-{nomor}")
    print(f"Nama Barang         : {nama_barang[index]}")
    print(f"Kategori            : {kategori[index]}")
    print(f"Harga               : {format_harga(harga[index])}")
    print(f"Stok                : {stok[index]}")
    print(f"Batas Minimum Stok  : {batas_minimum_stok[index]}")
    print(f"Hari Tidak Terjual  : {hari_tidak_terjual[index]}")


def cari_index(nama_dicari):
    nama_dicari = nama_dicari.strip().lower()

    for i in range(jumlah_data):
        if nama_barang[i] is not None and nama_barang[i].lower() == nama_dicari:
            return i
    return -1


def data_kosong():
    return jumlah_data == 0


def tambah_barang():
    global jumlah_data

    if jumlah_data >= KAPASITAS:
        print("Data penuh, tidak bisa menambah barang baru.")
        return

    print("\nTambah Barang")
    print("-" * 55)

    nama = input_teks("Masukkan nama barang           : ")
    if cari_index(nama) != -1:
        print("Barang gagal ditambahkan karena nama barang sudah ada.")
        return

    kategori_barang = input_teks("Masukkan kategori barang       : ")
    harga_barang = input_angka("Masukkan harga barang          : ")
    stok_barang = input_angka("Masukkan jumlah stok           : ")
    batas_stok = input_angka("Masukkan batas minimum stok    : ")
    hari_tidak_laku = input_angka("Masukkan hari tidak terjual    : ")

    nama_barang[jumlah_data] = nama
    kategori[jumlah_data] = kategori_barang
    harga[jumlah_data] = harga_barang
    stok[jumlah_data] = stok_barang
    batas_minimum_stok[jumlah_data] = batas_stok
    hari_tidak_terjual[jumlah_data] = hari_tidak_laku

    jumlah_data += 1
    print("Barang berhasil ditambahkan.")


def hapus_barang():
    global jumlah_data

    if data_kosong():
        print("Data barang masih kosong.")
        return

    print("\nHapus Barang")
    print("-" * 55)

    nama = input_teks("Masukkan nama barang yang akan dihapus: ")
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
    print("Barang berhasil dihapus.")


def tampilkan_semua_barang():
    if data_kosong():
        print("Data barang masih kosong.")
        return

    print("\nDaftar Seluruh Barang")
    print("=" * 55)

    for i in range(jumlah_data):
        tampilkan_detail_barang(i, i + 1)
        print("-" * 55)

    print(f"Total data barang   : {jumlah_data}")


def cari_barang():
    if data_kosong():
        print("Data barang masih kosong.")
        return

    print("\nCari Data Barang")
    print("-" * 55)

    nama = input_teks("Masukkan nama barang yang dicari: ")
    index = cari_index(nama)

    if index == -1:
        print("Barang tidak ditemukan.")
        return

    print("\nData Barang Ditemukan")
    print("-" * 55)
    tampilkan_detail_barang(index)


def ubah_barang():
    if data_kosong():
        print("Data barang masih kosong.")
        return

    print("\nUbah Data Barang")
    print("-" * 55)

    nama = input_teks("Masukkan nama barang yang akan diubah: ")
    index = cari_index(nama)

    if index == -1:
        print("Barang tidak ditemukan.")
        return

    print("\nPilih data yang ingin diubah")
    print("1. Nama barang")
    print("2. Kategori")
    print("3. Harga")
    print("4. Stok")
    print("5. Batas minimum stok")
    print("6. Hari tidak terjual")

    while True:
        pilihan = input("Masukkan pilihan (1-6): ").strip()

        if pilihan == "1":
            nama_baru = input_teks("Masukkan nama barang baru: ")
            index_nama_baru = cari_index(nama_baru)

            if index_nama_baru != -1 and index_nama_baru != index:
                print("Nama barang baru sudah dipakai barang lain.")
                return

            nama_barang[index] = nama_baru
            break

        if pilihan == "2":
            kategori[index] = input_teks("Masukkan kategori baru: ")
            break

        if pilihan == "3":
            harga[index] = input_angka("Masukkan harga baru: ")
            break

        if pilihan == "4":
            stok[index] = input_angka("Masukkan stok baru: ")
            break

        if pilihan == "5":
            batas_minimum_stok[index] = input_angka("Masukkan batas minimum stok baru: ")
            break

        if pilihan == "6":
            hari_tidak_terjual[index] = input_angka("Masukkan hari tidak terjual baru: ")
            break

        print("Pilihan tidak valid. Silakan pilih 1 sampai 6.")

    print("Data barang berhasil diubah.")


def cek_restock():
    if data_kosong():
        print("Data barang masih kosong.")
        return

    ditemukan = False

    print("\nBarang yang Perlu Restock")
    print("=" * 55)

    for i in range(jumlah_data):
        if stok[i] <= batas_minimum_stok[i]:
            ditemukan = True
            tampilkan_detail_barang(i)
            print("-" * 55)

    if not ditemukan:
        print("Tidak ada barang yang perlu direstock.")


def cek_kurang_laku():
    if data_kosong():
        print("Data barang masih kosong.")
        return

    ditemukan = False

    print("\nBarang yang Kurang Laku")
    print("=" * 55)

    for i in range(jumlah_data):
        if stok[i] > 15 and hari_tidak_terjual[i] > 7:
            ditemukan = True
            tampilkan_detail_barang(i)
            print("-" * 55)

    if not ditemukan:
        print("Tidak ada barang yang tergolong kurang laku.")


def main():
    while True:
        tampilkan_menu()
        pilihan = input("Masukkan pilihan menu (1-8): ").strip()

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
            print("Program selesai. Terima kasih.")
            break
        else:
            print("Pilihan menu tidak valid. Silakan pilih 1 sampai 8.")


if __name__ == "__main__":
    main()
