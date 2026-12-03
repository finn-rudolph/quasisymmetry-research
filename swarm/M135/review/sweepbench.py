"""Referee of M135: the mechanism of the diagnosis on the workstation.  A forward sweep over a dense n x n triangular
factor stored as in dixon_abcd.c (uint32 rows, lazy mod-p updates of a uint64 vector), in three forms:
  old:     M122's form, an OpenMP region per row (`parallel for simd if (n - i > THR)`);
  blocked: M135's form, one region per sweep, blocks of 512 rows, two barriers per block;
  serial:  one thread, no OpenMP region.
Each is timed under OMP_WAIT_POLICY=PASSIVE and ACTIVE; the results of all forms are compared (same vector).
Usage: sweepbench.py SCRATCH_DIR N THREADS THR"""
import subprocess
import sys
from pathlib import Path

sc, n, th, thr = Path(sys.argv[1]), sys.argv[2], sys.argv[3], sys.argv[4]
sc.mkdir(parents=True, exist_ok=True)
src = sc / "sweepbench.c"
src.write_text(r'''
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <omp.h>
static const uint64_t pp = 2147483647ULL;
int main(int argc, char **argv) {
    int64_t n = atol(argv[1]), THR = atol(argv[3]); int mode = atoi(argv[2]);   /* 0 old, 1 blocked, 2 serial */
    uint64_t M = (((uint64_t) 1 << 63) / pp) * pp;
    uint32_t *A = malloc((size_t) n * n * 4); uint64_t *b = malloc(n * 8);
    uint64_t s = 88172645463325252ULL;
    #pragma omp parallel for schedule(static)
    for (int64_t i = 0; i < n; i++) { uint64_t z = s ^ (uint64_t) i * 0x9E3779B97F4A7C15ULL;
        for (int64_t j = 0; j < n; j++) { z ^= z << 13; z ^= z >> 7; z ^= z << 17; A[(size_t) i * n + j] = (uint32_t) (z % pp); } }
    for (int64_t i = 0; i < n; i++) b[i] = (uint64_t) (i * 7919 + 1) % pp;
    double t0 = omp_get_wtime();
    int64_t regions = 0;
    if (mode == 0) {
        for (int64_t i = 0; i < n; i++) {
            uint64_t zi = b[i] % pp; b[i] = zi;
            if (zi && i + 1 < n) { uint64_t w = pp - zi; const uint32_t *row = A + (size_t) i * n;
                if (n - i > THR) regions++;
                #pragma omp parallel for simd schedule(static) if (n - i > THR)
                for (int64_t j = i + 1; j < n; j++) { uint64_t a = b[j] + (uint64_t) row[j] * w; b[j] = a >= M ? a - M : a; } }
        }
    } else if (mode == 1) {
        const int64_t SWB = 512;
        #pragma omp parallel
        { int T_ = omp_get_num_threads(), t_ = omp_get_thread_num();
          for (int64_t i0 = 0; i0 < n; i0 += SWB) { int64_t i1 = i0 + SWB < n ? i0 + SWB : n;
            #pragma omp single
            for (int64_t i = i0; i < i1; i++) { uint64_t zi = b[i] % pp; b[i] = zi; if (!zi) continue; uint64_t w = pp - zi;
                const uint32_t *row = A + (size_t) i * n; for (int64_t j = i + 1; j < i1; j++) { uint64_t a = b[j] + (uint64_t) row[j] * w; b[j] = a >= M ? a - M : a; } }
            int64_t nc = n - i1;
            if (nc > 0) { int64_t ja = i1 + nc * t_ / T_, jb = i1 + nc * (t_ + 1) / T_;
              for (int64_t i = i0; i < i1; i++) { uint64_t zi = b[i]; if (!zi) continue; uint64_t w = pp - zi; const uint32_t *row = A + (size_t) i * n;
                #pragma omp simd
                for (int64_t j = ja; j < jb; j++) { uint64_t a = b[j] + (uint64_t) row[j] * w; b[j] = a >= M ? a - M : a; } } }
            #pragma omp barrier
          } }
    } else {
        for (int64_t i = 0; i < n; i++) { uint64_t zi = b[i] % pp; b[i] = zi; if (!zi) continue; uint64_t w = pp - zi; const uint32_t *row = A + (size_t) i * n;
            for (int64_t j = i + 1; j < n; j++) { uint64_t a = b[j] + (uint64_t) row[j] * w; b[j] = a >= M ? a - M : a; } }
    }
    double t1 = omp_get_wtime();
    uint64_t h = 1469598103934665603ULL; for (int64_t i = 0; i < n; i++) h = (h ^ (b[i] % pp)) * 1099511628211ULL;
    printf("%s n=%ld threads=%d regions=%ld time=%.3f s (%.1f us per region) hash=%016lx\n", mode == 0 ? "old" : mode == 1 ? "blocked" : "serial",
           (long) n, omp_get_max_threads(), (long) regions, t1 - t0, regions ? 1e6 * (t1 - t0) / regions : 0.0, (unsigned long) h);
    return 0; }
''')
exe = sc / "sweepbench"
subprocess.run(["cc", "-O3", "-march=native", "-fopenmp", str(src), "-o", str(exe)], check=True)
import os
for pol in ("PASSIVE", "ACTIVE"):
    for mode in ("0", "1", "2"):
        env = dict(os.environ, OMP_NUM_THREADS=th, OMP_WAIT_POLICY=pol)
        out = subprocess.run([str(exe), n, mode, thr], env=env, capture_output=True, text=True).stdout.strip()
        print(f"{pol:7s} {out}", flush=True)
