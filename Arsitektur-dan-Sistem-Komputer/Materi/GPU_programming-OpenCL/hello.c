#include <stdio.h>
#include <CL/cl.h>

int main() {
    cl_platform_id platform;
    cl_device_id device;
    char name[128];

    // Dapatkan platform
    cl_int err = clGetPlatformIDs(1, &platform, NULL);
    if (err != CL_SUCCESS) {
        printf("Gagal mendapatkan platform: %d\n", err);
        return 1;
    }

    // Coba GPU dulu, kalau tidak ada pakai CPU
    err = clGetDeviceIDs(platform, CL_DEVICE_TYPE_GPU, 1, &device, NULL);
    if (err != CL_SUCCESS) {
        printf("GPU tidak ditemukan, mencoba CPU...\n");
        err = clGetDeviceIDs(platform, CL_DEVICE_TYPE_CPU, 1, &device, NULL);
        if (err != CL_SUCCESS) {
            printf("Tidak ada device OpenCL ditemukan: %d\n", err);
            return 1;
        }
    }

    // Cetak info platform
    clGetPlatformInfo(platform, CL_PLATFORM_NAME, sizeof(name), name, NULL);
    printf("Platform : %s\n", name);

    // Cetak info device
    clGetDeviceInfo(device, CL_DEVICE_NAME, sizeof(name), name, NULL);
    printf("Device   : %s\n", name);

    cl_uint compute_units;
    clGetDeviceInfo(device, CL_DEVICE_MAX_COMPUTE_UNITS,
                    sizeof(compute_units), &compute_units, NULL);
    printf("Compute units : %u\n", compute_units);

    size_t max_workgroup;
    clGetDeviceInfo(device, CL_DEVICE_MAX_WORK_GROUP_SIZE,
                    sizeof(max_workgroup), &max_workgroup, NULL);
    printf("Max work-group size : %zu\n", max_workgroup);

    cl_ulong mem_size;
    clGetDeviceInfo(device, CL_DEVICE_GLOBAL_MEM_SIZE,
                    sizeof(mem_size), &mem_size, NULL);
    printf("Global memory : %llu MB\n", (unsigned long long)mem_size / (1024*1024));

    printf("\nHello, OpenCL! Instalasi berhasil.\n");
    return 0;
}