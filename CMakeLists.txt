cmake_minimum_required(VERSION 3.27)
set (CMAKE_CXX_STANDARD 20)

if(POLICY CMP0167)
  # vcpkg does not supply a boost-config; by setting CMP0167,
  # we suppress the warnings
  cmake_policy(SET CMP0167 OLD)
endif()

string(REGEX REPLACE "\\\\" "/" VCPKG_REPOSITORY $ENV{VCPKG_ROOT})

configure_file("${CMAKE_CURRENT_SOURCE_DIR}/vcpkg-configuration.json.in" "${CMAKE_CURRENT_SOURCE_DIR}/vcpkg-configuration.json" @ONLY)

project(SAMSON LANGUAGES CXX)

enable_testing()

# Install direction
set(CMAKE_INSTALL_PREFIX "${SAMSON_BINARY_DIR}/install/")
set(CMAKE_LIBRARY_OUTPUT_DIRECTORY "${CMAKE_INSTALL_PREFIX}/bin/$<CONFIG>")
set(CMAKE_RUNTIME_OUTPUT_DIRECTORY "${CMAKE_INSTALL_PREFIX}/bin/$<CONFIG>")

# Samson specific cmake utilities for defining modules
include(${CMAKE_CURRENT_SOURCE_DIR}/cmake/SamsonUtils.cmake)
include(${CMAKE_CURRENT_SOURCE_DIR}/cmake/SamsonModule.cmake)

#External packages
set(Boost_NO_WARN_NEW_VERSIONS 1)
find_package(Boost 1.83.0 REQUIRED COMPONENTS serialization)
find_package(shapelib CONFIG REQUIRED)
find_package(yaml-cpp REQUIRED)

# Configure version
set(SAMSON_VERSION_YEAR     2026 CACHE STRING "SAMSON software version year" FORCE)
set(SAMSON_VERSION_INC         1 CACHE STRING "SAMSON software version increment" FORCE)
if (NOT DEFINED SAMSON_VERSION_TYPE)
	set(SAMSON_VERSION_TYPE  develop CACHE STRING "Samson build version" FORCE)
endif()
set(SAMSON_VERSION "${SAMSON_VERSION_YEAR}.${SAMSON_VERSION_INC}")
file(WRITE "${CMAKE_CURRENT_BINARY_DIR}/version.txt" "${SAMSON_VERSION}")

# Add SamsonCLI
add_subdirectory("CLI")

# Add externals
add_subdirectory("external/TrafficDatabase")
add_subdirectory("external/AccidentModel")
add_subdirectory("external/Utilities")

# Add tutorials
file(GLOB_RECURSE TUTORIAL_FILES "${CMAKE_CURRENT_SOURCE_DIR}/tutorials/*.*")
foreach(sample_file ${TUTORIAL_FILES})
    file(RELATIVE_PATH RELATIVE_SAMPLE_PATH_VAR "${CMAKE_CURRENT_SOURCE_DIR}" "${sample_file}")
    get_filename_component(folder_name ${RELATIVE_SAMPLE_PATH_VAR} PATH)
    install(FILES ${sample_file} DESTINATION ${folder_name})
endforeach()