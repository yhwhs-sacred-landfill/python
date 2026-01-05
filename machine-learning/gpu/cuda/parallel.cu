/* CUDA Parallel Addition */

#include <stdio.h>

__global__ void add(int *a, int *b, int *c) {

    c[blockIdx.x] = a[blockIdx.x] + b[blockIdx.x];

}

#define N 512

void print_array(int *array, size_t size) {
    for (int i = 0; i < size; i++) {
        printf("%12d%s", *(array + i), (i % 8 == 7) ? ("\n") : (" "));
    }
}

int main(void) {

    /* Triple angle brackets mark a call *from* host code *to* device code */

    int *a, *b, *c; // host copies of a, b, c

    int *d_a, *d_b, *d_c; // device copies of a, b, c

    int size = N * sizeof(int);

    // Alloc space for device copies of a, b, c
    cudaMalloc((void **)&d_a, size);
    cudaMalloc((void **)&d_b, size);
    cudaMalloc((void **)&d_c, size);

    // Alloc space for host copies of a, b, c and setup input values
    a = (int *)malloc(size);
    b = (int *)malloc(size);
    c = (int *)malloc(size);

    // Read N random integers from /dev/urandom
    FILE *fp = fopen("/dev/urandom", "r");
    fread(a, sizeof(int), N, fp);
    fread(b, sizeof(int), N, fp);
    fclose(fp);

    // Copy inputs to device
    cudaMemcpy(d_a, a, size, cudaMemcpyHostToDevice);
    cudaMemcpy(d_b, b, size, cudaMemcpyHostToDevice);

    // Launch add() kernel on GPU with N blocks
    add<<<N,1>>>(d_a, d_b, d_c);

    // Copy result back to host
    cudaMemcpy(c, d_c, size, cudaMemcpyDeviceToHost);

    // Print the results
    printf("### Here is the array a ###\n");
    print_array(a, N);
    printf("### Here is the array b ###\n");
    print_array(b, N);
    printf("### Here is the array c ###\n");
    print_array(c, N);

    // Cleanup
    free(a); free(b); free(c);
    cudaFree(d_a); cudaFree(d_b); cudaFree(d_c);

    return 0;
}
