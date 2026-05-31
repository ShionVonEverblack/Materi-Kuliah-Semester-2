#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#include <CL/cl.h>

// === KERNEL (string) ===
const char* src =
  "__kernel void vector_add("
  "  __global const float* A,"
  "  __global const float* B,"
  "  __global float* C, int n) {"
  "  int i = get_global_id(0);"
  "  if (i < n) C[i] = A[i] + B[i];"
  "}";

int main() {
  int n = 50;
  float A[50], B[50], C[50];

  for (int i = 0; i < n; i++) {
      A[i] = i + 1;
      B[i] = (i + 1) * 10;
  }

  // 1. Platform & Device
  // cl_platform_id plt; clGetPlatformIDs(1,&plt,NULL);
  // cl_device_id   dev; clGetDeviceIDs(plt,CL_DEVICE_TYPE_GPU,1,&dev,NULL);

  cl_platform_id plt; clGetPlatformIDs(1,&plt,NULL);
  cl_int err;
  cl_device_id dev;
  err = clGetDeviceIDs(plt, CL_DEVICE_TYPE_GPU, 1, &dev, NULL);
  if (err != CL_SUCCESS) {
      printf("  [OpenCL] GPU tidak ditemukan, memakai CPU.\n");
      clGetDeviceIDs(plt, CL_DEVICE_TYPE_CPU, 1, &dev, NULL);
  } else {
      char dname[128];
      clGetDeviceInfo(dev, CL_DEVICE_NAME, sizeof(dname), dname, NULL);
      printf("  [OpenCL] Device: %s\n", dname);
  }  

  // 2. Context & Queue
  cl_context       ctx   = clCreateContext(NULL,1,&dev,NULL,NULL,NULL);
  cl_command_queue queue = clCreateCommandQueue(ctx,dev,0,NULL);

  // 3. Buffer
  size_t bytes = n*sizeof(float);
  cl_mem dA=clCreateBuffer(ctx,CL_MEM_READ_ONLY|CL_MEM_COPY_HOST_PTR,bytes,A,NULL);
  cl_mem dB=clCreateBuffer(ctx,CL_MEM_READ_ONLY|CL_MEM_COPY_HOST_PTR,bytes,B,NULL);
  cl_mem dC=clCreateBuffer(ctx,CL_MEM_WRITE_ONLY,bytes,NULL,NULL);

  // 4. Kompilasi kernel
  cl_program prog=clCreateProgramWithSource(ctx,1,&src,NULL,NULL);
  clBuildProgram(prog,1,&dev,NULL,NULL,NULL);
  cl_kernel ker=clCreateKernel(prog,"vector_add",NULL);
  clSetKernelArg(ker,0,sizeof(cl_mem),&dA);
  clSetKernelArg(ker,1,sizeof(cl_mem),&dB);
  clSetKernelArg(ker,2,sizeof(cl_mem),&dC);
  clSetKernelArg(ker,3,sizeof(int),&n);

  // 5. Jalankan dan baca hasil
  size_t global=n;
  clEnqueueNDRangeKernel(queue,ker,1,NULL,&global,NULL,0,NULL,NULL);
  clEnqueueReadBuffer(queue,dC,CL_TRUE,0,bytes,C,0,NULL,NULL);

  for (int i = 0; i < n; i++) {
    printf("%f ", C[i]);
  }

  // 6. Cleanup
  clReleaseMemObject(dA); clReleaseMemObject(dB); clReleaseMemObject(dC);
  clReleaseKernel(ker); clReleaseProgram(prog);
  clReleaseCommandQueue(queue); clReleaseContext(ctx);
}
