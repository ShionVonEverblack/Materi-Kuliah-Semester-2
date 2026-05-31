cmake_minimum_required(VERSION 3.15)
project(OpenCLTest)

# Find the OpenCL package provided by vcpkg
find_package(OpenCL REQUIRED)

add_executable(main main.cpp)

# Link the library
target_link_libraries(main PRIVATE OpenCL::OpenCL)