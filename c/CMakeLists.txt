cmake_minimum_required(VERSION 3.16)
project(Yatzy VERSION 1.0
        DESCRIPTION "Yatzy Approval Kata, C version"
        LANGUAGES C CXX)

set(CMAKE_C_STANDARD 99)
set(CMAKE_C_STANDARD_REQUIRED ON)

# Turn on with -DYATZY_COVERAGE=ON to measure test coverage using gcov
option(YATZY_COVERAGE "Build with coverage measurement (gcov)" OFF)
if (YATZY_COVERAGE)
    add_compile_options(--coverage)
    add_link_options(--coverage)
endif ()

enable_testing()
add_subdirectory(src)
add_subdirectory(test-gtest)
