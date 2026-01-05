#include <stdio.h>  /* For printf() */
#include <unistd.h> /* For getpid() */

#define GRE "\033[01;32m"
#define BLU "\033[01;34m"
#define OFF "\033[00m"

/* 
 * A simple program to illustrate how the fork syscall is used in C.
 * Two processes are created, and each process counts to 10000.
 * Each time a process gets to a multiple of 100, it lets us know.
 * This shows how the Linux scheduler alternates between the processes.
 * Notice that this program has non-deterministic behavior (not a bug).
 */

/*
 * fork() creates two processes.
 * Its return value is the pid of the subordinate, or 0 if none exists.
 * So in the parent, fork() returns the child's pid.
 * And in the child, fork() returns 0, because the child has no child.
 */

/*
 * Also notice that we define a pointer p = &pid.
 * This pointer contains the address of the integer variable "pid".
 * Notice that the two processes report the *same* value for p,
 * but different values for *p. That is, they both think p = 0xfeedface,
 * for example, but they *disagree* about the integer that p points to!!!
 * I assume this is only possible because of virtual addressing.
 */

void parent_process(int pid, int *p)
{
    printf("%sParent has begun (pid = %d; getpid() = %d)%s\n", BLU, pid, getpid(), OFF);
    printf("%sParent says p = %x and *p = %d%s\n", BLU, p, *p, OFF);

    int i;
    for (i=0; i<10000; i++)
        if (i % 100 == 0)
            printf("%sParent is at %d%s\n", BLU, i, OFF);
}

void child_process(int pid, int *p)
{
    printf("%sChild has begun (pid = %d; getpid() = %d)%s\n", GRE, pid, getpid(), OFF);
    printf("%sChild says p = %x and *p = %d%s\n", GRE, p, *p, OFF);

    int i;
    for (i=0; i<10000; i++)
        if (i % 100 == 0)
            printf("%sChild is at %d%s\n", GRE, i, OFF);
}

int main()
{
    int pid;
    pid = fork();

    int *p;
    p = &pid;

    if (pid == 0)
        child_process(pid, p);
    else
        parent_process(pid, p);

    return 0;
}
