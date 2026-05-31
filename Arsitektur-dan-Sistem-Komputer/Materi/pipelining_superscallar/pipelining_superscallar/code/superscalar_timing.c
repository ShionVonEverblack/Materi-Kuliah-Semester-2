// unroll_timing.c
// Compile:
//   gcc -O2 -o unroll unroll_timing.c

#include <stdio.h>
#include <time.h>
#include <stdlib.h>

#define N   100000000   // 100 juta elemen
#define REP 5           // ulangi 5 kali

double sekarang_ms() {
    struct timespec t;
    clock_gettime(CLOCK_MONOTONIC, &t);
    return t.tv_sec * 1000.0 + t.tv_nsec / 1e6;
}

// ── Versi 1: satu akumulator — dependency chain pada sum
__attribute__((noinline))
long long sum_normal(int *arr, int n) {
    long long sum = 0;
    for (int i = 0; i < n; i++)
        sum += arr[i];   // setiap iterasi butuh sum sebelumnya
    return sum;
}

// ── Versi 2: empat akumulator independen — ILP tinggi
__attribute__((noinline))
long long sum_unroll4(int *arr, int n) {
    long long s0=0, s1=0, s2=0, s3=0;
    int i;
    for (i = 0; i <= n-4; i += 4) {
        s0 += arr[i+0];   // independen dari s1, s2, s3
        s1 += arr[i+1];   // independen dari s0, s2, s3
        s2 += arr[i+2];   // independen dari s0, s1, s3
        s3 += arr[i+3];   // independen dari s0, s1, s2
    }
    for (; i < n; i++) s0 += arr[i];
    return s0 + s1 + s2 + s3;
}

// ── Versi 3: delapan akumulator — maksimalkan pipeline FPU
__attribute__((noinline))
long long sum_unroll8(int *arr, int n) {
    long long s0=0,s1=0,s2=0,s3=0,s4=0,s5=0,s6=0,s7=0;
    int i;
    for (i = 0; i <= n-8; i += 8) {
        s0 += arr[i+0];
        s1 += arr[i+1];
        s2 += arr[i+2];
        s3 += arr[i+3];
        s4 += arr[i+4];
        s5 += arr[i+5];
        s6 += arr[i+6];
        s7 += arr[i+7];
    }
    for (; i < n; i++) s0 += arr[i];
    return (s0+s1)+(s2+s3)+(s4+s5)+(s6+s7);
}

int main() {
    // Siapkan array dengan nilai acak
    int *arr = (int*)malloc(N * sizeof(int));
    for (int i = 0; i < N; i++)
        arr[i] = i % 100;

    double t0, t1, total_ms;
    long long hasil;

    // ── Versi normal
    total_ms = 0;
    for (int r = 0; r < REP; r++) {
        t0 = sekarang_ms();
        hasil = sum_normal(arr, N);
        t1 = sekarang_ms();
        total_ms += t1 - t0;
    }
    printf("Normal  (1 akum) : %6.1f ms  hasil=%lld\n",
           total_ms/REP, hasil);

    // ── Versi unroll 4x
    total_ms = 0;
    for (int r = 0; r < REP; r++) {
        t0 = sekarang_ms();
        hasil = sum_unroll4(arr, N);
        t1 = sekarang_ms();
        total_ms += t1 - t0;
    }
    printf("Unroll4 (4 akum) : %6.1f ms  hasil=%lld\n",
           total_ms/REP, hasil);

    // ── Versi unroll 8x
    total_ms = 0;
    for (int r = 0; r < REP; r++) {
        t0 = sekarang_ms();
        hasil = sum_unroll8(arr, N);
        t1 = sekarang_ms();
        total_ms += t1 - t0;
    }
    printf("Unroll8 (8 akum) : %6.1f ms  hasil=%lld\n",
           total_ms/REP, hasil);

    free(arr);
    return 0;
}