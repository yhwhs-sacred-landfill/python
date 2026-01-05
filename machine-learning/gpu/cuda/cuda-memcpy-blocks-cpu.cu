/* CUDA parallel addition with threads */

#include <stdio.h>
#include <stdlib.h>

__global__ void add_on_gpu(int *a, int *b, int *c) {
    int index = threadIdx.x + blockIdx.x * blockDim.x;
    c[index] = a[index] + b[index];
}

void initialize_buffers(int *a, int *b, int n) {

    int i;

    for (i = 0; i < n; i++) {
        a[i] = 3*i;
        b[i] = -i;
    }

    return;
}

void print_arrays(int *r1, int *r2, int *r3, int size) {

    int i;
    int window = 3;

    for (i = 0; i < window; i++) {
        printf("r1[%d] == %d | r2[%d] == %d | r3[%d] == %d\n",
                i, r1[i], i, r2[i], i, r3[i]);
    }

    printf("--------------------------------\n");

    for (i = size - window; i < size; i++) {
        printf("r1[%d] == %d | r2[%d] == %d | r3[%d] == %d\n",
                i, r1[i], i, r2[i], i, r3[i]);
    }

    printf("================================\n\n");


}

int main(int argc, char **argv) {

    int *a, *b, *r1, *r2, *r3;
    int *d_a, *d_b, *d_r1, *d_r2, *d_r3;

    int num_ints = 1<<22; // 2**22 == 4194304

    int threads_per_block = 512;
    int num_blocks = num_ints / threads_per_block;
    int num_bytes = num_ints * sizeof(int);

    a = (int *)malloc(num_bytes);
    b = (int *)malloc(num_bytes);

    r1 = (int *)malloc(num_bytes);
    r2 = (int *)malloc(num_bytes);
    r3 = (int *)malloc(num_bytes);

    cudaMalloc((void **)&d_a, num_bytes);
    cudaMalloc((void **)&d_b, num_bytes);

    cudaMalloc((void **)&d_r1, num_bytes);
    cudaMalloc((void **)&d_r2, num_bytes);
    cudaMalloc((void **)&d_r3, num_bytes);

    initialize_buffers(a, b, num_ints);

    memset(r1, 0, num_bytes);
    memset(r2, 0, num_bytes);
    memset(r3, 0, num_bytes);

    /* Kernel launches are asynchronous.
     *
     * Control returns to the CPU immediately.
     *
     * CPU needs to synchronize before consuming the results.
     * 
     * cudaMemcpy(): Blocks the CPU until the copy is complete. Begins when all CUDA calls have completed.
     * 
     * cudaMemcpyAsync(): Asynchronous, does not block the CPU.
     * 
     * cudaDeviceSynchronize(): Blocks the CPU until all preceding CUDA calls have completed.
     */

    cudaMemcpy(d_a, a, num_bytes, cudaMemcpyHostToDevice);
    cudaMemcpy(d_b, b, num_bytes, cudaMemcpyHostToDevice);

    cudaMemcpy(d_r1, r1, num_bytes, cudaMemcpyHostToDevice);
    cudaMemcpy(d_r2, r2, num_bytes, cudaMemcpyHostToDevice);
    cudaMemcpy(d_r3, r3, num_bytes, cudaMemcpyHostToDevice);

    /* <<<blocks, threads>>> */
    add_on_gpu<<<num_blocks, threads_per_block>>>(d_a, d_b, d_r1);
    add_on_gpu<<<num_blocks, threads_per_block>>>(d_a, d_b, d_r2);
    add_on_gpu<<<num_blocks, threads_per_block>>>(d_a, d_b, d_r3);

    char *banner_template = (char *) \
        "#################################\n"
        "### cudaMemcpy calls performed: %d\n"
        "#################################\n";

    printf(banner_template, 0);

    print_arrays(r1, r2, r3, num_ints);

    cudaMemcpy(r1, d_r1, num_bytes, cudaMemcpyDeviceToHost);

    printf(banner_template, 1);

    print_arrays(r1, r2, r3, num_ints);

    cudaMemcpy(r2, d_r2, num_bytes, cudaMemcpyDeviceToHost);

    printf(banner_template, 2);

    print_arrays(r1, r2, r3, num_ints);

    cudaMemcpy(r3, d_r3, num_bytes, cudaMemcpyDeviceToHost);

    printf(banner_template, 3);

    print_arrays(r1, r2, r3, num_ints);

    free(a);
    free(b);
    free(r1);
    free(r2);
    free(r3);

    cudaFree(d_a);
    cudaFree(d_b);
    cudaFree(d_r1);
    cudaFree(d_r2);
    cudaFree(d_r3);
}
