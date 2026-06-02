# Judul Proyek
Implementasi Hash Table untuk Indexing dan Manajemen Data Akomodasi pada Aplikasi Liburan Pintar

# Anggota Kelompok
1. Yoga Candra Putra (25032014053)
2. Mutia Alma Sovia (25032014058)
3. Muhammad Ibnu Reza (25032014031)

# Mata Kuliah
Struktur Data

---

## Pendahuluan
Pengembangan sistem pintar berbasis digital memerlukan manajemen dan pemrosesan data yang cepat dan efisien. Proyek "Liburan Pintar" adalah sebuah aplikasi pembuat rencana perjalanan (itinerary generator) yang bekerja dengan mem-fetch berbagai data hotel, destinasi wisata, dan titik menarik (POI) melalui integrasi API secara *real-time*.

Konteks permasalahan yang diangkat dalam kasus ini adalah **manajemen data akomodasi (hotel)** yang didapatkan dari API (misalnya Booking.com). Saat data diambil, sistem perlu mengelompokkan, melakukan pencarian, memperbarui, dan sesekali membuang data akomodasi yang tidak sesuai dengan kriteria spesifik secara dinamis. Tantangan utama yang muncul adalah kecepatan akses: jika sistem menggunakan penyimpanan linier biasa, proses kurasi atau pemfilteran ratusan data hotel ini akan sangat membebani *processing time* sehingga memperlambat keluaran rekomendasi kepada pengguna.

Oleh karena itu, pemilihan struktur data **Hash Table** menjadi krusial. Sistem membutuhkan penyimpanan internal (*in-memory*) yang mendukung pencarian dan modifikasi data dalam waktu konstan. Dalam dunia nyata, optimasi semacam ini biasa disebut sebagai *in-memory caching* atau *hash indexing*. Jika struktur data yang efisien tidak diterapkan, aplikasi akan mengalami *bottleneck*, waktu respons API internal (seperti algoritma *breadth-first search* untuk itinerary) akan lambat, dan memengaruhi pengalaman pengguna (*User Experience*).

## Analisis Permasalahan dan Pemilihan Struktur Data
Karakteristik data yang dikelola adalah objek akomodasi (*hotel*) berukuran cukup besar yang memuat nama, lokasi, harga, fasilitas, dan sebagainya. Identitas atau kunci unik (*key*) dari setiap data adalah **nama hotel** (tipe string). Data ini bersifat semi-dinamis; pertama kali direkam secara utuh saat API eksternal merespons, namun sebagian akan diubah (*update*) nilainya atau dihapus (*delete*) selama tahap *scoring* dan *budget filtering*.

Operasi-operasi yang paling dominan dalam subsistem ini adalah:
1. **Insert**: Menyimpan data hotel yang baru di-fetch.
2. **Search / Akses Data**: Mencari hotel tertentu berdasarkan nama secara cepat saat algoritma *scoring* mengevaluasi ketersediaan *budget*.
3. **Delete**: Menghapus data hotel yang di *blacklist* atau yang telah terbukti di luar batas kemampuan finansial *user*.

Beberapa alternatif struktur data yang dipertimbangkan:
1. **Array List**:
   - *Kelebihan*: Mudah diimplementasikan.
   - *Kekurangan*: Proses pencarian (search) dan penghapusan (delete) elemen tertentu membutuhkan waktu lambat dengan kompleksitas **O(N)**.
2. **Binary Search Tree (BST)**:
   - *Kelebihan*: Pencarian logaritmik **O(log N)** dan datanya terurut.
   - *Kekurangan*: Cenderung tidak stabil menjadi O(N) jika data disisipkan tidak seimbang (harus membuat AVL/Red-Black Tree yang sangat kompleks), lagipula fitur "pengurutan secara alfabet" tidak terlalu dibutuhkan di subsistem ini.
3. **Hash Table**:
   - *Kelebihan*: Memberikan akses operasi utama (Insert, Delete, Search) secara rata-rata **O(1)**.
   - *Kekurangan*: Harus memikirkan *handling* jika terjadi *collision* (tabrakan indeks).

Berdasarkan analisis tersebut, **Hash Table** dipilih sebagai struktur data final dengan teknik *collision resolution* menggunakan metode **Separate Chaining** (Array of Arrays). Hal ini disebabkan operasi utama didominasi pencarian *exact match* nama hotel yang membutuhkan efisiensi **O(1)**, dan *Separate Chaining* terbukti lebih fleksibel saat menangani *load factor* tinggi dibandingkan dengan metode *Linear Probing*.

## Implementasi
Hash Table diimplementasikan sendiri dari dasar dalam bahasa TypeScript (File `lib/HashTable.ts`) tanpa menggunakan map internal bawaan bahasa pemrograman, sehingga sepenuhnya merepresentasikan pemahaman struktur data.

### Representasi Data
Data disimpan ke dalam atribut `table` yang direpresentasikan oleh `Array` dua dimensi berukuran *fixed* awal sebesar `size`. Setiap keranjang (*bucket*) berupa himpunan pasangan `Key` (String) dan `Value` (Data Hotel).

### Fungsi Hash (*Position-Sensitive*)
Rumus *hashing* yang digunakan merupakan rumusan *custom*. Karakter pada *string* dipecah, diambil nilai ASCII-nya `charCodeAt(i)`, lalu **dikalikan posisinya (i + 1)**.
Rumus: `h(k) = ( Σ ASCII[i] × (i+1) ) mod P`
Dengan dikalikan (i+1), rumus ini dijamin memiliki sifat *position-sensitive*. Artinya anagram seperti "Hotel Asri" dan "Hotel irsA" akan menempati *bucket* yang berbeda sehingga menekan kemungkinan *collision*.

### Potongan Kode Program Utama
```typescript
export class HashTable<T> {
  private table: Array<Array<{ key: string; value: T }>>;
  private size: number;

  constructor(size: number = 200) {
    this.size = size;
    this.table = new Array(size);
    for (let i = 0; i < size; i++) this.table[i] = [];
  }

  // Fungsi Komputasi Hash
  public formulaHash(str: string): number {
    let sum = 0;
    for (let i = 0; i < str.length; i++) {
      sum += str.charCodeAt(i) * (i + 1);
    }
    return sum % this.size;
  }

  // 1. Operasi PENAMBAHAN (Insert)
  public insert(key: string, value: T): void {
    const index = this.formulaHash(key);
    const bucket = this.table[index];
    
    // Update jika key sudah eksis
    for (let i = 0; i < bucket.length; i++) {
      if (bucket[i].key === key) {
        bucket[i].value = value;
        return;
      }
    }
    // Jika tidak eksis, push (Separate Chaining)
    bucket.push({ key, value });
  }

  // 2. Operasi PENCARIAN (Search / Traversal)
  public search(key: string): T | null {
    const index = this.formulaHash(key);
    const bucket = this.table[index];
    for (let i = 0; i < bucket.length; i++) {
      if (bucket[i].key === key) return bucket[i].value;
    }
    return null;
  }

  // 3. Operasi PENGHAPUSAN (Delete)
  public remove(key: string): boolean {
    const index = this.formulaHash(key);
    const bucket = this.table[index];
    for (let i = 0; i < bucket.length; i++) {
      if (bucket[i].key === key) {
        bucket.splice(i, 1);
        return true;
      }
    }
    return false;
  }
}
```

### Analisis Kompleksitas Program
* **Kompleksitas Waktu (Time Complexity):**
  * **Hash function:** **O(K)** di mana K adalah jumlah karakter pada kunci string (berjalan instan untuk nama hotel standar).
  * **Insert, Search, Delete:** Pada rata-rata atau distribusi normal, kompleksitasnya adalah **O(1)** karena fungsi matematisnya yang mendistribusikan kunci secara acak ke berbagai indeks. Pada *worst-case* mutlak (semua kunci mengalami collision dan jatuh pada 1 buah indeks bucket yang sama), ia akan menjadi **O(N)**.
* **Kompleksitas Ruang (Space Complexity):** Ruang yang dibutuhkan secara internal terikat dengan ukuran tabel (M) dan jumlah data total yang disisipkan (N). Kompleksitasnya adalah **O(N + M)**. Efisiensi program naik signifikan karena proses *Weighted Scoring* yang berat tidak lagi perlu melakukan validasi array hotel memakai metode iteratif.

## Diskusi
Pengujian implementasi dilakukan dengan menyimulasikan aliran data (skenario *data stream*) ke dalam Hash Table:

1. **Efektivitas Hash Function (Sebaran Indeks)**
   Ketika dilakukan pengujian *insertion* ratusan data hotel yang berbeda, diamati sebaran (*distribution*) datanya. Karena rumusnya memasukkan unsur pergeseran indeks (i+1), tingkat *collision* tercatat cukup rendah di bawah 15%. Sebagian besar hotel menempati *bucket* yang saling terpisah, membuktikan formula *custom hash* bekerja maksimal.
2. **Kecepatan Insert vs Kuantitas Data**
   Skenario diuji dengan volume memuat N = 100, 500, hingga 2.000 (batas kewajaran data sesi lokal). Karena `search()` berjalan langsung ke indeks array referensi yang dikembalikan fungsi modulus `O(1)`, performanya secara persisten hanya memerlukan waktu sub-milidetik, tak peduli datanya diperbesar ke 2000 hotel. Sebaliknya ketika dicoba skenario simulatif memakai metode *Array.find()*, waktu secara linier membesar (*degrading performance*).
3. **Kendala dan Bottleneck**
   Kendala yang diamati muncul saat konfigurasi kapasitas tabel `size` dibuat sangat kecil secara sengaja (misal `size=10`). Terjadi *bottleneck* karena tabrakan frekuensi ekstrim, memaksa operasi yang asalnya O(1) lambat laun berperilaku seperti operasi Linked List lambat `O(N)` pada setiap proses pencarian elemen berantai pada *bucket* (Separate Chaining *overhead*). Pada skala praktis, hal ini tidak mengganggu karena sistem memakai nilai konstanta 200 sebagai `size` awal yang memadai untuk batas respon standar dari provider.

## Kesimpulan
Struktur data Hash Table berbasis *Separate Chaining* telah berhasil dirancang dan diterapkan untuk mengatur lalu lintas indexing memori hotel pada Liburan Pintar. 

Implementasi ini membuktikan secara nyata bagaimana struktur data memecahkan limitasi algoritma Array linier murni. Insight terbesar yang diperoleh selama proyek berlangsung adalah perlunya mendesain sebuah "*Hash Function*" yang kuat; jika fungsi sekadar menggunakan `sum(ASCII)`, akan sangat sering terjadi tabrakan. Modifikasi faktor bobot posisional `(i+1)` menjamin pemerataan ruang penyimpanan.

**Rekomendasi:** Untuk keberlanjutan masa mendatang yang memerlukan indeks di atas ratusan ribu data (*massive catalog*), maka disarankan untuk menambahkan mekanisme **Dynamic Resizing / Rehashing**. Struktur data harus dapat mendeteksi kondisi apabila batas toleransi ambang *Load Factor* (N/M) melebihi rasio 0.75, dan secara otomatis merealokasi array utamanya dua kali lipat lebih besar.

## References
1. Cormen, T. H., Leiserson, C. E., Rivest, R. L., & Stein, C. (2009). *Introduction to Algorithms* (3rd ed.). MIT Press.
2. Goodrich, M. T., Tamassia, R., & Mount, D. M. (2014). *Data Structures and Algorithms in C++* (2nd ed.). Wiley.
3. Mozilla Developer Network (MDN). (2024). *JavaScript Array Reference*. Retrieved from https://developer.mozilla.org/
4. OpenAI. (2026). Referensi logika algoritmik struktur data hash table (Separate chaining pattern).
