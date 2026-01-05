#include <Python.h> /* Include first (may clobber system headers?) */
#include <stdio.h>

/* Rebuild AND install with "sudo python setup.py install" */

/* Good tutorial: 
 * http://www.tutorialspoint.com/python/python_further_extensions.htm
 * The signatures of the C implementations of your functions will always 
 * take one of the following three forms:
 * 
 * static PyObject *fnoargs(PyObject *self);
 * static PyObject *fargs(PyObject *self, PyObject *args);
 * static PyObject *fboth(PyObject *self, PyObject *args, PyObject *kw);
 */


static PyObject* hello(PyObject* self)
{
    return Py_BuildValue("s", "Hello, Python3 extensions!!");
}

static PyObject *yammer(PyObject *self, PyObject *args) {
    int count;
    char *string;

    /* Local variables not given to us by python user */
    int i;

    /* The "is" means "the following args are an int, then a char *." */
    if (!PyArg_ParseTuple(args, "is", &count, &string)) {
        return NULL;
    }

    for (i = 0; i < count; i++)
        printf("For the %dth time: %s!\n", i, string);

    /* Do something interesting here. */
    Py_RETURN_NONE;
}


static PyObject *addsub(PyObject *self, PyObject *args) {
    int a, b;

    if (!PyArg_ParseTuple(args, "ii", &a, &b))
        return NULL;

    return Py_BuildValue("ii", a + b, a - b);
}


static PyObject *kwds(PyObject *self, PyObject *args, PyObject *kwargs)
{
    int voltage;                    /* Required argument */
    char *state = "a stiff";        /* Kwarg */
    char *action = "voom";          /* Kwarg */
    char *type = "Norwegian Blue";  /* Kwarg */

    static char *kwlist[] = {"voltage", "state", "action", "type", NULL};

    if (!PyArg_ParseTupleAndKeywords(
        args, kwargs, "i|sss", kwlist, &voltage, &state, &action, &type
        ))
        return NULL;

    printf("This parrot wouldn't %s if you put %i Volts through it.\n"
           "Lovely plumage, the %s. It's %s!\n\n", 
           action, voltage, type, state);

    Py_RETURN_NONE;
}


/* How to return a dictionary:
 * In Py_BuildValue: {...} builds dictionaries from an even number of C
 * values, alternately keys and values. For example, 
 * Py_BuildValue("{issi}",24,"zig","zag",42) returns a dictionary 
 * like Python's {24:"zig", "zag":42} */
static PyObject *dicty(PyObject *self) {
    return Py_BuildValue("{issi}", 24, "zig", "zag", 42);
}

static char hello_docs[] =
    "hello(): A minimal C extension.\n";
static char yammer_docs[] = 
    "yammer(count, string): Print string count-many times.\n";
static char addsub_docs[] = 
    "addsub(a, b): Illustrates returning values to Python.\n";
static char kwds_docs[] = 
    "kwds(...): Trying to use kwargs.\n";

static PyMethodDef helloworld_funcs[] = {
    {"hello",  (PyCFunction)hello,  METH_NOARGS,  hello_docs},
    {"yammer", (PyCFunction)yammer, METH_VARARGS, yammer_docs},
    {"addsub", (PyCFunction)addsub, METH_VARARGS, addsub_docs},
    {"dicty",  (PyCFunction)dicty,  METH_NOARGS,  NULL},
    {"kwds", (PyCFunction)kwds, METH_VARARGS | METH_KEYWORDS, kwds_docs},
    {NULL}
};

//#if PY_MAJOR_VERSION >= 3
static struct PyModuleDef moduledef = {
    PyModuleDef_HEAD_INIT,
    "helloworld",           /* m_name */
    "My Py3 C extension!",  /* m_doc */
    -1,                     /* m_size */
    helloworld_funcs,       /* m_methods */
    NULL,                   /* m_reload */
    NULL,                   /* m_traverse */
    NULL,                   /* m_clear */
    NULL,                   /* m_free */
};
//#endif

PyObject *PyInit_helloworld(void)
{
    PyObject *ob;
    ob = PyModule_Create(&moduledef);
    return ob;
}
