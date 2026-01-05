#include <stdio.h>
#include <stdlib.h>
#include <string.h>

/*
 * The python object model.
 *
 * Build and run with:
 * gcc -o py py.c && ./py "Hello there"
 */

typedef struct _typeobject PyTypeObject;
typedef struct _object PyObject;
PyTypeObject PyStringType;

typedef struct _object {
    size_t ob_refcnt;
    PyTypeObject *ob_type;
    void *ob_data;
} PyObject;

typedef int (*printfunc)(PyObject *);
typedef char * (*reprfunc)(PyObject *);
typedef void (*freefunc)(PyObject *);
typedef ssize_t (*lenfunc)(PyObject *);
typedef PyObject *(*newfunc)(void *);

typedef struct _typeobject {
    char *tp_name;
    newfunc tp_new;
    reprfunc tp_repr;
    printfunc tp_print;
    lenfunc tp_length;
    freefunc tp_free;
} PyTypeObject;

PyObject *PyString_New(void *data) {
    PyTypeObject *tp = &PyStringType;
    PyObject *op = (PyObject *)malloc(sizeof(PyObject));
    printf("PyString_New: %p\n", op);
    op->ob_refcnt = 1;
    op->ob_type = tp;
    ssize_t length = strlen((char *)data) + 1;
    op->ob_data = (char *)malloc(length);
    snprintf(op->ob_data, length, (char *)data);
    return op;
}

void PyString_Free(PyObject *op) {
    printf("PyString_Free: %p\n", op);
    op->ob_refcnt = 0;
    op->ob_type = NULL;
    free(op->ob_data);
    free(op);
    return;
}

char *PyString_Repr(PyObject *op) {
    char *res = (char *)(op->ob_data);
    printf("PyString_Repr: %s\n", res);
    return res;
}

int PyString_Print(PyObject *op) {
    printf("PyString_Print: ");
    return puts(op->ob_data);
}

ssize_t PyString_Length(PyObject *op) {
    ssize_t res = strlen(op->ob_data);
    printf("PyString_Length: %d\n", (int)res);
    return res;
}

PyTypeObject PyStringType = {
    "str",
    (newfunc) PyString_New,
    (reprfunc) PyString_Repr,
    (printfunc) PyString_Print,
    (lenfunc) PyString_Length,
    (freefunc) PyString_Free,
};

int main(int argc, char **argv) {

    if (argc < 2) {
        fprintf(stderr, "usage: py <string-argument>\n");
        exit(1);
    }
    PyObject *op = PyString_New(argv[1]);
    PyTypeObject *tp = op->ob_type;
    tp->tp_print(op);
    tp->tp_repr(op);
    tp->tp_length(op);
    tp->tp_free(op);
    return 0;
}
