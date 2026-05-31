#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#include <omp.h>
#include <CL/cl.h>

#define N 1040

// ================================================================
// KERNEL OpenCL (string)
// ================================================================
const char *kernel_src =
"__kernel void matmul(__global const float* A,\n"
"                     __global const float* B,\n"
"                     __global       float* C,\n"
"                     const int N) {\n"
"    int row = get_global_id(0);\n"
"    int col = get_global_id(1);\n"
"    if (row < N && col < N) {\n"
"        float sum = 0.0f;\n"
"        for (int k = 0; k < N; k++)\n"
"            sum += A[row*N + k] * B[k*N + col];\n"
"        C[row*N + col] = sum;\n"
"    }\n"
"}\n";

// ================================================================
// Fungsi bantu waktu (detik)
// ================================================================
double get_time() {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return ts.tv_sec + ts.tv_nsec * 1e-9;
}

// ================================================================
// Perkalian matriks OpenMP
// ================================================================
void matmul_openmp(float *A, float *B, float *C, int n) {
    #pragma omp parallel for collapse(2) schedule(static)
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) {
            float sum = 0.0f;
            for (int k = 0; k < n; k++)
                sum += A[i*n + k] * B[k*n + j];
            C[i*n + j] = sum;
        }
    }
}

// ================================================================
// Perkalian matriks OpenCL
// ================================================================
double matmul_opencl(float *A, float *B, float *C, int n) {
    cl_int err;

    // Platform & device
    cl_platform_id platform;
    clGetPlatformIDs(1, &platform, NULL);

    cl_device_id device;
    err = clGetDeviceIDs(platform, CL_DEVICE_TYPE_GPU, 1, &device, NULL);
    if (err != CL_SUCCESS) {
        printf("  [OpenCL] GPU tidak ditemukan, memakai CPU.\n");
        clGetDeviceIDs(platform, CL_DEVICE_TYPE_CPU, 1, &device, NULL);
    } else {
        char dname[128];
        clGetDeviceInfo(device, CL_DEVICE_NAME, sizeof(dname), dname, NULL);
        printf("  [OpenCL] Device: %s\n", dname);
    }

    cl_context       ctx   = clCreateContext(NULL, 1, &device, NULL, NULL, NULL);
    cl_command_queue queue = clCreateCommandQueue(ctx, device,
                                 CL_QUEUE_PROFILING_ENABLE, NULL);

    int sz = n * n;

    // Buffer device
    cl_mem dA = clCreateBuffer(ctx, CL_MEM_READ_ONLY  | CL_MEM_COPY_HOST_PTR,
                               sizeof(float)*sz, A, NULL);
    cl_mem dB = clCreateBuffer(ctx, CL_MEM_READ_ONLY  | CL_MEM_COPY_HOST_PTR,
                               sizeof(float)*sz, B, NULL);
    cl_mem dC = clCreateBuffer(ctx, CL_MEM_WRITE_ONLY,
                               sizeof(float)*sz, NULL, NULL);

    // Build program
    cl_program prog = clCreateProgramWithSource(ctx, 1, &kernel_src, NULL, NULL);
    err = clBuildProgram(prog, 1, &device, NULL, NULL, NULL);
    if (err != CL_SUCCESS) {
        // Cetak log error build
        size_t log_size;
        clGetProgramBuildInfo(prog, device, CL_PROGRAM_BUILD_LOG, 0, NULL, &log_size);
        char *log = malloc(log_size);
        clGetProgramBuildInfo(prog, device, CL_PROGRAM_BUILD_LOG, log_size, log, NULL);
        printf("Build error:\n%s\n", log);
        free(log);
        return -1.0;
    }

    cl_kernel kernel = clCreateKernel(prog, "matmul", NULL);

    // Set argumen kernel
    clSetKernelArg(kernel, 0, sizeof(cl_mem), &dA);
    clSetKernelArg(kernel, 1, sizeof(cl_mem), &dB);
    clSetKernelArg(kernel, 2, sizeof(cl_mem), &dC);
    clSetKernelArg(kernel, 3, sizeof(int),    &n);

    // Eksekusi kernel dengan profiling event
    size_t global[2] = {(size_t)n, (size_t)n};
    size_t local[2]  = {16, 16};

    cl_event evt;
    double t0 = get_time();
    clEnqueueNDRangeKernel(queue, kernel, 2, NULL, global, local, 0, NULL, &evt);
    clWaitForEvents(1, &evt);
    double t1 = get_time();

    // Waktu murni kernel via profiling (nanosecond)
    cl_ulong t_start, t_end;
    clGetEventProfilingInfo(evt, CL_PROFILING_COMMAND_START,
                            sizeof(cl_ulong), &t_start, NULL);
    clGetEventProfilingInfo(evt, CL_PROFILING_COMMAND_END,
                            sizeof(cl_ulong), &t_end, NULL);
    double kernel_time = (t_end - t_start) * 1e-9;

    // Baca hasil
    clEnqueueReadBuffer(queue, dC, CL_TRUE, 0,
                        sizeof(float)*sz, C, 0, NULL, NULL);
    double total_time = get_time() - t0 + (t1 - t0); // transfer + kernel

    printf("  [OpenCL] Waktu  : %.6f detik\n", total_time + kernel_time);

    // Bersihkan
    clReleaseEvent(evt);
    clReleaseMemObject(dA); clReleaseMemObject(dB); clReleaseMemObject(dC);
    clReleaseKernel(kernel); clReleaseProgram(prog);
    clReleaseCommandQueue(queue); clReleaseContext(ctx);

    return total_time + kernel_time;
}

// ================================================================
// Verifikasi hasil (bandingkan dua matriks)
// ================================================================
int verify(float *ref, float *test, int n, float tol) {
    for (int i = 0; i < n*n; i++) {
        float diff = ref[i] - test[i];
        if (diff < 0) diff = -diff;
        if (diff > tol) return 0;
    }
    return 1;
}

// ================================================================
// MAIN
// ================================================================
int main() {
    int sz = N * N;

    float *A      = malloc(sizeof(float) * sz);
    float *B      = malloc(sizeof(float) * sz);
    float *C_omp  = malloc(sizeof(float) * sz);
    float *C_ocl  = malloc(sizeof(float) * sz);

    // Inisialisasi matriks
    srand(42);
    for (int i = 0; i < sz; i++) {
        A[i] = (float)rand() / RAND_MAX;
        B[i] = (float)rand() / RAND_MAX;
    }

    printf("================================================\n");
    printf("  Perbandingan Perkalian Matriks %dx%d\n", N, N);
    printf("================================================\n\n");

    // ---------- OpenMP ----------
    printf("[1] OpenMP\n");
    printf("  Thread tersedia : %d\n", omp_get_max_threads());
    double t0 = get_time();
    matmul_openmp(A, B, C_omp, N);
    double t_omp = get_time() - t0;
    printf("  Waktu           : %.6f detik\n\n", t_omp);

    // ---------- OpenCL ----------
    printf("[2] OpenCL\n");
    double t_ocl = matmul_opencl(A, B, C_ocl, N);
    printf("\n");

    // ---------- Verifikasi ----------
    int ok = verify(C_omp, C_ocl, N, 1e-3f);
    printf("Verifikasi hasil  : %s\n\n", ok ? "SAMA (OK)" : "BERBEDA (ERROR)");

    // ---------- Ringkasan ----------
    printf("================================================\n");
    printf("  RINGKASAN\n");
    printf("================================================\n");
    printf("  Ukuran matriks  : %d x %d\n", N, N);
    printf("  Waktu OpenMP    : %.6f detik\n", t_omp);
    printf("  Waktu OpenCL    : %.6f detik\n", t_ocl);
    if (t_ocl > 0)
        printf("  Speedup         : %.2fx\n", t_omp / t_ocl);
    printf("================================================\n");

    free(A); free(B); free(C_omp); free(C_ocl);
    return 0;
}