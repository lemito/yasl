project('yasl_external_meson', 'cpp', default_options: ['cpp_std=c++20'])
yasl = dependency('yasl', method: 'pkg-config', required: true)
executable('app', 'main.cpp', dependencies: yasl)
