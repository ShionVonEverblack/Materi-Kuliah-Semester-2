#include <stdio.h>
#include <math.h>
#include <stdlib.h>
#include <omp.h>

#define N 100000000
#define SERIAL_FRACTION 0.0   // % kode bersifat serial

void compute_parallel(double *result, int n, int serial_n) {
    // Bagian SERIAL
    for (int i = 0; i < serial_n; i++) {
        result[i] = sqrt((double)i * 3.14159);
    }

    // Bagian PARALEL
    #pragma omp parallel for schedule(static)
    for (int i = serial_n; i < n; i++) {
        result[i] = sqrt((double)i * 3.14159);
    }
}

int main() {
    double *result = (double *)malloc(N * sizeof(double));

    int serial_n = (int)(N * SERIAL_FRACTION);

    // Daftar jumlah thread yang akan diuji
    int thread_list[] = {1, 2, 4, 8, 16};
    int num_tests = sizeof(thread_list) / sizeof(thread_list[0]);

    double times[16];       // simpan waktu tiap percobaan
    double t_base = 0.0;    // waktu referensi (1 thread)

    printf("=== Benchmark Stagnan (Hukum Amdahl) ===\n");
    printf("Jumlah elemen   : %d\n", N);
    printf("Bagian serial   : %.0f%%\n", SERIAL_FRACTION * 100);
    printf("Bagian paralel  : %.0f%%\n", (1.0 - SERIAL_FRACTION) * 100);
    printf("Ukuran memori   : %.2f MB\n\n", (double)(N * sizeof(double)) / (1024 * 1024));

    printf("%-10s %-16s %-12s %-12s\n", "Thread", "Waktu (detik)", "Speedup", "Status");
    printf("%-10s %-16s %-12s %-12s\n", "------", "-------------", "-------", "------");

    for (int t = 0; t < num_tests; t++) {
        int num_threads = thread_list[t];
        omp_set_num_threads(num_threads);

        double t_start = omp_get_wtime();
        compute_parallel(result, N, serial_n);
        double t_end = omp_get_wtime();

        double elapsed = t_end - t_start;
        times[t] = elapsed;

        // Simpan waktu 1 thread sebagai baseline
        if (t == 0) t_base = elapsed;

        double speedup = t_base / elapsed;

        // Tentukan status berdasarkan peningkatan dari thread sebelumnya
        char status[32];
        if (t == 0) {
            snprintf(status, sizeof(status), "baseline");
        } else {
            double improvement = times[t-1] / elapsed;
            if (improvement < 1.05) {
                snprintf(status, sizeof(status), "STAGNAN");
            } else {
                snprintf(status, sizeof(status), "meningkat");
            }
        }

        printf("%-10d %-16.6f %-12.2f %-12s\n", num_threads, elapsed, speedup, status);
    }

    // Hitung speedup teoritis Hukum Amdahl
    printf("\n--- Speedup Teoritis (Hukum Amdahl) ---\n");
    printf("Rumus: S = 1 / (P_serial + P_paralel / N_thread)\n\n");
    printf("%-10s %-20s %-20s\n", "Thread", "Speedup Aktual", "Speedup Teoritis");
    printf("%-10s %-20s %-20s\n", "------", "--------------", "----------------");

    for (int t = 0; t < num_tests; t++) {
        int n = thread_list[t];
        double speedup_aktual   = t_base / times[t];
        double speedup_teoritis = 1.0 / (SERIAL_FRACTION + (1.0 - SERIAL_FRACTION) / n);
        printf("%-10d %-20.2f %-20.2f\n", n, speedup_aktual, speedup_teoritis);
    }

    free(result);
    return 0;
}