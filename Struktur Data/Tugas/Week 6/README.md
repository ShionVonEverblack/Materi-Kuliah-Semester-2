# Week 6 - Emergency Room Scheduler

## Ringkasan tugas
Program ini menyelesaikan studi kasus **An Emergency Room Scheduler** dengan
struktur data **priority queue** berbasis **singly linked list**.

Aturan prioritas pasien:
- `1` = `critical`
- `2` = `serious`
- `3` = `fair`

Pasien dengan prioritas lebih tinggi akan ditangani lebih dulu. Jika beberapa pasien
memiliki kondisi yang sama, urutannya tetap **FIFO** sesuai waktu kedatangan.

## File
- `erapp.py` : aplikasi menu terminal.
- `model.py` : class `Condition`, `Patient`, `LinkedPriorityQueue`, dan `ERModel`.
- `An Emergency Room Scheduler.pdf` : referensi studi kasus dari buku.

## Cara menjalankan
```bash
py "Tugas/Week 6/erapp.py"
```

## Alur program
1. `Schedule a patient` untuk menambahkan pasien baru.
2. `Treat the next patient` untuk menangani satu pasien dengan prioritas tertinggi.
3. `Treat all patients` untuk menangani semua pasien sampai antrean habis.
4. `Exit the program` untuk keluar.

## Kompleksitas
- Menambah pasien: `O(n)` karena linked list harus mencari posisi prioritas yang tepat.
- Menangani pasien berikutnya: `O(1)` karena pasien prioritas tertinggi selalu di depan.
- Ruang: `O(n)` untuk menyimpan seluruh pasien di antrean.

## Sumber utama
- `Tugas/Week 6/An Emergency Room Scheduler.pdf`
- `Materi/Book/Fundamentals of Python Data Structures (2nd Edition)` by Kenneth A. Lambert
- `Tugas/Week 5/KDKA Polindrom Week 5.py` sebagai acuan gaya implementasi OOP sederhana
