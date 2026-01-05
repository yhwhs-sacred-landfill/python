#include <python3.4m/Python.h>
#include <stdio.h>
#include <stdlib.h>

/* Very High Level Embedding  */

/* Compile and run with:
 * gcc -o python-c-highlevel{,.c} -lpython3.4m && ./python-c-highlevel
 */

int main(int argc, char *argv[])
{
    Py_SetProgramName((wchar_t *)argv[0]);  /* optional but recommended */
    Py_Initialize();

    PyRun_SimpleString("__import__('os').system('cowsay From C!')\n");

    PyRun_SimpleString("from time import time, ctime\n"
                       "print('Today is', ctime(time()))\n");

    Py_Finalize();
    return 0;
}
