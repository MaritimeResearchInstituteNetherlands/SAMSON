project(SamsonCLI LANGUAGES CXX)

# Create CLI
add_executable(SamsonCLI main.cpp)
target_link_libraries(SamsonCLI sip)

# Define version header
configure_file("${CMAKE_CURRENT_SOURCE_DIR}/Version.h.in" "${CMAKE_CURRENT_BINARY_DIR}/Version.h" @ONLY)
target_include_directories(SamsonCLI PRIVATE "${CMAKE_CURRENT_BINARY_DIR}")