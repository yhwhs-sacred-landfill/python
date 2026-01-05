#!/usr/bin/python3

def hello_world():
    from cffi import FFI
    ffi = FFI()
    ffi.cdef("""
        int printf(const char *format, ...);
    """)
    C = ffi.dlopen(None)                # Loads the entire C namespace
    arg = ffi.new("char[]", b"world")   # char arg[] = "world";
    C.printf(b"Hi there, %s!\n\n", arg)


def struct_play():

    def print_user_info(p):
        C.printf(b"p.pw_name    == %s\n", p.pw_name)
        C.printf(b"p.pw_passwd  == %s\n", p.pw_passwd)
        C.printf(b"p.pw_dir     == %s\n", p.pw_dir)
        C.printf(b"p.pw_shell   == %s\n", p.pw_shell)
        # C.printf(b"p.pw_uid     == %d\n", p.pw_uid)
        # C.printf(b"p.pw_gid     == %d\n", p.pw_gid)
        # C.printf(b"p.pw_gecos   == %s\n", p.pw_gecos)
        # assert ffi.string(p.pw_name) == b'root'
        C.printf(b"\n")

    from cffi import FFI
    ffi = FFI()

    ffi.cdef("int printf(const char *format, ...);")

    # Some declarations from the man page
    ffi.cdef("""
    struct passwd {
        char   *pw_name;       /* username */
        char   *pw_passwd;     /* user password */
        unsigned int   pw_uid;        /* user ID */
        unsigned int   pw_gid;        /* group ID */
        char   *pw_gecos;      /* user information */
        char   *pw_dir;        /* home directory */
        char   *pw_shell;      /* shell program */
    };
    struct passwd *getpwuid(int uid);
    """)

    # Passed to the real C compiler
    C = ffi.verify("""
    #include <sys/types.h>
    #include <pwd.h>
    #include <stdio.h>
    #include <stdlib.h>
    #include <unistd.h>
    #include <errno.h>
    """, libraries=[])   # or a list of libraries to link with

    p = C.getpwuid(0)
    print_user_info(p)

    q = C.getpwuid(99)
    print_user_info(q)

    r = C.getpwuid(1000)
    print_user_info(r)

    s = C.getpwuid(1001)
    print_user_info(s)


hello_world()
struct_play()
