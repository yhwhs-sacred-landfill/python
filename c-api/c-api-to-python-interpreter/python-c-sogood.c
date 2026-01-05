#include <python3.4m/Python.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

/* GLOSSARY OF PYTHON/C API
 * ========================
 * pName = PyUnicode_FromString("os")                   ::  name = "os"
 * pModule = PyImport_Import(pName)                     ::  mod = __import__("os")
 * pFunc = PyObject_GetAttrString(pModule, "system")    ::  func = getattr(mod, "system")
 * PyCallable_Check(pFunc)                              ::  callable(func)
 * pArgs = PyTuple_New(1)                               ::  1st half of tuple.__new__(tuple, arglist)
 * PyTuple_SetItem(pArgs, 0, pValue)                    ::  2nd half of tuple.__new__(tuple, arglist)
 * pValue = PyObject_CallObject(pFunc, pArgs)           ::  ret = func(args)
 * if (PyErr_Occurred()) {...}                          ::  kinda like "except: <code>"
 * PyErr_Print()                                        ::  kinda like print(e) after "except Exception as e:"
 */

/* FUNCTIONS WITH NO PYTHON COUNTERPART 
 * ====================================
 * Py_INCREF(PyObject *o)  :: Increment reference count for object o. The PyObject *o must not be NULL.
 * Py_DECREF(PyObject *o)  :: Decrement reference count for object o. The PyObject *o must not be NULL.
 * Py_XINCREF(PyObject *o) :: Increment reference count for object o. If o is NULL, this has no effect.
 * Py_XDECREF(PyObject *o) :: Decrement reference count for object o. If o is NULL, this has no effect.
 */

/* Pure Embedding  */

/* Compile: gcc -o python-c-somuchwin{,.c} -lpython3.4m
 * Run: ./python-c-somuchwin yo bitch nigga fuck
 */

void my_cleanup(void)
{
    printf("In my custom cleanup function! It's fun in here!\n");
}

void me_too_guys(void)
{
    printf("I'm another cleanup function, tagging along for the ride.\n");
}

PyObject *My__str__(PyObject *o)
{
    printf("***In my overridden __str__!***\n");
    return PyUnicode_FromString("Dat's dome evil shit!");
}

void MyPyObject_Print(PyObject *o, char *name)
{
    printf("%s == ", name);
    PyObject_Print(o, stdout, 0);
    puts("");
}

int main(int argc, char *argv[])
{
    int i;
    PyObject *pName, *pModule, *pFunc, *pDict, *pArgs, *pString, *pValue;

    if (argc == 1) {
        fprintf(stderr, "Usage: %s <string>\n", argv[0]);
        exit(1);
    }

    Py_Initialize();

    /* The name of the module to import */
    pName   = PyUnicode_FromString("os");
    pModule = PyImport_Import(pName);
    Py_DECREF(pName); // Done using pName

    if (pModule != NULL) {
        pFunc = PyObject_GetAttrString(pModule, "system");

        if (pFunc && PyCallable_Check(pFunc)) {

            /* Make a new tuple */
            pArgs = PyTuple_New(1);

            /* Make a command: cowsay + sys.arg[1:] */
            char *cmd = malloc(256);
            bzero(cmd, 256);
            strcat(cmd, "cowsay");
            for (i = 1; i < argc; i++) {
                strncat(cmd, " ",     256-strlen(cmd));
                strncat(cmd, argv[i], 256-strlen(cmd));
            }
            pString = PyUnicode_FromString(cmd);
            free(cmd);

            /* From the string cmd, form the tuple args = (cmd,) */
            PyTuple_SetItem(pArgs, 0, pString);

            /* Call os.system(*args) */
            PyObject_CallObject(pFunc, pArgs);

            /* Printing the string representation of various objects */
            pValue = PyLong_FromLong(69);
            MyPyObject_Print(pValue, "pValue");
            MyPyObject_Print(pString,"pString");
            MyPyObject_Print(pArgs,  "pArgs");
            MyPyObject_Print(pFunc,  "pFunc");
            MyPyObject_Print(pModule,"pModule");

            /* Using PyObject_HasAttr and PyObject_HasAttrString */
            pName = PyUnicode_FromString("system");
            printf("PyObject_HasAttr(pModule, pName) == %d\n", PyObject_HasAttr(pModule, pName));
            printf("PyObject_HasAttrString(pModule, \"system\") == %d\n", PyObject_HasAttrString(pModule, "system"));

            /* Using PyObject_SetAttrString and PyObject_GetAttrString */
            pName = PyUnicode_FromString("Boop boop beep!");
            PyObject_SetAttrString(pModule, "toplel", pName);
            MyPyObject_Print(PyObject_GetAttrString(pModule, "toplel"),
                "PyObject_GetAttrString(pModule, \"toplel\")");

            Py_DECREF(pArgs);   // Done using pArgs
            Py_DECREF(pValue);  // Done using pValue
            Py_DECREF(pName);   // Done using pName


            /* Make a tuple and a list, and print them */
            PyObject *pTuple, *pList;
            pTuple = Py_BuildValue("(isi)", 1, "two", 3);
            pList  = Py_BuildValue("[iis]", 69, 666, "bwahaha!");
            MyPyObject_Print(pTuple, "pTuple");
            MyPyObject_Print(pList,  "pList");
            Py_DECREF(pList);
            Py_DECREF(pTuple);

            /* Make a dict, and print it */
            PyObject *pDict, *pKey, *pVal;
            pDict = PyDict_New();
            // 1st key:value pair
            pKey = PyUnicode_FromString("key");
            pVal = PyUnicode_FromString("val");
            PyDict_SetItem(pDict, pKey, pVal);
            // 2nd key:value pair
            pKey = PyLong_FromLong(69);
            pVal = PyLong_FromLong(666);
            PyDict_SetItem(pDict, pKey, pVal);
            // 3rd key:value pair
            pVal = PyUnicode_FromString("so fat");
            PyDict_SetItemString(pDict, "Yo mama", pVal);
            // Print the dict
            MyPyObject_Print(pDict, "pDict");
            // Print the dict's keys, values, and items
            MyPyObject_Print(PyDict_Keys(pDict),   "PyDict_Keys(pDict)");
            MyPyObject_Print(PyDict_Values(pDict), "PyDict_Values(pDict)");
            MyPyObject_Print(PyDict_Items(pDict),  "PyDict_Items(pDict)");

            Py_DECREF(pKey);
            Py_DECREF(pVal);
            Py_DECREF(pDict);

            /* Retrieving items from the sys module */
            PyObject *sys_path = PySys_GetObject("path");
            MyPyObject_Print(sys_path, "sys_path");
            Py_DECREF(sys_path);

            /* Given a function object, get its name into a C string (char *) */
            printf("PyEval_GetFuncName(pFunc) == %s\n", PyEval_GetFuncName(pFunc));
            printf("PyEval_GetFuncDesc(pFunc) == %s\n", PyEval_GetFuncDesc(pFunc));

            /* Set the error indicator and "raise" the exception */
            PyErr_SetString(PyExc_RuntimeError, "Exception raised manually; all is well.");
            if (PyErr_Occurred()) {
                PyErr_Print();  /* Prints the python exception */
            }
            printf("Note: Our C program is still running, despite the above exception\n");

            /* Using PyErr_Clear to clear the error indicator */
            PyErr_SetString(PyExc_RuntimeError, "Exception raised manually; all is well.");
            printf("Error indicator set\n");
            PyErr_Clear();
            printf("PyErr_Clear() called\n");
            if (PyErr_Occurred())
                PyErr_Print();
            else
                printf("PyErr_Occurred() is now false, because we used PyErr_Clear()\n");


            /* Playing with the items inside a PyObject struct */

            /* Getting the refcount */
            pList  = Py_BuildValue("[iis]", 69, 666, "bwahaha!");
            MyPyObject_Print(pList,  "pList");
            printf("[*] pList.ob_refcnt == %d\n", pList->ob_refcnt);
            Py_INCREF(pList);
            printf("[*] pList.ob_refcnt == %d\n", pList->ob_refcnt);
            Py_XDECREF(pList);
            printf("[*] pList.ob_refcnt == %d\n", pList->ob_refcnt);
            Py_XINCREF(pList);
            printf("[*] pList.ob_refcnt == %d\n", pList->ob_refcnt);
            Py_DECREF(pList);
            printf("[*] pList.ob_refcnt == %d\n", pList->ob_refcnt);

            /* Getting the type of a PyObject */
            PyTypeObject *type = pList->ob_type;
            //MyPyObject_Print(pList->ob_type, "pList->ob_type");
            //MyPyObject_Print(type, "type(pList)");

            /* Getting the type of a PyObject, and the type's name */
            printf("type(pList).__name__ == type->tp_name == %s\n", type->tp_name);
            printf("pList.__class__.__name__ == pList->ob_type->tp_name == %s\n", pList->ob_type->tp_name);

            /* Getting the __str__ method off of a type, and calling it! */
            reprfunc orig_tp_str = pList->ob_type->tp_str;
            MyPyObject_Print((pList->ob_type->tp_str)(pList), "(pList->ob_type->tp_str)(pList)");
            puts("");

            /* Overriding the __str__ method!!! */
            printf("OVERRIDING THE __str__ METHOD FOR LISTS!!!\n");
            pList->ob_type->tp_str = My__str__; puts("");

            printf("[+] Testing that the override worked\n");
            MyPyObject_Print((pList->ob_type->tp_str)(pList), "(pList->ob_type->tp_str)(pList)");
            puts("");

            printf("[+] Testing whether the override affected other lists\n");
            PyObject *l;
            l = Py_BuildValue("[iis]", 1, 2, "thrarar!");
            MyPyObject_Print((l->ob_type->tp_str)(l),  "(l->ob_type->tp_str)(l)");
            Py_DECREF(l); puts("");

            printf("[+] Testing that we can still access the non-overridden version\n");
            MyPyObject_Print(orig_tp_str(pList), "(orig_tp_str)(pList)"); puts("");

            printf("[+] Testing that the override didn't affect other types (e.g., tuples)\n");
            pTuple = Py_BuildValue("(isi)", 1, "two", 3);
            MyPyObject_Print(pTuple, "pTuple");
            Py_DECREF(pTuple); puts("");

            printf("[+] Testing that we can restore the original function pointer!\n");
            pList->ob_type->tp_str = orig_tp_str;
            MyPyObject_Print((pList->ob_type->tp_str)(pList), "(pList->ob_type->tp_str)(pList)");
            Py_DECREF(pList); puts("");

        }
        /* The following two lines are optimally placed for pedagogy! ;) */
        Py_XDECREF(pFunc);  // Here, we *do not* know if pFunc is NULL, so Py_XDECREF
        Py_DECREF(pModule); // Here, we *do* know that pModule isn't NULL, so Py_DECREF
    }

   /* Register a cleanup function to be called by Py_Finalize().
    * The cleanup function will be called with no arguments and should return no value.
    * These functions are called in the opposite order to the order they were registered */
    Py_AtExit(me_too_guys);
    Py_AtExit(my_cleanup);

    Py_Finalize();
    return 0;
}
