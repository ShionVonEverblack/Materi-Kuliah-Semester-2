// timing_pipeline.c
// Compile:
//   gcc -O2 -o timing_O2 timing_pipeline.c
//   gcc -O0 -o timing_O0 timing_pipeline.c

#include <stdio.h>
#include <time.h>

#define N 500000000

double sekarang_ms() {
    struct timespec t;
    clock_gettime(CLOCK_MONOTONIC, &t);
    return t.tv_sec * 1000.0 + t.tv_nsec / 1e6;
}

// Dependency chain: y butuh x, z butuh y
// Ketiga addl harus satu per satu
__attribute__((noinline))
int dengan_dependency(int a, int b, int c) {
    int x = a + b;    // langkah 1
    int y = x + c;    // langkah 2: butuh x  ← RAW
    return y;
}

// Tidak ada dependency: x dan y independen
// Dua addl pertama bisa jalan paralel di superscalar
__attribute__((noinline))
int tanpa_dependency(int a, int b, int c) {
    int x = a + b;    // tidak bergantung y
    int y = a + c;    // tidak bergantung x  ← INDEPENDEN
    return x + y;
}

int main() {
    volatile long long total;
    double t0, t1;

    // ── Kasus 1: dengan dependency chain, O0
    total = 0;
    t0 = sekarang_ms();
    for (int i = 0; i < N; i++)
        total += dengan_dependency(i, i+1, i+2);
    t1 = sekarang_ms();
    printf("Dengan dependency : %7.1f ms\n", t1 - t0);

    // ── Kasus 2: tanpa dependency, O0
    total = 0;
    t0 = sekarang_ms();
    for (int i = 0; i < N; i++)
        total += tanpa_dependency(i, i+1, i+2);
    t1 = sekarang_ms();
    printf("Tanpa dependency  : %7.1f ms\n", t1 - t0);

    return 0;
}