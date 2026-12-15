configure_file(
    input: '../../src/config.h.in',
    output: 'config.h',
    format: 'cmake@',
    configuration: {
        'WABT_VERSION_STRING': 'mkxp-z internal',
        'HAVE_SNPRINTF': 1,
        'HAVE_STRCASECMP': 1,
        'SIZEOF_SIZE_T': meson.get_compiler('cpp', native: true).sizeof('size_t'),
        'COMPILER_IS_CLANG': 0,
        'COMPILER_IS_GNU': meson.get_compiler('cpp', native: true).get_id() == 'msvc' ? 0 : 1,
        'COMPILER_IS_MSVC': meson.get_compiler('cpp', native: true).get_id() == 'msvc' ? 1 : 0,
    },
)
