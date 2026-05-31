# Jawaban Nomor 7 - Praktikum Struktur Data

## a) Perbandingan kompleksitas enkripsi Caesar Cipher (array vs single linked-list)
Untuk Caesar Cipher, setiap karakter diproses sekali.

- Array:
  - Akses elemen: O(1) per indeks.
  - Total enkripsi/dekripsi n karakter: O(n).
  - Praktis cepat karena data kontigu di memori (cache-friendly).
- Single linked-list:
  - Akses elemen ke posisi ke-i: O(i), tetapi jika traversal berurutan node per node maka tetap satu kali lintasan.
  - Total enkripsi/dekripsi n karakter (traversal linear): O(n).
  - Praktis lebih lambat karena pointer chasing dan locality memori lebih buruk.

Kesimpulan: kompleksitas asimtotik sama-sama O(n), tetapi konstanta waktu array biasanya lebih kecil sehingga lebih cepat dalam praktik.

## b) Mengapa Python list memakai dynamic array, bukan linked list
Alasan teknis dan konseptual:

- Python list dirancang untuk random access cepat (`list[i]`), sehingga perlu O(1) average.
- Dynamic array memberi locality memori bagus, lebih ramah cache CPU.
- Overhead memori per elemen lebih kecil dibanding linked list (linked list butuh pointer tambahan per node).
- Operasi iterasi menjadi lebih cepat karena data berdekatan di memori.
- Linked list unggul pada insert/delete di tengah jika sudah punya referensi node, tetapi skenario umum Python lebih banyak index access, iterasi, append, dan slicing.

Karena itu dynamic array adalah kompromi terbaik untuk beban kerja umum Python.

## c) Keuntungan dan kerugian array vs single linked-list pada Caesar Cipher
- Array:
  - Keuntungan: sederhana, cepat di praktik, random access mudah.
  - Kerugian: insert/delete tengah mahal (O(n)), resize bisa memicu realokasi.
- Single linked-list:
  - Keuntungan: insert/delete lokal (jika node diketahui) dapat O(1), ukuran fleksibel.
  - Kerugian: random access buruk (O(n)), overhead pointer lebih besar, traversal lebih lambat.

Dalam Caesar Cipher murni (scan linear), array biasanya lebih unggul.

## d) Kondisi yang memengaruhi kompleksitas/efisiensi
- Ukuran data sangat besar:
  - Array tetap unggul untuk scan berulang karena cache locality.
  - Linked list cenderung lebih lambat walau sama-sama O(n).
- Banyak insert/delete:
  - Linked list bisa lebih baik jika operasi sering terjadi di tengah dan node target sudah diketahui.
  - Array akan menggeser elemen (O(n)).
- Kebutuhan random access:
  - Array sangat cocok (O(1) average).
  - Linked list tidak cocok (O(n)).
- Resize:
  - Dynamic array kadang realokasi; append tetap amortized O(1).
  - Linked list tidak butuh realokasi blok besar, tetapi ada overhead pointer/node.
- Keterbatasan memori:
  - Array umumnya lebih hemat per elemen.
  - Linked list boros memori karena pointer dan alokasi objek terpisah.

Kesimpulan pemilihan:
- Jika dominan akses indeks/iterasi cepat: pilih array.
- Jika dominan modifikasi struktur lokal (insert/delete node): linked list bisa dipertimbangkan.
