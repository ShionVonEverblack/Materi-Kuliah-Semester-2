# Pertemuan 7 - Pemrograman GPU dengan OpenCL
## Struktur File

```
prakt7/
├── matmul.cl           <- Kernel OpenCL untuk perkalian matriks
├── matmul_compare.c    <- Host program: benchmark OpenMP vs OpenCL (Aktivitas 1)
├── vector_add.cl       <- Kernel OpenCL untuk penjumlahan vektor
├── vector_add.c        <- Host program: penjumlahan vektor (Tugas 1)
└── README.md
```

---

## Cara Compile & Run (Windows + MinGW + vcpkg)

### Prasyarat
Pastikan OpenCL sudah terinstall via vcpkg:
```powershell
cd C:\Users\HP\vcpkg
.\vcpkg install opencl:x64-windows
```

### 1. Aktivitas 1 — Perbandingan OpenMP vs OpenCL (matmul)

**Compile:**
```powershell
gcc -I"C:\Users\HP\vcpkg\installed\x64-windows\include" `
    matmul_compare.c `
    -L"C:\Users\HP\vcpkg\installed\x64-windows\lib" `
    -lOpenCL -fopenmp -o matmul_compare
```

**Run:**
```powershell
.\matmul_compare.exe
```

### 2. Tugas 1 — Penjumlahan Vektor (vector_add)

**Compile:**
```powershell
gcc -I"C:\Users\HP\vcpkg\installed\x64-windows\include" `
    vector_add.c `
    -L"C:\Users\HP\vcpkg\installed\x64-windows\lib" `
    -lOpenCL -o vector_add
```

**Run:**
```powershell
.\vector_add.exe
```

---

## Catatan Penting
- File `.cl` (kernel) harus berada di folder yang **sama** dengan `.exe` saat dijalankan.
- Untuk Tugas 2, ubah `#define N` di `matmul_compare.c` menjadi 128, 256, 512, 1024, 2048 lalu compile & run ulang.
- Jika GPU tidak terdeteksi, program otomatis fallback ke CPU OpenCL.

---

## Jawaban Tugas 1

### 1. Fungsi `CL_MEM_COPY_HOST_PTR` pada `clCreateBuffer`
Flag ini memerintahkan OpenCL untuk **langsung menyalin data dari pointer host** ke buffer device saat buffer dibuat. Tanpa flag ini, buffer dibuat kosong dan data harus dikirim secara terpisah menggunakan `clEnqueueWriteBuffer`.

### 2. Mengapa `clFinish()` diperlukan sebelum `clEnqueueReadBuffer`?
`clEnqueueNDRangeKernel` bersifat **asynchronous** — ia hanya memasukkan perintah ke antrian tanpa menunggu selesai. `clFinish()` memblokir eksekusi host hingga **semua perintah di command queue selesai**, memastikan hasil komputasi sudah ada di buffer device sebelum dibaca ke host.

### 3. Apa yang terjadi jika `global_size` lebih kecil dari N?
Work-item yang dibuat lebih sedikit dari elemen yang perlu diproses. Akibatnya, **elemen dengan indeks >= global_size tidak akan diproses**, sehingga array C akan memiliki nilai yang salah atau tidak terinisialisasi pada bagian tersebut.

### 4. Cara mengetahui apakah program menggunakan GPU atau CPU?
Tambahkan kode berikut setelah mendapatkan device:
```c
char device_name[256];
clGetDeviceInfo(device, CL_DEVICE_NAME, sizeof(device_name), device_name, NULL);
printf("Menggunakan device: %s\n", device_name);
```
Kedua file `.c` dalam praktikum ini sudah menyertakan kode tersebut.
