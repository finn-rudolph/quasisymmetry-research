#define _DEFAULT_SOURCE
/* M120: p-adic (Dixon) lifting for  y A[R, :] = e_t  on a Macaulay matrix, with a triangular block taken out.

   Input (binary, little-endian int64): N, r, r1, p, nt; then nt pairs (col, val): the right-hand side e_t (a sparse
   integer vector); then r1 pairs (column, row): the "pivot rows", pivot columns ascending; then for each of the N
   rows: nnz, then nnz triples (col, hi, lo) with val = hi * 2^32 + lo, 0 <= lo < 2^32.  A is the N x r integer
   matrix (sparse rows, |val| < 2^78 so that the 128-bit sums of the residual cannot overflow), p a prime < 2^31.  Required: the pivot row of column c has its first non-zero
   entry at column c (so the pivot rows are triangular on the pivot columns), and A has rank r mod p.
   1. Schur complement mod p: every other row is reduced by the pivot rows (sparse), its entries on the r2 = r - r1
      non-pivot columns form a row of the dense matrix S ((N - r1) x r2).
   2. LU decomposition of S mod p in place (row pivoting, 64-bit entries with lazy reduction; no temporaries, so
      the memory is 8 bytes per entry of S): the first r2 permuted rows are the rows R2.
      R = pivot rows + R2;  A[R, :] is square and regular mod p.
   3. On each command "n" from stdin: n lifting steps.  State: integer vector d (d = e_t at the start).
        x = solution of x A[R, :] = d mod p  (reduction by the pivot rows, two triangular sweeps over the LU of S,
            a second reduction)
        d = (d - x A[R, :]) / p   (exact; 128-bit integers);  the digits x (uint32, r of them) go to the output.
      After S steps  y = sum_{s < S} x_s p^s  satisfies  y A[R, :] = e_t  modulo p^S.  Command "0" ends.
   Output file: int64 r, p; then R (r int64, in the order of the digits); then the digit blocks.
   The caller reconstructs the rational solution and CHECKS it exactly; nothing here is trusted.

   Probe mode (dixon_abcd IN OUT THREADS probe NT; used by lane/luprobe.py): the columns are ALL the monomials, the
   last NT of them are "target" columns, the right-hand side is ignored.  Step 2 becomes an elimination with column
   skipping (a column of the dense block without a pivot is left out), so the rank of A mod p and a set of pivot
   columns come out without a Groebner basis; the pivot rows whose pivot lies in a target column span, on the target
   columns, the intersection of the row space with the span of the target columns (together with the triangular
   pivot rows whose pivot is a target column: the caller adds them).  Output (int64): r1 + rank2, r1,
   rank2, NK; the pivot columns (r1 triangular, then rank2 of the dense block); then NK rows of NT residues (the
   echelon rows of the dense block on the target columns).  No lifting.

   Build: cc -O3 -march=native -fopenmp dixon_abcd.c -o dixon_abcd   (no library needed)
   Usage: dixon_abcd IN OUT THREADS   (commands on stdin; progress lines on stdout) */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>
#include <omp.h>
#include <unistd.h>
#include <sys/mman.h>

typedef __int128 i128;

static double now(void)
{
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return ts.tv_sec + 1e-9 * ts.tv_nsec;
}

static int64_t rd(FILE *f)
{
    int64_t v;
    if (fread(&v, 8, 1, f) != 1) { fprintf(stderr, "short input\n"); exit(2); }
    return v;
}

static int64_t N, r, r1, r2, p, t;
static int64_t *rowptr;
static i128 *val;
static int32_t *col;
static uint32_t *vmod;
static int64_t *pivcol, *pivrow, *ispiv, *dcol, *rest;
static uint64_t *pivinv, pp, M;

static inline uint64_t lazy(uint64_t a) { return a >= M ? a - M : a; }

static uint64_t modinv(uint64_t a)
{
    int64_t r0 = (int64_t) pp, r1_ = (int64_t) (a % pp), s0 = 0, s1 = 1;
    while (r1_) {
        int64_t q = r0 / r1_, tmp = r0 - q * r1_;
        r0 = r1_; r1_ = tmp;
        tmp = s0 - q * s1; s0 = s1; s1 = tmp;
    }
    if (r0 != 1) { fprintf(stderr, "no inverse\n"); exit(2); }
    return (uint64_t) (s0 < 0 ? s0 + (int64_t) pp : s0);
}

/* reduce the vector work (entries < 2^63, length r) by the pivot rows from column `from` on; if u != NULL the
   coefficients are stored there (index: pivot number) */
static void reduce(uint64_t *work, int64_t from, uint32_t *u)
{
    for (int64_t k = 0; k < r1; k++) {
        int64_t c = pivcol[k];
        if (c < from) { if (u) u[k] = 0; continue; }
        uint64_t a = work[c] % pp;
        if (!a) { if (u) u[k] = 0; work[c] = 0; continue; }
        uint64_t coef = (a * pivinv[k]) % pp;
        if (u) u[k] = (uint32_t) coef;
        uint64_t w = pp - coef;
        int64_t i = pivrow[k];
        for (int64_t e = rowptr[i]; e < rowptr[i + 1]; e++)
            work[col[e]] = lazy(work[col[e]] + (uint64_t) vmod[e] * w);
        work[c] = 0;
    }
}

int main(int argc, char **argv)
{
    int probe = argc == 6 && !strcmp(argv[4], "probe");
    if (argc != 4 && !probe) { fprintf(stderr, "usage: dixon_abcd IN OUT THREADS [probe NT]\n"); return 2; }
    int64_t ntc = probe ? atol(argv[5]) : 0;
    int threads = atoi(argv[3]);
    omp_set_num_threads(threads);
    double t0 = now();
    FILE *in = fopen(argv[1], "rb");
    if (!in) { perror("input"); return 2; }
    N = rd(in); r = rd(in); r1 = rd(in); p = rd(in); t = rd(in);          /* t = number of entries of the right-hand side */
    if (p <= 2 || p >= ((int64_t) 1 << 31) || r <= 0 || (!probe && N < r) || r1 < 0 || r1 > r || t < 1 || t > r) { fprintf(stderr, "bad header\n"); return 2; }
    int64_t *tcol = malloc(t * 8), *tval = malloc(t * 8);
    for (int64_t e = 0; e < t; e++) {
        tcol[e] = rd(in); tval[e] = rd(in);
        if (tcol[e] < 0 || tcol[e] >= r) { fprintf(stderr, "bad right-hand side\n"); return 2; }
    }
    r2 = r - r1; pp = (uint64_t) p; M = (((uint64_t) 1 << 63) / pp) * pp;
    pivcol = malloc((r1 + 1) * 8); pivrow = malloc((r1 + 1) * 8); pivinv = malloc((r1 + 1) * 8);
    ispiv = malloc(r * 8); dcol = malloc(r * 8);
    int64_t *rowkind = malloc(N * 8);
    for (int64_t c = 0; c < r; c++) ispiv[c] = -1;
    for (int64_t i = 0; i < N; i++) rowkind[i] = -1;
    for (int64_t k = 0; k < r1; k++) {
        pivcol[k] = rd(in); pivrow[k] = rd(in);
        if (pivcol[k] < 0 || pivcol[k] >= r || pivrow[k] < 0 || pivrow[k] >= N || (k && pivcol[k] <= pivcol[k - 1])
            || rowkind[pivrow[k]] != -1) { fprintf(stderr, "bad pivot list\n"); return 2; }
        ispiv[pivcol[k]] = k; rowkind[pivrow[k]] = k;
    }
    int64_t nd = 0;
    for (int64_t c = 0; c < r; c++) dcol[c] = ispiv[c] < 0 ? nd++ : -1;
    rest = malloc((N - r1 + 1) * 8);
    int64_t nrest = 0;
    for (int64_t i = 0; i < N; i++) if (rowkind[i] < 0) rest[nrest++] = i;
    rowptr = malloc((N + 1) * 8);
    int64_t cap = 1 << 20, nnz = 0;
    col = malloc(cap * 4); val = malloc(cap * sizeof(i128)); vmod = malloc(cap * 4);
    for (int64_t i = 0; i < N; i++) {
        rowptr[i] = nnz;
        int64_t k = rd(in);
        if (nnz + k > cap) {
            while (nnz + k > cap) cap *= 2;
            col = realloc(col, cap * 4); val = realloc(val, cap * sizeof(i128)); vmod = realloc(vmod, cap * 4);
        }
        int64_t first = r; uint32_t lead = 0;
        for (int64_t e = 0; e < k; e++) {
            int64_t c = rd(in), hi = rd(in), lo = rd(in);
            if (c < 0 || c >= r || lo < 0 || lo >= ((int64_t) 1 << 32)) { fprintf(stderr, "bad entry\n"); return 2; }
            i128 v = (i128) hi * ((i128) 1 << 32) + (i128) lo;
            int64_t m = (int64_t) (v % (i128) p); if (m < 0) m += p;
            col[nnz] = (int32_t) c; val[nnz] = v; vmod[nnz] = (uint32_t) m; nnz++;
            if (m && c < first) { first = c; lead = (uint32_t) m; }
        }
        if (rowkind[i] >= 0) {
            if (first != pivcol[rowkind[i]]) { fprintf(stderr, "pivot row %ld is not triangular\n", (long) i); return 2; }
            pivinv[rowkind[i]] = modinv(lead);
        }
    }
    rowptr[N] = nnz;
    fclose(in);
    printf("READ N=%ld r=%ld r1=%ld r2=%ld p=%ld nnz=%ld time %.0f\n", (long) N, (long) r, (long) r1, (long) r2, (long) p, (long) nnz, now() - t0); fflush(stdout);
    /* 1. Schur complement */
    int64_t w2 = r2 > 0 ? r2 : 1;
    uint64_t *Sdata = calloc((size_t) nrest * (size_t) w2, 8);
    uint64_t **S = malloc((nrest + 1) * sizeof(uint64_t *));
    int64_t *P = malloc((nrest + 1) * 8);
    if (!Sdata) { fprintf(stderr, "no memory for the dense block\n"); return 2; }
    for (int64_t q = 0; q < nrest; q++) { S[q] = Sdata + (size_t) q * (size_t) w2; P[q] = q; }
    #pragma omp parallel
    {
        uint64_t *work = malloc(r * 8);
        #pragma omp for schedule(dynamic, 16)
        for (int64_t q = 0; q < nrest; q++) {
            int64_t i = rest[q], first = r;
            memset(work, 0, r * 8);
            for (int64_t e = rowptr[i]; e < rowptr[i + 1]; e++) { work[col[e]] = vmod[e]; if (col[e] < first) first = col[e]; }
            reduce(work, first, NULL);
            for (int64_t c = first; c < r; c++) if (dcol[c] >= 0) S[q][dcol[c]] = work[c] % pp;
        }
        free(work);
    }
    printf("SCHUR %ld x %ld time %.0f\n", (long) nrest, (long) r2, now() - t0); fflush(stdout);
    double tl = now();
    if (probe) {
        /* elimination with column skipping: pivot number `rank` sits in dense column pc[rank] */
        if (ntc < 0 || ntc > r2) { fprintf(stderr, "bad number of target columns\n"); return 2; }
        /* target columns that are triangular pivots (rows supported on target columns only) stay in the triangular
           block; the caller adds those rows to the span.  ntd = the target columns of the dense block (its last ones). */
        int64_t ntd = 0;
        for (int64_t c = r - ntc; c < r; c++) if (dcol[c] >= 0) ntd++;
        int64_t rank = 0, *pc = malloc((r2 + 1) * 8), *dorig = malloc((r2 + 1) * 8);
        for (int64_t c = 0; c < r; c++) if (dcol[c] >= 0) dorig[dcol[c]] = c;
        for (int64_t k = 0; k < r2 && rank < nrest; k++) {
            int64_t q = -1;
            for (int64_t i = rank; i < nrest; i++) {
                uint64_t a = S[i][k] % pp;
                S[i][k] = a;
                if (a) { q = i; break; }
            }
            if (q < 0) continue;
            if (q != rank) { uint64_t *tr = S[rank]; S[rank] = S[q]; S[q] = tr; }
            uint64_t *pr = S[rank];
            for (int64_t j = k; j < r2; j++) pr[j] %= pp;
            uint64_t inv = modinv(pr[k]);
            #pragma omp parallel for schedule(static)
            for (int64_t i = rank + 1; i < nrest; i++) {
                uint64_t *ri = S[i];
                uint64_t a = ri[k] % pp;
                ri[k] = 0;
                if (!a) continue;
                uint64_t w = pp - (a * inv) % pp;
                #pragma omp simd
                for (int64_t j = k + 1; j < r2; j++) {
                    uint64_t x_ = ri[j] + pr[j] * w;
                    ri[j] = x_ >= M ? x_ - M : x_;
                }
            }
            pc[rank++] = k;
            if (rank % 1000 == 0) { printf("PROBE pivot %ld at dense column %ld of %ld time %.0f\n", (long) rank, (long) k + 1, (long) r2, now() - tl); fflush(stdout); }
        }
        int64_t nk = 0;
        for (int64_t a = 0; a < rank; a++) if (pc[a] >= r2 - ntd) nk++;
        FILE *out = fopen(argv[2], "wb");
        if (!out) { perror("output"); return 2; }
        int64_t head[4] = { r1 + rank, r1, rank, nk };
        fwrite(head, 8, 4, out);
        fwrite(pivcol, 8, r1, out);
        for (int64_t a = 0; a < rank; a++) fwrite(&dorig[pc[a]], 8, 1, out);
        int64_t *krow = malloc((ntc + 1) * 8);
        for (int64_t a = 0; a < rank; a++) {
            if (pc[a] < r2 - ntd) continue;
            memset(krow, 0, (ntc + 1) * 8);
            for (int64_t j = pc[a]; j < r2; j++) krow[dorig[j] - (r - ntc)] = (int64_t) (S[a][j] % pp);
            fwrite(krow, 8, ntc, out);
        }
        fclose(out);
        printf("PROBE rank=%ld (triangular %ld, dense %ld of %ld columns, %ld rows) target pivots %ld time %.0f\n",
               (long) (r1 + rank), (long) r1, (long) rank, (long) r2, (long) nrest, (long) nk, now() - t0);
        fflush(stdout);
        return 0;
    }
    /* 2. LU of S in place: afterwards row k (k < r2) holds the multipliers L[k][j] (j < k) and U[k][j] (j >= k) */
    for (int64_t k = 0; k < r2; k++) {
        int64_t q = -1;
        for (int64_t i = k; i < nrest; i++) {
            uint64_t a = S[i][k] % pp;
            S[i][k] = a;
            if (a) { q = i; break; }
        }
        if (q < 0) { printf("FAIL rank (column %ld of the dense block)\n", (long) k); return 3; }
        if (q != k) { uint64_t *tr = S[k]; S[k] = S[q]; S[q] = tr; int64_t ti = P[k]; P[k] = P[q]; P[q] = ti; }
        uint64_t *pr = S[k];
        for (int64_t j = k; j < r2; j++) pr[j] %= pp;
        uint64_t inv = modinv(pr[k]);
        #pragma omp parallel for schedule(static)
        for (int64_t i = k + 1; i < nrest; i++) {
            uint64_t *ri = S[i];
            uint64_t a = ri[k] % pp;
            if (!a) { ri[k] = 0; continue; }
            uint64_t m = (a * inv) % pp;
            ri[k] = m;
            uint64_t w = pp - m;
            #pragma omp simd
            for (int64_t j = k + 1; j < r2; j++) {
                uint64_t x_ = ri[j] + pr[j] * w;
                ri[j] = x_ >= M ? x_ - M : x_;
            }
        }
        if (k % 1000 == 999) { printf("LU column %ld of %ld time %.0f\n", (long) k + 1, (long) r2, now() - tl); fflush(stdout); }
    }
    printf("LU rank=%ld time %.0f\n", (long) r2, now() - t0); fflush(stdout);
    uint64_t *invd = malloc((r2 + 1) * 8);
    for (int64_t i = 0; i < r2; i++) invd[i] = modinv(S[i][i]);
    /* pack the r2 pivot rows to 32 bits in place (all their entries are reduced): half the memory traffic per sweep;
       the freed halves and the rows that are not pivot rows go back to the system */
    #pragma omp parallel for schedule(static)
    for (int64_t i = 0; i < r2; i++) {
        uint64_t *src = S[i];
        uint32_t *dst = (uint32_t *) S[i];
        for (int64_t j = 0; j < r2; j++) dst[j] = (uint32_t) (src[j] % pp);
    }
    {
        uintptr_t page = (uintptr_t) sysconf(_SC_PAGESIZE);
        for (int64_t i = 0; i < nrest; i++) {
            uintptr_t lo = (uintptr_t) S[i] + (i < r2 ? (uintptr_t) r2 * 4 : 0), hi = (uintptr_t) S[i] + (uintptr_t) w2 * 8;
            lo = (lo + page - 1) / page * page; hi = hi / page * page;
            if (hi > lo) madvise((void *) lo, hi - lo, MADV_DONTNEED);
        }
    }
    int64_t *R = malloc(r * 8);                      /* rows in the order of the digits */
    for (int64_t k = 0; k < r1; k++) R[k] = pivrow[k];
    for (int64_t k = 0; k < r2; k++) R[r1 + k] = rest[P[k]];
    FILE *out = fopen(argv[2], "wb");
    if (!out) { perror("output"); return 2; }
    int64_t head[2] = { r, p };
    fwrite(head, 8, 2, out);
    fwrite(R, 8, r, out);
    fflush(out);
    /* 3. lifting */
    i128 *d = calloc(r, sizeof(i128)), *v = malloc(r * sizeof(i128));
    uint64_t *work = malloc(r * 8), *b = malloc((r2 + 1) * 8);
    uint32_t *x = malloc(r * 4);
    for (int64_t e = 0; e < t; e++) d[tcol[e]] += tval[e];
    long total = 0, n;
    printf("READY\n"); fflush(stdout);
    while (scanf("%ld", &n) == 1 && n > 0) {
        for (long s = 0; s < n; s++) {
            for (int64_t j = 0; j < r; j++) {
                int64_t m = (int64_t) (d[j] % (i128) p);
                if (m < 0) m += p;
                work[j] = (uint64_t) m;
            }
            /* pass A: reduce by the pivot rows; the dense part of the right-hand side is left on the non-pivot columns */
            reduce(work, 0, NULL);
            for (int64_t c = 0; c < r; c++) if (dcol[c] >= 0) b[dcol[c]] = work[c] % pp;
            /* y2 (L_top U) = b:  U^T z = b (forward over the rows of U), then L_top^T y2 = z (backward over the rows of L) */
            for (int64_t i = 0; i < r2; i++) {
                uint64_t zi = ((b[i] % pp) * invd[i]) % pp;
                b[i] = zi;
                if (zi && i + 1 < r2) {
                    uint64_t w = pp - zi;
                    const uint32_t *row = (const uint32_t *) S[i];
                    #pragma omp parallel for simd schedule(static) if (r2 - i > 16384)
                    for (int64_t j = i + 1; j < r2; j++) {
                        uint64_t a = b[j] + (uint64_t) row[j] * w;
                        b[j] = a >= M ? a - M : a;
                    }
                }
            }
            for (int64_t i = r2 - 1; i >= 0; i--) {
                uint64_t xi = b[i] % pp;
                x[r1 + i] = (uint32_t) xi;
                if (xi && i > 0) {
                    uint64_t w = pp - xi;
                    const uint32_t *row = (const uint32_t *) S[i];
                    #pragma omp parallel for simd schedule(static) if (i > 16384)
                    for (int64_t j = 0; j < i; j++) {
                        uint64_t a = b[j] + (uint64_t) row[j] * w;
                        b[j] = a >= M ? a - M : a;
                    }
                }
            }
            /* pass B: work = d - y2 A[R2, :] mod p, then the coefficients of the pivot rows */
            for (int64_t j = 0; j < r; j++) {
                int64_t m = (int64_t) (d[j] % (i128) p);
                if (m < 0) m += p;
                work[j] = (uint64_t) m;
            }
            for (int64_t k = 0; k < r2; k++) {
                if (!x[r1 + k]) continue;
                uint64_t w = pp - x[r1 + k];
                int64_t i = R[r1 + k];
                for (int64_t e = rowptr[i]; e < rowptr[i + 1]; e++)
                    work[col[e]] = lazy(work[col[e]] + (uint64_t) vmod[e] * w);
            }
            reduce(work, 0, x);
            for (int64_t c = 0; c < r; c++) if (work[c] % pp) { printf("FAIL the solve mod p is wrong at step %ld\n", total); return 3; }
            /* d = (d - x A[R, :]) / p */
            memset(v, 0, r * sizeof(i128));
            for (int64_t k = 0; k < r; k++) {
                if (!x[k]) continue;
                int64_t i = R[k];
                for (int64_t e = rowptr[i]; e < rowptr[i + 1]; e++)
                    v[col[e]] += val[e] * (i128) x[k];
            }
            int zero = 1;
            for (int64_t j = 0; j < r; j++) {
                i128 q = d[j] - v[j];
                if (q % (i128) p != 0) { printf("FAIL inexact division at step %ld\n", total); return 3; }
                d[j] = q / (i128) p;
                if (d[j] != 0) zero = 0;
            }
            fwrite(x, 4, r, out);
            total++;
            if (zero) { printf("ZERO residual after %ld steps\n", total); break; }
        }
        fflush(out);
        printf("BATCH total=%ld time %.0f\n", total, now() - t0); fflush(stdout);
    }
    fclose(out);
    return 0;
}
