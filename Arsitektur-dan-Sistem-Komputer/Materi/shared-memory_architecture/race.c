#include <stdio.h>
#include <stdlib.h>
#include <omp.h>

#define N 1000
#define ULANG 10    // jalankan beberapa kali untuk melihat hasil berbeda-beda

int main() {
    // Inisialisasi array setiap elemen bernilai 1
    // sehingga hasil benar seharusnya selalu = 1000
    int a[N];
    for (int i = 0; i < N; i++) {
        a[i] = 1;
    }

    printf("=== Demonstrasi Race Condition ===\n");
    printf("Setiap elemen array bernilai 1\n");
    printf("Hasil yang BENAR seharusnya selalu = %d\n\n", N);

    // BAGIAN 1: RACE CONDITION (salah)
    printf("--- Tanpa Proteksi (Race Condition) ---\n");
    for (int r = 0; r < ULANG; r++) {
        int sum = 0;

        #pragma omp parallel for num_threads(8)
        for (int i = 0; i < N; i++) {
            sum += a[i];    // RACE CONDITION! banyak thread tulis sum bersamaan
        }

        printf("Percobaan %2d : sum = %d %s\n",
            r + 1, sum, sum != N ? "<-- SALAH!" : "");
    }

    // -------------------------------------------------------
    // BAGIAN 2: DIPERBAIKI dengan reduction (benar)
    // -------------------------------------------------------
    printf("\n--- Dengan reduction (Benar) ---\n");
    for (int r = 0; r < ULANG; r++) {
        int sum = 0;

        #pragma omp parallel for num_threads(8) reduction(+:sum) // reduction( operator : variabel )
        for (int i = 0; i < N; i++) {
            sum += a[i];    // Aman: setiap thread punya salinan sum sendiri
        }

        printf("Percobaan %2d : sum = %d %s\n",
            r + 1, sum, sum != N ? "<-- SALAH!" : "OK");
    }

    // -------------------------------------------------------
    // BAGIAN 3: DIPERBAIKI dengan critical (benar tapi lambat)
    // -------------------------------------------------------
    printf("\n--- Dengan critical (Benar tapi Lambat) ---\n");
    for (int r = 0; r < ULANG; r++) {
        int sum = 0;

        #pragma omp parallel for num_threads(8)
        for (int i = 0; i < N; i++) {
            #pragma omp critical // Hanya satu thread yang boleh masuk ke blok kode tersebut pada satu waktu
            {
                sum += a[i];    // Aman: hanya 1 thread yang boleh akses sum
            }
        }

        printf("Percobaan %2d : sum = %d %s\n",
            r + 1, sum, sum != N ? "<-- SALAH!" : "OK");
    }

    // -------------------------------------------------------
    // BAGIAN 4: DIPERBAIKI dengan atomic (benar dan lebih cepat)
    // -------------------------------------------------------
    printf("\n--- Dengan atomic (Benar dan Lebih Cepat) ---\n");
    for (int r = 0; r < ULANG; r++) {
        int sum = 0;

        #pragma omp parallel for num_threads(8)
        for (int i = 0; i < N; i++) {
            // Operasi pada variabel dijamin tidak akan terpotong di tengah-tengah oleh thread lain. 
            // Operasi dijalankan sebagai satu kesatuan yang tidak bisa diganggu (atomik).
            #pragma omp atomic
            sum += a[i];    // Aman: operasi atomik di level hardware
        }

        printf("Percobaan %2d : sum = %d %s\n",
            r + 1, sum, sum != N ? "<-- SALAH!" : "OK");
    }

    return 0;
}