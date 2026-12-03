/* M135: read bandwidth of the node with T threads: sum of a 32 GB array of uint32 (each thread its own contiguous
   part, first touched by itself), 5 passes; and the same with the pages first touched by thread 0 only. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <omp.h>
#include <string.h>
int main(int argc, char **argv)
{
    size_t n = (size_t) ((argc > 1 ? atof(argv[1]) : 32.0) * 1073741824.0 / 4);
    for (int mode = 0; mode < 2; mode++) {
        uint32_t *a = malloc(n * 4);
        if (mode == 0) {
            #pragma omp parallel for schedule(static)
            for (size_t i = 0; i < n; i++) a[i] = (uint32_t) i;
        } else for (size_t i = 0; i < n; i++) a[i] = (uint32_t) i;
        uint64_t s = 0;
        double t0 = omp_get_wtime();
        for (int pass = 0; pass < 5; pass++) {
            #pragma omp parallel for schedule(static) reduction(+:s)
            for (size_t i = 0; i < n; i++) s += a[i];
        }
        double t = omp_get_wtime() - t0;
        printf("BW %s: %.1f GB/s with %d threads (checksum %lu)\n", mode ? "pages on thread 0's node" : "first touch by the readers",
               5.0 * n * 4 / t / 1e9, omp_get_max_threads(), (unsigned long) s);
        fflush(stdout);
        free(a);
    }
    return 0;
}
