project(
  'yasl',
  'cpp',
  version: '0.1.0',
  meson_version: '>=1.1.0',
  default_options: ['cpp_std=c++20', 'warning_level=3', 'b_ndebug=if-release'],
)

cxx = meson.get_compiler('cpp')
is_windows = host_machine.system() == 'windows'
if is_windows
  error('yasl currently supports Linux and macOS only; Windows sources are experimental and are not a supported build')
endif
malloc = get_option('malloc')

yasl_sources = files(
  'yasl/conc/futex.cpp',
  'yasl/conc/mutex.cpp',
  'yasl/conc/ref_count.cpp',
  'yasl/conc/thread.cpp',
  'yasl/core/check.cpp',
  'yasl/core/types.cpp',
  'yasl/core/noncopy.cpp',
  'yasl/io/buffer.cpp',
  'yasl/io/file.cpp',
  'yasl/io/fmt.cpp',
  'yasl/io/fs.cpp',
  'yasl/io/input.cpp',
  'yasl/io/memmap.cpp',
  'yasl/io/output.cpp',
  'yasl/mem/arena.cpp',
  'yasl/mem/obj_pool.cpp',
  'yasl/mem/page.cpp',
  'yasl/mem/pool.cpp',
  'yasl/mem/resource.cpp',
  'yasl/mem/thread_local_pool.cpp',
  'yasl/os/env.cpp',
  'yasl/os/env_platform.cpp',
  'yasl/os/fd.cpp',
  'yasl/ptr/shared.cpp',
  'yasl/rand/random.cpp',
  'yasl/str/num.cpp',
  'yasl/str/str.cpp',
  'yasl/str/mutstr.cpp',
  'yasl/time/time.cpp',
)

yasl_sources += files('yasl/mem/sys_' + malloc + '.cpp')
if is_windows
  yasl_sources += files('yasl/mem/os_pages_win.cpp')
else
  yasl_sources += files('yasl/mem/os_pages_posix.cpp')
endif

yasl_deps = [dependency('threads')]
if is_windows
  yasl_deps += cxx.find_library('synchronization')
endif
yasl_public_args = []
yasl_private_args = []
yasl_link_args = []
yasl_pc_libs = []

if malloc == 'tcmalloc'
  tcmalloc_lib = get_option('tcmalloc_lib')
  if tcmalloc_lib == ''
    tcmalloc_lib = meson.current_source_dir() / 'third_party/tcmalloc_build/lib/libtcmalloc_google.a'
  endif
  if not import('fs').exists(tcmalloc_lib)
    error('malloc=tcmalloc needs ' + tcmalloc_lib + ': run third_party/tcmalloc_build/build.sh (needs Bazel and the third_party/tcmalloc submodule)')
  endif
  if host_machine.system() == 'darwin'
    yasl_link_args += ['-Wl,-force_load,' + tcmalloc_lib]
  else
    yasl_link_args += ['-Wl,--whole-archive', tcmalloc_lib, '-Wl,--no-whole-archive']
  endif
  yasl_public_args += ['-DYASL_MALLOC_TCMALLOC']
  install_data(tcmalloc_lib, install_dir: get_option('libdir'))
  tcmalloc_installed = '${libdir}/' + import('fs').name(tcmalloc_lib)
  if host_machine.system() == 'darwin'
    yasl_pc_libs = ['-Wl,-force_load,' + tcmalloc_installed]
  else
    yasl_pc_libs = ['-Wl,--whole-archive', tcmalloc_installed, '-Wl,--no-whole-archive']
  endif
endif

if get_option('default_alloc') == 'chain'
  yasl_private_args += ['-DYASL_DEFAULT_ALLOC_CHAIN']
endif

yasl_inc = include_directories('.')

yasl_lib = static_library(
  'yasl',
  yasl_sources,
  include_directories: yasl_inc,
  cpp_args: yasl_public_args + yasl_private_args,
  dependencies: yasl_deps,
  install: true,
)

yasl_dep = declare_dependency(
  link_with: yasl_lib,
  include_directories: yasl_inc,
  compile_args: yasl_public_args,
  link_args: yasl_link_args,
  dependencies: yasl_deps,
)
meson.override_dependency('yasl', yasl_dep)

install_subdir(
  'yasl',
  install_dir: get_option('includedir'),
  exclude_directories: ['test', 'bench'],
  exclude_files: [
    'algo/algo_edge_test.cpp', 'algo/algo_test.cpp', 'algo/iter_test.cpp',
    'compat/compat_test.cpp',
    'conc/atomic_test.cpp', 'conc/channel_test.cpp', 'conc/condvar_test.cpp',
    'conc/futex.cpp', 'conc/futex_test.cpp', 'conc/guarded_test.cpp',
    'conc/mutex.cpp', 'conc/mutex_test.cpp', 'conc/once_test.cpp',
    'conc/ref_count.cpp', 'conc/ref_count_test.cpp', 'conc/semaphore_test.cpp',
    'conc/thread.cpp', 'conc/thread_pool_test.cpp', 'conc/thread_test.cpp',
    'cont/adapter/adapters_test.cpp', 'cont/adapter/priority_queue_test.cpp',
    'cont/assoc/btree_edge_test.cpp', 'cont/assoc/btree_test.cpp',
    'cont/assoc/flat_map_test.cpp', 'cont/assoc/hash_map_edge_test.cpp',
    'cont/assoc/hash_map_test.cpp', 'cont/assoc/map_edge_test.cpp',
    'cont/assoc/map_test.cpp', 'cont/assoc/radix_trie_test.cpp',
    'cont/assoc/string_map_test.cpp', 'cont/assoc/treap_edge_test.cpp',
    'cont/assoc/treap_test.cpp', 'cont/assoc/trie_edge_test.cpp',
    'cont/assoc/trie_test.cpp',
    'cont/seq/bitset_edge_test.cpp', 'cont/seq/bitset_test.cpp',
    'cont/seq/deque_edge_test.cpp', 'cont/seq/deque_test.cpp',
    'cont/seq/intrusive_list_test.cpp', 'cont/seq/list_test.cpp',
    'cont/seq/small_vector_test.cpp', 'cont/seq/vector_edge_test.cpp',
    'cont/seq/vector_test.cpp',
    'core/check.cpp', 'core/check_test.cpp', 'core/exception_test.cpp',
    'core/hash_test.cpp', 'core/math_edge_test.cpp', 'core/math_test.cpp',
    'core/noncopy.cpp', 'core/span_hash_edge_test.cpp', 'core/traits_test.cpp',
    'core/types.cpp', 'core/utility_test.cpp',
    'io/buffer.cpp', 'io/buffer_test.cpp', 'io/file.cpp', 'io/fmt.cpp',
    'io/fmt_test.cpp', 'io/fs.cpp', 'io/fs_test.cpp', 'io/input.cpp',
    'io/io_test.cpp', 'io/memmap.cpp', 'io/memmap_test.cpp', 'io/output.cpp',
    'mem/arena.cpp', 'mem/arena_test.cpp', 'mem/compose_test.cpp',
    'mem/frame_test.cpp', 'mem/mem_test.cpp', 'mem/obj_pool.cpp',
    'mem/obj_pool_test.cpp', 'mem/os_pages_posix.cpp', 'mem/os_pages_win.cpp',
    'mem/page.cpp', 'mem/page_test.cpp', 'mem/pool.cpp', 'mem/pool_test.cpp',
    'mem/resource.cpp', 'mem/resource_test.cpp', 'mem/sync_test.cpp',
    'mem/sys_custom.cpp', 'mem/sys_libc.cpp', 'mem/sys_tcmalloc.cpp',
    'mem/sys_test.cpp', 'mem/thread_local_pool.cpp',
    'mem/thread_local_pool_test.cpp', 'mem/tracking_test.cpp',
    'os/env.cpp', 'os/env_platform.cpp', 'os/env_test.cpp', 'os/fd.cpp',
    'os/fd_test.cpp', 'ptr/intrusive_test.cpp', 'ptr/ptr_edge_test.cpp',
    'ptr/shared.cpp', 'ptr/shared_test.cpp', 'ptr/unique_test.cpp',
    'rand/random.cpp', 'rand/random_test.cpp', 'str/mutstr.cpp',
    'str/mutstr_test.cpp', 'str/num.cpp', 'str/num_test.cpp', 'str/str.cpp',
    'str/str_test.cpp', 'str/string_edge_test.cpp', 'str/symbol_test.cpp',
    'time/time.cpp', 'time/time_test.cpp', 'vocab/defer_test.cpp',
    'vocab/function_test.cpp', 'vocab/optional_test.cpp',
    'vocab/result_edge_test.cpp', 'vocab/result_test.cpp',
    'vocab/variant_test.cpp',
  ],
)

import('pkgconfig').generate(
  yasl_lib,
  name: 'yasl',
  description: 'Yet Another Standard Library (C++20)',
  extra_cflags: yasl_public_args,
  libraries: yasl_pc_libs,
)

if get_option('tests')
  test_sources = files(
  'yasl/algo/algo_test.cpp',
  'yasl/algo/algo_edge_test.cpp',
  'yasl/algo/iter_test.cpp',
  'yasl/compat/compat_test.cpp',
  'yasl/conc/atomic_test.cpp',
  'yasl/conc/channel_test.cpp',
  'yasl/conc/condvar_test.cpp',
  'yasl/conc/futex_test.cpp',
  'yasl/conc/guarded_test.cpp',
  'yasl/conc/mutex_test.cpp',
  'yasl/conc/once_test.cpp',
  'yasl/conc/ref_count_test.cpp',
  'yasl/conc/semaphore_test.cpp',
  'yasl/conc/thread_pool_test.cpp',
  'yasl/conc/thread_test.cpp',
  'yasl/cont/adapter/adapters_test.cpp',
  'yasl/cont/adapter/priority_queue_test.cpp',
  'yasl/cont/assoc/hash_map_test.cpp',
  'yasl/cont/assoc/hash_map_edge_test.cpp',
  'yasl/cont/assoc/btree_test.cpp',
  'yasl/cont/assoc/btree_edge_test.cpp',
  'yasl/cont/assoc/map_test.cpp',
  'yasl/cont/assoc/map_edge_test.cpp',
  'yasl/cont/assoc/radix_trie_test.cpp',
  'yasl/cont/assoc/string_map_test.cpp',
  'yasl/cont/assoc/trie_test.cpp',
  'yasl/cont/assoc/treap_test.cpp',
  'yasl/cont/assoc/treap_edge_test.cpp',
  'yasl/cont/assoc/trie_edge_test.cpp',
  'yasl/cont/seq/bitset_test.cpp',
  'yasl/cont/seq/bitset_edge_test.cpp',
  'yasl/cont/seq/deque_test.cpp',
  'yasl/cont/seq/deque_edge_test.cpp',
  'yasl/cont/seq/intrusive_list_test.cpp',
  'yasl/cont/seq/list_test.cpp',
  'yasl/cont/seq/small_vector_test.cpp',
  'yasl/cont/seq/vector_test.cpp',
  'yasl/cont/seq/vector_edge_test.cpp',
  'yasl/core/check_test.cpp',
  'yasl/core/exception_test.cpp',
  'yasl/core/hash_test.cpp',
  'yasl/core/math_test.cpp',
  'yasl/core/math_edge_test.cpp',
  'yasl/core/span_hash_edge_test.cpp',
  'yasl/core/traits_test.cpp',
  'yasl/core/utility_test.cpp',
  'yasl/io/buffer_test.cpp',
  'yasl/io/fmt_test.cpp',
  'yasl/io/fs_test.cpp',
  'yasl/io/io_test.cpp',
  'yasl/io/memmap_test.cpp',
  'yasl/mem/mem_test.cpp',
  'yasl/mem/arena_test.cpp',
  'yasl/mem/compose_test.cpp',
  'yasl/mem/frame_test.cpp',
  'yasl/mem/obj_pool_test.cpp',
  'yasl/mem/page_test.cpp',
  'yasl/mem/pool_test.cpp',
  'yasl/mem/resource_test.cpp',
  'yasl/mem/sync_test.cpp',
  'yasl/mem/sys_test.cpp',
  'yasl/mem/tracking_test.cpp',
  'yasl/mem/thread_local_pool_test.cpp',
  'yasl/os/env_test.cpp',
  'yasl/os/fd_test.cpp',
  'yasl/ptr/intrusive_test.cpp',
  'yasl/ptr/shared_test.cpp',
  'yasl/ptr/unique_test.cpp',
  'yasl/ptr/ptr_edge_test.cpp',
  'yasl/rand/random_test.cpp',
  'yasl/str/num_test.cpp',
  'yasl/str/str_test.cpp',
  'yasl/str/mutstr_test.cpp',
  'yasl/str/string_edge_test.cpp',
  'yasl/str/symbol_test.cpp',
  'yasl/time/time_test.cpp',
  'yasl/vocab/defer_test.cpp',
  'yasl/vocab/function_test.cpp',
  'yasl/vocab/optional_test.cpp',
  'yasl/vocab/result_test.cpp',
  'yasl/vocab/result_edge_test.cpp',
  'yasl/vocab/variant_test.cpp',
  'yasl/test/sys_custom_impl.cpp',
  'yasl/test/test.cpp',
)
  test_args = malloc == 'custom' ? ['-DYASL_MALLOC_CUSTOM'] : []
  yasl_tests = executable(
    'yasl_tests',
    test_sources,
    cpp_args: test_args,
    dependencies: yasl_dep,
    override_options: ['warning_level=2'],
  )
  test('yasl_tests', yasl_tests, timeout: 300)

  cmake_prog = find_program('cmake', required: false)
  if cmake_prog.found()
    root = '-DROOT=' + meson.current_source_dir()
    test(
      'yasl_include_policy',
      cmake_prog,
      args: [root, '-P', meson.current_source_dir() / 'cmake/check_includes.cmake'],
    )
    test(
      'yasl_build_lists',
      cmake_prog,
      args: [root, '-P', meson.current_source_dir() / 'cmake/check_build_lists.cmake'],
    )
    test(
      'yasl_format_compile_fail',
      cmake_prog,
      args: [
        '-DCXX=' + cxx.cmd_array()[0],
        root,
        '-P', meson.current_source_dir() / 'cmake/check_compile_fail.cmake',
      ],
    )
  endif
endif

if get_option('bench')
  absl_deps = []
  foreach m : ['absl_flat_hash_map', 'absl_btree', 'absl_inlined_vector',
               'absl_hash', 'absl_str_format', 'absl_strings']
    absl_deps += dependency(m)
  endforeach
  executable(
    'yasl_bench',
    files(
  'yasl/bench/alloc_bench.cpp',
  'yasl/bench/abi_report.cpp',
  'yasl/bench/bench.cpp',
  'yasl/bench/cont_bench.cpp',
  'yasl/bench/str_bench.cpp',
    ),
    dependencies: [yasl_dep] + absl_deps,
  )
endif

if get_option('string_bench')
  executable('yasl_string_bench', 'yasl/bench/string_cow/main.cpp', dependencies: yasl_dep)
endif
