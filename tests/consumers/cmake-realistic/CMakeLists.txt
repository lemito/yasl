cmake_minimum_required(VERSION 3.20)
project(yasl_external_realistic LANGUAGES CXX)

find_package(yasl CONFIG REQUIRED)
add_executable(app main.cpp)
target_link_libraries(app PRIVATE yasl::yasl)
set_property(TARGET app PROPERTY CXX_STANDARD 20)
set_property(TARGET app PROPERTY CXX_STANDARD_REQUIRED ON)
