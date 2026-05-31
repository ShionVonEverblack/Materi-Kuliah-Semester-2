# Rational Agent - Rute Arad ke Bucharest

Program ini mengimplementasikan **rational (goal-based) agent** untuk problem solving rute di peta Romania:
- **State**: kota saat ini
- **Initial state**: `Arad` (default)
- **Goal state**: `Bucharest` (default)
- **Actions**: memilih kota tetangga yang terhubung jalan
- **Transition model**: berpindah ke kota tetangga
- **Path cost**: total jarak tempuh (km)

## File
- `rational_agent_romania.py`: program utama
- `image.png`: peta Romania dari soal

## Strategi Search yang tersedia
- `astar`: A* Search (default), memakai heuristic straight-line distance ke Bucharest
- `ucs`: Uniform Cost Search (tanpa heuristic)

## Cara menjalankan
Di folder root project:

```powershell
py "Tugas/Wekk 3/rational_agent_romania.py"
```

Contoh opsi:

```powershell
py "Tugas/Wekk 3/rational_agent_romania.py" --start Arad --goal Bucharest --strategy astar
py "Tugas/Wekk 3/rational_agent_romania.py" --start Arad --goal Bucharest --strategy ucs
```

## Output
Program menampilkan:
- rute terbaik
- total jarak
- jumlah dan urutan node yang diekspansi
- rencana aksi berkendara langkah per langkah

## Acuan
Acuan utama (lokal):
- `Materi/AI_Russell_Norvig.pdf`
- `Materi/Problem solving agent and search AI.pdf`

Tambahan internet (validasi data contoh Romania AIMA):
- https://aima.cs.berkeley.edu/figures/all-figures.pdf
- https://github.com/aimacode/aima-python

