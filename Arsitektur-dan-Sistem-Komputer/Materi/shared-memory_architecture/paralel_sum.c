#include <stdio.h>
#include <math.h>
#include <stdlib.h>
#include <omp.h>

#define N 100000000
#define NUM_THREADS 4

void compute_parallel(double *result, int n) {
    #pragma omp parallel for schedule(static) num_threads(NUM_THREADS)
    for (int i = 0; i < n; i++) {
        result[i] = (double)i * 3.14159 + sin(i);
    }
}

int main() {
    double *result = (double *)malloc(N * sizeof(double));

    printf("=== Eksekusi PARALEL ===\n");
    printf("Jumlah elemen : %d\n", N);
    printf("Ukuran memori : %.2f MB\n", (double)(N * sizeof(double)) / (1024 * 1024));
    printf("Jumlah thread : %d\n\n", NUM_THREADS);

    double t_start = omp_get_wtime();
    compute_parallel(result, N);
    double t_end = omp_get_wtime();

    printf("Waktu eksekusi: %.6f detik\n", t_end - t_start);

    printf("\n--- Sampel Hasil (index 0-4) ---\n");
    for (int i = 0; i < 5; i++) {
        printf("result[%d] = %.6f\n", i, result[i]);
    }

    free(result);
    return 0;
}