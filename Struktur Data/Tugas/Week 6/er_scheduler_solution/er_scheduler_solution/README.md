# Emergency Room Scheduler - Solusi Tugas

File utama:
- `erapp.py` -> antarmuka terminal/menu
- `model.py` -> implementasi `Condition`, `Patient`, `LinkedQueue`, dan `ERModel`

## Cara menjalankan
```bash
cd er_scheduler_solution
python erapp.py
```

## Ringkas desain
Agar sesuai studi kasus, pasien dibagi ke 3 antrean FIFO:
1. critical
2. serious
3. fair

Saat `treatNext()` dipanggil, model selalu mengambil pasien dari antrean prioritas tertinggi yang masih berisi data.

## Kompleksitas
- `schedule(patient)` : O(1)
- `treatNext()` : O(1)
- `isEmpty()` : O(1)
- `treatAll()` : O(n)
