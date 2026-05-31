#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <CL/cl.h>

#define N 256

/* Membaca file kernel dari disk */
char* read_kernel_source(const char* filename, size_t* length) {
    FILE* f = fopen(filename, "r");
    if (!f) { perror("Gagal membuka file kernel"); exit(1); }
    fseek(f, 0, SEEK_END);
    *length = ftell(f);
    rewind(f);
    char* source = (char*)malloc(*length + 1);
    fread(source, 1, *length, f);
    source[*length] = '\0';
    fclose(f);
    return source;
}

int main() {
    /* --- Persiapan data host --- */
    float A[N], B[N], C[N];
    for (int i = 0; i < N; i++) { A[i] = i * 1.0f; B[i] = i * 2.0f; }

    /* --- Langkah 1: Dapatkan platform --- */
    cl_platform_id platform;
    clGetPlatformIDs(1, &platform, NULL);

    /* --- Langkah 2: Dapatkan device GPU --- */
    cl_device_id device;
    cl_int err = clGetDeviceIDs(platform, CL_DEVICE_TYPE_GPU, 1, &device, NULL);
    if (err != CL_SUCCESS) {
        printf("GPU tidak ditemukan, mencoba CPU...\n");
        clGetDeviceIDs(platform, CL_DEVICE_TYPE_CPU, 1, &device, NULL);
    }

    /* Cetak nama device yang digunakan */
    char device_name[256];
    clGetDeviceInfo(device, CL_DEVICE_NAME, sizeof(device_name), device_name, NULL);
    printf("Menggunakan device: %s\n", device_name);

    /* --- Langkah 3: Buat context --- */
    cl_context context = clCreateContext(NULL, 1, &device, NULL, NULL, NULL);

    /* --- Langkah 4: Buat command queue --- */
    cl_command_queue queue = clCreateCommandQueue(context, device, 0, NULL);

    /* --- Langkah 5: Buat buffer memori di device --- */
    cl_mem bufA = clCreateBuffer(context, CL_MEM_READ_ONLY | CL_MEM_COPY_HOST_PTR,
                                 sizeof(float)*N, A, NULL);
    cl_mem bufB = clCreateBuffer(context, CL_MEM_READ_ONLY | CL_MEM_COPY_HOST_PTR,
                                 sizeof(float)*N, B, NULL);
    cl_mem bufC = clCreateBuffer(context, CL_MEM_WRITE_ONLY,
                                 sizeof(float)*N, NULL, NULL);

    /* --- Langkah 6-7: Baca dan kompilasi kernel --- */
    size_t src_len;
    char* src = read_kernel_source("vector_add.cl", &src_len);
    cl_program program = clCreateProgramWithSource(context, 1,
                             (const char**)&src, &src_len, NULL);

    cl_int build_err = clBuildProgram(program, 1, &device, NULL, NULL, NULL);
    if (build_err != CL_SUCCESS) {
        size_t log_size;
        clGetProgramBuildInfo(program, device, CL_PROGRAM_BUILD_LOG, 0, NULL, &log_size);
        char* log = malloc(log_size);
        clGetProgramBuildInfo(program, device, CL_PROGRAM_BUILD_LOG, log_size, log, NULL);
        fprintf(stderr, "Build error:\n%s\n", log);
        free(log); exit(1);
    }
    free(src);

    /* --- Langkah 8-9: Buat kernel dan set argumen --- */
    cl_kernel kernel = clCreateKernel(program, "vector_add", NULL);
    int n = N;
    clSetKernelArg(kernel, 0, sizeof(cl_mem), &bufA);
    clSetKernelArg(kernel, 1, sizeof(cl_mem), &bufB);
    clSetKernelArg(kernel, 2, sizeof(cl_mem), &bufC);
    clSetKernelArg(kernel, 3, sizeof(int),    &n);

    /* --- Langkah 10: Eksekusi kernel --- */
    size_t global_size = N;
    clEnqueueNDRangeKernel(queue, kernel, 1, NULL,
                           &global_size, NULL, 0, NULL, NULL);
    clFinish(queue);

    /* --- Langkah 11: Baca hasil dari device --- */
    clEnqueueReadBuffer(queue, bufC, CL_TRUE, 0,
                        sizeof(float)*N, C, 0, NULL, NULL);

    /* --- Verifikasi hasil --- */
    int ok = 1;
    for (int i = 0; i < N; i++) {
        if (C[i] != A[i] + B[i]) { ok = 0; break; }
    }
    printf("Hasil: %s\n", ok ? "BENAR" : "ADA KESALAHAN");
    printf("Contoh: C[10] = %.1f (harusnya %.1f)\n",
           C[10], A[10]+B[10]);

    /* --- Langkah 12: Bersihkan resource --- */
    clReleaseMemObject(bufA); clReleaseMemObject(bufB); clReleaseMemObject(bufC);
    clReleaseKernel(kernel); clReleaseProgram(program);
    clReleaseCommandQueue(queue); clReleaseContext(context);
    return 0;
}
