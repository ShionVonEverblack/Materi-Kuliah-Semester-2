### Test file (`main.cpp`)

- Make sure the name of the cpp files is "main.cpp"
```cpp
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
```

---

### 1. Arch Linux

**How to Install:**

1. Install the ICD loader, C++ headers, and diagnostic tool:
   ```bash
   sudo pacman -S ocl-icd opencl-headers opencl-clhpp clinfo
   ```
2. Install the hardware-specific runtime (NVIDIA, AMD, or Intel)

**How to Run:**
Use `g++` or `clang++` to compile, linking the OpenCL library.

```bash
g++ main.cpp -lOpenCL -o opencl_test
./opencl_test
```

---

### 2. Ubuntu / Debian Linux

**How to Install:**

1. Install the development packages and C++ headers:
   ```bash
   sudo apt update
   sudo apt install ocl-icd-opencl-dev opencl-clhpp-headers clinfo
   ```
2. Install the hardware-specific runtime (NVIDIA, AMD, or Intel)

**How to Run:**

```bash
g++ main.cpp -lOpenCL -o opencl_test
./opencl_test
```

---

### 3. Windows

**Make sure already install driver graphic cards (GPU)**

**Things that need to prepare**
1. Already install Git on your laptop
by this link: https://git-scm.com/install/windows
2. Already install the "Build tools for Visual Studio 2026"
by this link: https://visualstudio.microsoft.com/downloads/
3. Already install the visual studio "Desktop Development with C++" 

**How to Install:**

- **Preparation**
1. Install vcpkg by this link "https://learn.microsoft.com/en-us/vcpkg/get_started/get-started?pivots=shell-powershell"

- Make sure only following the  "1- Set up vcpkg" steps.

2. Create new environment variables for the vcpkg by setting "vcpkg" as the Variable Name and "C:\Users\HP\vcpkg (Directory to the vcpkg installation folder)"  as the Variable Values.

- **Installation**
1. **Runtime:** Install your standard GPU drivers from NVIDIA, AMD, or Intel. The OpenCL runtime is included automatically.

2. **Headers:** Open a terminal and use `.\vcpkg` to pull the modern C++ headers:

```powershell
.\vcpkg install opencl
.\vcpkg integrate install
```

**How to Run:**

1. Make CMakeLists.txt:

2. Fill the CMakeLists.txt file by this code 
- Content of the CMakeLists.txt below 
```cmake
cmake_minimum_required(VERSION 3.15)
project(OpenCLTest)

find_package(OpenCL REQUIRED)

add_executable(main main.cpp)

target_link_libraries(main PRIVATE OpenCL::OpenCL)
```

3. Generate and build;
- find & open Developer Powershell for VS to run this command below:

```bash

1. cd path\to\your\project (For example: cd C:\opencl-program\test1)
2. cmake -S . -B build -DCMAKE_TOOLCHAIN_FILE=C:\Users\HP\vcpkg\scripts\buildsystems\vcpkg.cmake
3. cmake --build build
4. .\build\Debug\main.exe

```

---

### 4. macOS

Apple natively bundles OpenCL as a system framework. You do not need to download external headers or ICD loaders.

**How to Install:**

- No installation required. The framework is built into the OS.

**How to Run:**
Instead of linking a `.so` or `.lib` file, you link the entire Apple framework using `clang++`.

```bash
clang++ main.cpp -framework OpenCL -o opencl_test
./opencl_test
```

_(Note: macOS freezes its OpenCL support at version 1.2. If you are compiling on a Mac, you must change `#define CL_HPP_TARGET_OPENCL_VERSION 300` to `120` in your `main.cpp` file)._
OpenCL.md
3 KB