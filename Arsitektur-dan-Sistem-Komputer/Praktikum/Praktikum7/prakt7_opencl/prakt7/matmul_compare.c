#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <omp.h>
#include <CL/cl.h>

#define N 2048 /* Ukuran matriks NxN */

/* Hitung waktu dalam detik */
double get_time() {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return ts.tv_sec + ts.tv_nsec * 1e-9;
}

char* read_kernel_source(const char* filename, size_t* length) {
    FILE* f = fopen(filename, "r");
    if (!f) { perror("Gagal membuka kernel"); exit(1); }
    fseek(f, 0, SEEK_END); *length = ftell(f); rewind(f);
    char* src = (char*)malloc(*length + 1);
    fread(src, 1, *length, f); src[*length] = '\0';
    fclose(f); return src;
}

/* Perkalian matriks dengan OpenMP */
void matmul_openmp(float* A, float* B, float* C, int n) {
    #pragma omp parallel for collapse(2)
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) {
            float sum = 0.0f;
            for (int k = 0; k < n; k++) {
                sum += A[i*n + k] * B[k*n + j];
            }
            C[i*n + j] = sum;
        }
    }
}

int main() {
    int sz = N * N;
    float *A      = malloc(sizeof(float) * sz);
    float *B      = malloc(sizeof(float) * sz);
    float *C_omp  = malloc(sizeof(float) * sz);
    float *C_ocl  = malloc(sizeof(float) * sz);

    /* Inisialisasi matriks */
    for (int i = 0; i < sz; i++) {
        A[i] = (float)(i % 100) * 0.01f;
        B[i] = (float)((i + 1) % 100) * 0.01f;
    }

    /* ===== OpenMP ===== */
    printf("Menjalankan perkalian matriks %dx%d...\n", N, N);
    double t0 = get_time();
    matmul_openmp(A, B, C_omp, N);
    double t_omp = get_time() - t0;
    printf("[OpenMP] Waktu: %.4f detik\n", t_omp);

    /* ===== OpenCL ===== */
    cl_platform_id platform;
    clGetPlatformIDs(1, &platform, NULL);

    cl_device_id device;
    cl_int err = clGetDeviceIDs(platform, CL_DEVICE_TYPE_GPU, 1, &device, NULL);
    if (err != CL_SUCCESS) {
        printf("GPU tidak ditemukan, pakai CPU untuk OpenCL.\n");
        clGetDeviceIDs(platform, CL_DEVICE_TYPE_CPU, 1, &device, NULL);
    }

    /* Cetak nama device yang digunakan */
    char device_name[256];
    clGetDeviceInfo(device, CL_DEVICE_NAME, sizeof(device_name), device_name, NULL);
    printf("[OpenCL] Menggunakan device: %s\n", device_name);

    cl_context ctx       = clCreateContext(NULL, 1, &device, NULL, NULL, NULL);
    cl_command_queue q   = clCreateCommandQueue(ctx, device, 0, NULL);

    cl_mem dA = clCreateBuffer(ctx, CL_MEM_READ_ONLY|CL_MEM_COPY_HOST_PTR,
                               sizeof(float)*sz, A, NULL);
    cl_mem dB = clCreateBuffer(ctx, CL_MEM_READ_ONLY|CL_MEM_COPY_HOST_PTR,
                               sizeof(float)*sz, B, NULL);
    cl_mem dC = clCreateBuffer(ctx, CL_MEM_WRITE_ONLY,
                               sizeof(float)*sz, NULL, NULL);

    size_t src_len;
    char* src = read_kernel_source("matmul.cl", &src_len);
    cl_program prog = clCreateProgramWithSource(ctx, 1,
                          (const char**)&src, &src_len, NULL);

    cl_int build_err = clBuildProgram(prog, 1, &device, NULL, NULL, NULL);
    if (build_err != CL_SUCCESS) {
        size_t log_size;
        clGetProgramBuildInfo(prog, device, CL_PROGRAM_BUILD_LOG, 0, NULL, &log_size);
        char* log = malloc(log_size);
        clGetProgramBuildInfo(prog, device, CL_PROGRAM_BUILD_LOG, log_size, log, NULL);
        fprintf(stderr, "Build error:\n%s\n", log);
        free(log); exit(1);
    }
    free(src);

    cl_kernel kernel = clCreateKernel(prog, "matmul", NULL);
    int n = N;
    clSetKernelArg(kernel, 0, sizeof(cl_mem), &dA);
    clSetKernelArg(kernel, 1, sizeof(cl_mem), &dB);
    clSetKernelArg(kernel, 2, sizeof(cl_mem), &dC);
    clSetKernelArg(kernel, 3, sizeof(int),    &n);

    size_t global[2] = {N, N};
    size_t local[2]  = {16, 16};

    /* Ukur waktu OpenCL termasuk transfer data */
    double t1 = get_time();
    clEnqueueNDRangeKernel(q, kernel, 2, NULL, global, local, 0, NULL, NULL);
    clFinish(q);
    clEnqueueReadBuffer(q, dC, CL_TRUE, 0,
                        sizeof(float)*sz, C_ocl, 0, NULL, NULL);
    double t_ocl = get_time() - t1;
    printf("[OpenCL] Waktu: %.4f detik\n", t_ocl);

    /* Verifikasi hasil */
    float max_err = 0.0f;
    for (int i = 0; i < sz; i++) {
        float e = C_omp[i] - C_ocl[i];
        if (e < 0) e = -e;
        if (e > max_err) max_err = e;
    }
    printf("\nVerifikasi: max perbedaan = %e\n", max_err);

    /* Tampilkan ringkasan perbandingan */
    printf("\n===== RINGKASAN PERBANDINGAN =====\n");
    printf("Ukuran matriks : %d x %d\n", N, N);
    printf("Waktu OpenMP   : %.4f detik\n", t_omp);
    printf("Waktu OpenCL   : %.4f detik\n", t_ocl);
    if (t_ocl > 0)
        printf("Speedup        : %.2fx\n", t_omp / t_ocl);

    /* Bersihkan resource */
    clReleaseMemObject(dA); clReleaseMemObject(dB); clReleaseMemObject(dC);
    clReleaseKernel(kernel); clReleaseProgram(prog);
    clReleaseCommandQueue(q); clReleaseContext(ctx);
    free(A); free(B); free(C_omp); free(C_ocl);
    return 0;
}
