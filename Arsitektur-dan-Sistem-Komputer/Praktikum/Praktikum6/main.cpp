#define CL_HPP_TARGET_OPENCL_VERSION 300

#include <CL/opencl.hpp>
#include <iostream>
#include <vector>

using namespace std;

int main() {
  vector<cl::Platform> platforms;
  cl::Platform::get(&platforms);

  if (platforms.empty()) {
    cerr << "No OpenCL platforms found. Check your drivers!\n";
    return -1;
  }

  cout << "OpenCL Platforms Found: " << platforms.size() << "\n\n";

  for (const auto &platform : platforms) {
    cout << "Platform: " << platform.getInfo<CL_PLATFORM_NAME>() << "\n";
    cout << "Vendor:   " << platform.getInfo<CL_PLATFORM_VENDOR>() << "\n";

    vector<cl::Device> devices;
    platform.getDevices(CL_DEVICE_TYPE_ALL, &devices);
    cout << "Devices:  " << devices.size() << "\n\n";
  }

  return 0;
}