/* CUDA parallel addition with threads */

#include <stdio.h>
#include <stdlib.h>

__global__ void add_on_gpu(int *a, int *b, int *c) {
    int index = threadIdx.x + blockIdx.x * blockDim.x;
    c[index] = a[index] + b[index];
}

void initialize_buffers(int *a, int *b, int *c, int n) {

    int i;

    for (i = 0; i < n; i++) {
        a[i] = 3*i;
        b[i] = -i;
        c[i] = 0;
    }

    return;
}

void print_arrays(int *a, int *b, int *c, int size) {

    int i;

    if (size <= 20) {

        // print everything

        for (i = 0; i < size; i++) {
            printf("a[%d] == %d | b[%d] == %d | c[%d] == %d\n",
                    i, a[i], i, b[i], i, c[i]);
        }

    } else {

        for (i = 0; i < 10; i++) {
            printf("a[%d] == %d \t b[%d] == %d \t c[%d] == %d\n",
                    i, a[i], i, b[i], i, c[i]);
        }

        printf("--------------------------------\n");

        for (i = size - 10; i < size; i++) {
            printf("a[%d] == %d | b[%d] == %d | c[%d] == %d\n",
                    i, a[i], i, b[i], i, c[i]);
        }

    }

}

int main(int argc, char **argv) {

    int *a, *b, *c;
    int *d_a, *d_b, *d_c;

    int num_ints = 1<<22; // 2**22 == 4194304

    int threads_per_block = 512;
    int num_blocks = num_ints / threads_per_block;
    int num_bytes = num_ints * sizeof(int);

    a = (int *)malloc(num_bytes);
    b = (int *)malloc(num_bytes);
    c = (int *)malloc(num_bytes);

    cudaMalloc((void **)&d_a, num_bytes);
    cudaMalloc((void **)&d_b, num_bytes);
    cudaMalloc((void **)&d_c, num_bytes);

    initialize_buffers(a, b, c, num_ints);

    cudaMemcpy(d_a, a, num_bytes, cudaMemcpyHostToDevice);
    cudaMemcpy(d_b, b, num_bytes, cudaMemcpyHostToDevice);
    cudaMemcpy(d_c, c, num_bytes, cudaMemcpyHostToDevice);

    /* <<<blocks, threads>>> */
    add_on_gpu<<<num_blocks, threads_per_block>>>(d_a, d_b, d_c);

    cudaMemcpy(c, d_c, num_bytes, cudaMemcpyDeviceToHost);
    cudaMemcpy(b, d_b, num_bytes, cudaMemcpyDeviceToHost);
    cudaMemcpy(a, d_a, num_bytes, cudaMemcpyDeviceToHost);

    print_arrays(a, b, c, num_ints);

    free(a);
    free(b);
    free(c); 

    cudaFree(d_a);
    cudaFree(d_b);
    cudaFree(d_c);
}
