# Jawaban Nomor 5 – Praktikum Double dan Circular Linked List

## 5a) Kompleksitas Doubly Linked List vs Singly Linked List

### Kompleksitas Teoritis

| Operasi                                 | Singly Linked List           | Doubly Linked List         |
| --------------------------------------- | ---------------------------- | -------------------------- |
| Traversal maju                          | O(n)                         | O(n)                       |
| Traversal mundur                        | O(n²) atau tidak tersedia    | O(n)                       |
| Enkripsi/dekripsi (n karakter, shift k) | O(n × k)                     | O(n × k)                   |
| Akses node berikutnya                   | O(1)                         | O(1)                       |
| Akses node sebelumnya                   | O(n) – harus mulai dari head | O(1) – langsung via `prev` |

### Perbedaan Mekanisme Traversal

- **Singly Linked List**: Hanya memiliki pointer `next`. Traversal hanya bisa maju. Untuk shift negatif (mundur), harus mulai dari `head` dan traverse maju sejauh `(26 - |shift|) % 26` langkah, atau traverse dari awal setiap kali.
- **Doubly Linked List**: Memiliki pointer `next` DAN `prev`. Traversal bisa maju (via `next`) maupun mundur (via `prev`). Untuk shift negatif, langsung traverse mundur tanpa overhead tambahan.

### Perbedaan Signifikan dalam Praktik

Perbedaan paling signifikan terlihat pada **shift negatif**:

- SLL: Harus "memutar" ke arah maju sebanyak `(26 - |shift|)` langkah, karena tidak ada pointer `prev`.
- DLL: Langsung mundur sebanyak `|shift|` langkah via pointer `prev`.

Untuk shift kecil dan negatif (misal shift = -1), DLL hanya butuh 1 langkah mundur, sedangkan SLL butuh 25 langkah maju. Ini membuat DLL lebih efisien untuk operasi bidirectional pada cipher disk.

---

## 5b) Kompleksitas Doubly Linked List vs Array untuk Enkripsi

### Kompleksitas Akses Elemen

| Aspek                        | Array                                        | Doubly Linked List            |
| ---------------------------- | -------------------------------------------- | ----------------------------- |
| Akses elemen ke-i            | O(1) – langsung via indeks                   | O(n) – harus traverse         |
| Pencarian karakter di "disk" | O(1) – hitung `index = ord(char) - ord('A')` | O(n) – traverse sampai ketemu |
| Shift dengan modulo          | O(1) – `(index + shift) % 26`                | O(k) – traverse k langkah     |
| Total enkripsi n karakter    | O(n)                                         | O(n × (26 + k)) worst case    |

### Efisiensi Traversal

- **Array**: Setiap karakter diproses dalam O(1) karena langsung menghitung indeks dan menggunakan operasi modulo. Tidak perlu traversal.
- **DLL**: Setiap karakter memerlukan (1) pencarian node di disk [O(26) worst case] dan (2) traversal sebanyak |shift| langkah [O(k)]. Total per karakter: O(26 + k).

### Dampak terhadap Performa Nyata

Dalam praktik, array **jauh lebih cepat** untuk Caesar Cipher karena:

1. **Cache locality**: Array disimpan kontinu di memori, sehingga CPU cache bekerja optimal.
2. **Tanpa pointer chasing**: DLL memerlukan dereferencing pointer setiap langkah traversal.
3. **Komputasi vs traversal**: Array hanya perlu operasi aritmatika (sangat cepat), sedangkan DLL perlu mengikuti pointer (lebih lambat karena kemungkinan cache miss).

Namun, DLL memiliki keunggulan konseptual: wrap-around terjadi secara **alami** pada circular list tanpa perlu operasi modulo eksplisit.

---

## 5c) Apakah DLL Secara Nyata Meningkatkan Performa?

**Tidak, doubly linked list TIDAK meningkatkan performa secara nyata dibandingkan singly linked list atau array** untuk kasus Caesar Cipher ini. Alasannya:

### Overhead Memory

- **DLL**: Setiap node menyimpan `value` + `next` + `prev` = 3 field. Untuk 26 node alphabet, overhead pointer dua kali lipat dibanding SLL.
- **SLL**: Setiap node menyimpan `value` + `next` = 2 field. Lebih hemat memori.
- **Array**: Hanya menyimpan 26 karakter kontigu. Paling hemat memori, paling ramah cache.

### Cache Locality

- Array memiliki cache locality terbaik karena data kontigu di memori.
- DLL dan SLL memiliki cache locality buruk karena node-node dialokasikan terpisah di heap. CPU cache sering miss saat mengikuti pointer dari satu node ke node lain.

### Biaya Dereferencing Pointer

- Setiap akses `.next` atau `.prev` pada linked list memerlukan operasi dereferencing pointer, yang bisa menyebabkan cache miss.
- Pada array, akses `arr[i]` adalah operasi aritmatika sederhana pada pointer base.

### Kesimpulan

Untuk dataset kecil (26 huruf) dan operasi yang dominan traversal linear, perbedaan performa negligible. Namun secara prinsip, array tetap unggul. **Keunggulan utama DLL pada kasus ini adalah elegansi konseptual**: circular list memodelkan rotating disk secara alami, dan traversal bidirectional (maju/mundur) terjadi secara intuitif tanpa kalkulasi modulo.

---

## 5d) Kondisi di Mana Doubly Linked List Unggul

Doubly linked list **lebih unggul** dibandingkan singly linked list maupun array dalam kondisi-kondisi berikut:

### 1. Traversal Bidirectional Diperlukan

- DLL mendukung traversal maju (`next`) dan mundur (`prev`) dengan O(1) per langkah.
- SLL hanya bisa maju; mundur memerlukan O(n) dari head.
- Array bisa akses dua arah via indeks, tetapi DLL lebih alami untuk model circular seperti rotating disk.

### 2. Penghapusan Node yang Sudah Diketahui

- DLL: Hapus node di posisi apapun dalam O(1) jika sudah punya referensi ke node tersebut (karena bisa akses `prev`).
- SLL: Hapus node di tengah memerlukan O(n) karena harus traverse dari head untuk menemukan node sebelumnya.
- Array: Hapus elemen di tengah memerlukan O(n) untuk menggeser elemen.

### 3. Navigasi "Bolak-balik" pada Struktur Data

- Kasus seperti browser history (back/forward), undo/redo, atau musik playlist (next/prev song) sangat cocok untuk DLL.
- SLL tidak bisa mundur secara efisien.

### 4. Implementasi LRU Cache

- DLL + HashMap memberikan operasi insert, delete, dan move-to-front dalam O(1).
- Array tidak cocok karena reorganisasi elemen mahal.

### Kapan DLL TIDAK Unggul

- **Random access**: Array jauh lebih baik [O(1) vs O(n)].
- **Memory efficiency**: Array lebih hemat karena tanpa overhead pointer.
- **Iterasi sederhana satu arah**: SLL sudah cukup dan lebih hemat memori daripada DLL.
- **Dataset besar dengan traversal berulang**: Array lebih cepat karena cache locality.
