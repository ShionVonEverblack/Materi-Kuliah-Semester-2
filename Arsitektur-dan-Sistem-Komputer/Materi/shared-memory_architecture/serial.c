#include <stdio.h>
#include <math.h>
#include <stdlib.h>
#include <omp.h>

#define N 100000000

void compute_serial(double *result, int n) {
    for (int i = 0; i < n; i++) {
        result[i] = sqrt((double)i * 3.14159);
    }
}

int main() {
    double *result = (double *)malloc(N * sizeof(double));
    if (result == NULL) {
        fprintf(stderr, "ERROR: Gagal mengalokasikan memori heap!\n");
        return 1;
    }

    printf("=== Eksekusi SERIAL ===\n");
    printf("Jumlah elemen : %d\n", N);
    printf("Ukuran memori : %.2f MB\n", (double)(N * sizeof(double)) / (1024 * 1024));

    double t_start = omp_get_wtime();
    compute_serial(result, N);
    double t_end = omp_get_wtime();

    printf("Waktu eksekusi: %.6f detik\n", t_end - t_start);

    printf("\n--- Sampel Hasil (index 0-4) ---\n");
    for (int i = 0; i < 5; i++) {
        printf("result[%d] = %.6f\n", i, result[i]);
    }

    free(result);
    return 0;
}