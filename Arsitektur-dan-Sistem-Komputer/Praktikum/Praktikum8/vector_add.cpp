#include <CL/cl.h>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <omp.h>
#include <sstream>
#include <vector>

using namespace std;

string readKernelFile(const char *filename) {
  ifstream file(filename);
  if (!file.is_open()) {
    cerr << "Error: Failed to load kernel file '" << filename << "'\n";
    exit(1);
  }
  stringstream buffer;
  buffer << file.rdbuf();
  return buffer.str();
}

int main(int argc, char *argv[]) {
  int N = 1024;
  if (argc > 1) {
    N = atoi(argv[1]);
  }

  double total_start = omp_get_wtime();

  vector<int> A(N), B(N), C(N);
  for (int i = 0; i < N; i++) {
    A[i] = i;
    B[i] = i * 2;
  }

  string kernelCode = readKernelFile("vector.cl");
  const char *kernelSource = kernelCode.c_str();

  cl_platform_id platform;
  cl_device_id device;
  cl_context context;
  cl_command_queue queue;

  clGetPlatformIDs(1, &platform, NULL);
  clGetDeviceIDs(platform, CL_DEVICE_TYPE_GPU, 1, &device, NULL);
  context = clCreateContext(NULL, 1, &device, NULL, NULL, NULL);
  queue = clCreateCommandQueue(context, device, 0, NULL);

  cl_mem bufferA =
      clCreateBuffer(context, CL_MEM_READ_ONLY | CL_MEM_COPY_HOST_PTR,
                     sizeof(int) * N, A.data(), NULL);
  cl_mem bufferB =
      clCreateBuffer(context, CL_MEM_READ_ONLY | CL_MEM_COPY_HOST_PTR,
                     sizeof(int) * N, B.data(), NULL);
  cl_mem bufferC =
      clCreateBuffer(context, CL_MEM_WRITE_ONLY, sizeof(int) * N, NULL, NULL);

  cl_program program =
      clCreateProgramWithSource(context, 1, &kernelSource, NULL, NULL);
  clBuildProgram(program, 0, NULL, NULL, NULL, NULL);
  cl_kernel kernel = clCreateKernel(program, "vector_add", NULL);

  clSetKernelArg(kernel, 0, sizeof(cl_mem), &bufferA);
  clSetKernelArg(kernel, 1, sizeof(cl_mem), &bufferB);
  clSetKernelArg(kernel, 2, sizeof(cl_mem), &bufferC);

  size_t globalSize = N;
  clEnqueueNDRangeKernel(queue, kernel, 1, NULL, &globalSize, NULL, 0, NULL,
                         NULL);
  clFinish(queue);

  clEnqueueReadBuffer(queue, bufferC, CL_TRUE, 0, sizeof(int) * N, C.data(), 0,
                      NULL, NULL);

  double omp_start = omp_get_wtime();

  int maxValue = C[0];
  int maxIndex = 0;

#pragma omp parallel
  {
    int localMax = maxValue;
    int localIndex = maxIndex;

#pragma omp for
    for (int i = 0; i < N; i++) {
      if (C[i] > localMax) {
        localMax = C[i];
        localIndex = i;
      }
    }

#pragma omp critical
    {
      if (localMax > maxValue) {
        maxValue = localMax;
        maxIndex = localIndex;
      }
    }
  }

  double omp_end = omp_get_wtime();

  clReleaseMemObject(bufferA);
  clReleaseMemObject(bufferB);
  clReleaseMemObject(bufferC);
  clReleaseKernel(kernel);
  clReleaseProgram(program);
  clReleaseCommandQueue(queue);
  clReleaseContext(context);

  double total_end = omp_get_wtime();

  cout << "--- Hasil Eksekusi untuk N = " << N << " ---\n";
  cout << "Nilai maksimum : " << maxValue << " (di index " << maxIndex << ")\n";
  cout << "Waktu OpenMP   : " << (omp_end - omp_start) << " detik\n";
  cout << "Waktu Total    : " << (total_end - total_start) << " detik\n\n";

  return 0;
}
