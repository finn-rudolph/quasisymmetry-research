#define _DEFAULT_SOURCE
/* M135's copy of M122's dixon_abcd.c (M120's program with the LU file).  M135 changes only the lifting and the
   reading of the LU file, not the LU or the digits:
   - the two triangular sweeps per step are blocked (ABCD_SWEEP_B rows, default 512, per block: one thread solves the
     block's small triangle, then all threads update their share of the remaining columns), inside one parallel
     region per sweep: 2 barriers per block instead of an OpenMP region per row (M120/M122: about 424000 regions per
     step at r2 = 228714, each a futex sleep and wake-up under OMP_WAIT_POLICY=PASSIVE: 26-255 s per step on the
     cluster).  ABCD_OLDSWEEP=1 runs M122's sweeps (for timing and for the comparison of the digits).
   - the sparse products of a step (pass B and the exact update of the residual) run by columns of A[R, :] in
     parallel; the residual mod p is taken in parallel; the two reductions by the triangular pivot rows run in parallel
     by levels (`preduce`; ABCD_PREDUCE=0 gives M122's sequential `reduce`).
   - the LU file is read in parallel (pread); ABCD_LUFILE may name it, and a file so named is only read: if it does not
     fit, the program stops (FAIL) instead of computing and writing an LU.
   - the digit file OUT holds the digits of the current batch only (it is reset at every batch; ABCD_DIGITS_KEEP=1
     keeps M122's growing file), so that 40000 steps do not leave 70 GB of digits on disk.
   - a line `TIMES per step ..` before each `BATCH` line.
   The digits are the same as M122's (the solution mod p of a regular system is unique; tested bit for bit).

   M120: p-adic (Dixon) lifting for  y A[R, :] = e_t  on a Macaulay matrix, with a triangular block taken out.

   Input (binary, little-endian int64): N, r, r1, p, nt; then nt pairs (col, val): the right-hand side e_t (a sparse
   integer vector); then r1 pairs (column, row): the "pivot rows", pivot columns ascending; then for each of the N
   rows: nnz, then nnz triples (col, hi, lo) with val = hi * 2^32 + lo, 0 <= lo < 2^32.  A is the N x r integer
   matrix (sparse rows, |val| < 2^78 so that the 128-bit sums of the residual cannot overflow), p a prime < 2^31.  Required: the pivot row of column c has its first non-zero
   entry at column c (so the pivot rows are triangular on the pivot columns), and A has rank r mod p.
   1. Schur complement mod p: every other row is reduced by the pivot rows (sparse), its entries on the r2 = r - r1
      non-pivot columns form a row of the dense matrix S ((N - r1) x r2).
   2. LU decomposition of S mod p in place (row pivoting, 64-bit entries with lazy reduction; no temporaries, so
      the memory is 8 bytes per entry of S): the first r2 permuted rows are the rows R2.
      The elimination is blocked (64 pivots at a time, delayed updates applied tile by tile; `eliminate`), so that
      the matrix is read once per block and not once per pivot; ABCD_BLOCK=1 in the environment gives the plain loop.
      R = pivot rows + R2;  A[R, :] is square and regular mod p.
   3. On each command "n" from stdin: n lifting steps.  State: integer vector d (d = e_t at the start).
        x = solution of x A[R, :] = d mod p  (reduction by the pivot rows, two triangular sweeps over the LU of S,
            a second reduction)
        d = (d - x A[R, :]) / p   (exact; 128-bit integers);  the digits x (uint32, r of them) go to the output.
      After S steps  y = sum_{s < S} x_s p^s  satisfies  y A[R, :] = e_t  modulo p^S.  Command "0" ends.
   Output file: int64 r, p; then R (r int64, in the order of the digits); then the digit blocks.
   After every batch the residual d is also written to OUT.d (r values of 16 bytes); `dixon_abcd IN OUT THREADS
   resume DFILE` starts the lifting from such a residual instead of e_t (the LU is computed again; the digits
   written are those of the continuation).  lane/maccert.py keeps the matching partial solution (--solver abcd).
   The caller reconstructs the rational solution and CHECKS it exactly; nothing here is trusted.

   Probe mode (dixon_abcd IN OUT THREADS probe NT; used by lane/luprobe.py): the columns are ALL the monomials, the
   last NT of them are "target" columns, the right-hand side is ignored.  Step 2 becomes an elimination with column
   skipping (a column of the dense block without a pivot is left out), so the rank of A mod p and a set of pivot
   columns come out without a Groebner basis; the pivot rows whose pivot lies in a target column span, on the target
   columns, the intersection of the row space with the span of the target columns (together with the triangular
   pivot rows whose pivot is a target column: the caller adds them).  Output (int64): r1 + rank2, r1,
   rank2, NK; the pivot columns (r1 triangular, then rank2 of the dense block); then NK rows of NT residues (the
   echelon rows of the dense block on the target columns).  No lifting.  With ABCD_S32=1 in the environment the
   dense block is stored in 32 bits (`eliminate32`): 4 bytes per entry instead of 8.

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
#include <fcntl.h>
#include <sys/types.h>

typedef __int128 i128;

static double now(void)
{
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return ts.tv_sec + 1e-9 * ts.tv_nsec;
}

static uint64_t fph = 1469598103934665603ULL;   /* M122: fingerprint of the input (every int64 read), for the checkpoint */
static int64_t rd(FILE *f)
{
    int64_t v;
    if (fread(&v, 8, 1, f) != 1) { fprintf(stderr, "short input\n"); exit(2); }
    fph = (fph ^ (uint64_t) v) * 1099511628211ULL;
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

/* M135: the reduction by the pivot rows in parallel, for the lifting.  The pivot rows T (r1 x r, row k with its first
   non-zero entry at column pivcol[k]) are kept by columns; the coefficient of pivot k is
       coef_k = (w0[c_k] - sum_{k' < k} coef_k' T[k'][c_k]) / T[k][c_k]     (c_k = pivcol[k]),
   and only pivots k' < k have an entry at c_k (their first entries lie left of it).  The pivots are sorted into levels
   (level k = 1 + the largest level of the k' it needs), and a level is done in parallel; runs of consecutive small
   levels go to one thread.  Then the final w on every non-pivot column is a dot product with the coefficients.  Same
   values mod p as reduce(): the coefficients and the reduced vector are those of the sequential sweep. */
static int64_t *tptr, *grp, ngrp;      /* grp: [start, end, parallel?] triples over the pivot order lvp */
static int32_t *tk, *lvp;
static uint32_t *tv, *coefs;

static void preduce_init(void)
{
    double t0_ = now();
    tptr = calloc(r + 1, 8);
    for (int64_t k = 0; k < r1; k++) {
        int64_t i = pivrow[k];
        for (int64_t e = rowptr[i]; e < rowptr[i + 1]; e++) if (col[e] != pivcol[k]) tptr[col[e] + 1]++;
    }
    for (int64_t c = 0; c < r; c++) tptr[c + 1] += tptr[c];
    int64_t nt = tptr[r];
    tk = malloc((nt + 1) * 4); tv = malloc((nt + 1) * 4);
    int64_t *fill = malloc((r + 1) * 8);
    memcpy(fill, tptr, r * 8);
    for (int64_t k = 0; k < r1; k++) {                 /* in pivot order: each column's entries sorted by k */
        int64_t i = pivrow[k];
        for (int64_t e = rowptr[i]; e < rowptr[i + 1]; e++) {
            if (col[e] == pivcol[k]) continue;
            int64_t q = fill[col[e]]++;
            tk[q] = (int32_t) k; tv[q] = vmod[e];
        }
    }
    free(fill);
    int32_t *lev = malloc((r1 + 1) * 4);
    int32_t nlev = 0;
    for (int64_t k = 0; k < r1; k++) {
        int64_t c = pivcol[k];
        int32_t L = 0;
        for (int64_t e = tptr[c]; e < tptr[c + 1]; e++) {
            if (tk[e] >= k) { fprintf(stderr, "preduce: pivot rows not triangular\n"); exit(2); }
            if (lev[tk[e]] + 1 > L) L = lev[tk[e]] + 1;
        }
        lev[k] = L;
        if (L + 1 > nlev) nlev = L + 1;
    }
    int64_t *lcnt = calloc(nlev + 1, 8);
    for (int64_t k = 0; k < r1; k++) lcnt[lev[k] + 1]++;
    for (int32_t L = 0; L < nlev; L++) lcnt[L + 1] += lcnt[L];
    lvp = malloc((r1 + 1) * 4);
    {
        int64_t *f2 = malloc((nlev + 1) * 8);
        memcpy(f2, lcnt, nlev * 8);
        for (int64_t k = 0; k < r1; k++) lvp[f2[lev[k]]++] = (int32_t) k;     /* levels in order, k ascending inside */
        free(f2);
    }
    const int64_t SMALL = 256;
    grp = malloc((3 * (nlev + 1) + 3) * 8);
    ngrp = 0;
    int64_t nbig = 0;
    for (int32_t L = 0; L < nlev; ) {
        int64_t a = lcnt[L], b_ = lcnt[L + 1];
        if (b_ - a >= SMALL) { grp[3 * ngrp] = a; grp[3 * ngrp + 1] = b_; grp[3 * ngrp + 2] = 1; ngrp++; nbig++; L++; continue; }
        int32_t L2 = L;
        while (L2 < nlev && lcnt[L2 + 1] - lcnt[L2] < SMALL) L2++;
        grp[3 * ngrp] = a; grp[3 * ngrp + 1] = lcnt[L2]; grp[3 * ngrp + 2] = 0; ngrp++;
        L = L2;
    }
    coefs = malloc((r1 + 1) * 4);
    free(lev); free(lcnt);
    printf("PREDUCE %ld pivot rows, %ld entries off the pivots, %d levels, %ld groups (%ld parallel), %.0f s\n",
           (long) r1, (long) nt, nlev, (long) ngrp, (long) nbig, now() - t0_);
    fflush(stdout);
}

static inline void preduce_one(const uint64_t *w0, int64_t k)
{
    int64_t c = pivcol[k];
    uint64_t acc = w0[c];
    for (int64_t e = tptr[c]; e < tptr[c + 1]; e++) {
        uint32_t ck = coefs[tk[e]];
        if (ck) acc = lazy(acc + (uint64_t) tv[e] * (pp - ck));
    }
    uint64_t a = acc % pp;
    coefs[k] = a ? (uint32_t) ((a * pivinv[k]) % pp) : 0;
}

/* w0: r values < 2^63; u (r1 values, or NULL): the coefficients; wnp[c] for every non-pivot column c: the reduced
   vector mod p (pivot columns: not written). */
static void preduce(const uint64_t *w0, uint32_t *u, uint64_t *wnp)
{
    #pragma omp parallel
    {
        for (int64_t g = 0; g < ngrp; g++) {
            int64_t a = grp[3 * g], b_ = grp[3 * g + 1];
            if (grp[3 * g + 2]) {
                #pragma omp for schedule(dynamic, 64)
                for (int64_t q = a; q < b_; q++) preduce_one(w0, lvp[q]);
            } else {
                #pragma omp single
                for (int64_t q = a; q < b_; q++) preduce_one(w0, lvp[q]);
            }
        }
        #pragma omp for schedule(dynamic, 4096)
        for (int64_t c = 0; c < r; c++) {
            if (ispiv[c] >= 0) continue;
            uint64_t acc = w0[c];
            for (int64_t e = tptr[c]; e < tptr[c + 1]; e++) {
                uint32_t ck = coefs[tk[e]];
                if (ck) acc = lazy(acc + (uint64_t) tv[e] * (pp - ck));
            }
            wnp[c] = acc % pp;
        }
    }
    if (u) memcpy(u, coefs, r1 * 4);
}

/* Blocked elimination of the dense block S (nrest rows of length r2 behind the row pointers S[]; entries < M, lazily
   reduced), B pivots at a time: the updates of the rows below a block are delayed and applied in one pass, column
   tile by column tile, so that the matrix is read once per block instead of once per pivot.
   probe = 1: column skipping; pc[a] = the column of pivot a; the pivot rows end at the positions 0..rank-1, reduced
              mod p and up to date from their pivot column on (the rest of every row is not meaningful).  Returns the rank.
   probe = 0: in-place LU with row pivoting (P is permuted with the rows): afterwards row k holds the multipliers
              L[k][j] (j < k) and U[k][j] (j >= k).  Returns r2, or -1 - k if column k has no pivot. */
static int64_t eliminate(uint64_t **S, int64_t *P, int64_t nrest, int64_t r2_, int probe, int64_t *pc, int64_t B, double tl)
{
    const int64_t TILE = 2048;
    int64_t rank = 0, k = 0;
    uint32_t *Mm = malloc((size_t) (nrest + 1) * (size_t) B * 4);        /* multipliers of the block, by row position */
    uint64_t *colv = malloc((nrest + 1) * 8), *wk = malloc(B * 8);
    int64_t *cb = malloc(B * 8);
    if (!Mm || !colv) { fprintf(stderr, "no memory for the block multipliers\n"); exit(2); }
    while (k < r2_ && rank < nrest) {
        int64_t rank0 = rank, nb = 0;
        while (nb < B && k < r2_ && rank0 + nb < nrest) {
            int64_t first = rank0 + nb, qmin = nrest;
            for (int64_t t_ = 0; t_ < nb; t_++) wk[t_] = pp - S[rank0 + t_][k];       /* pivot rows are reduced there */
            #pragma omp parallel for schedule(static) reduction(min:qmin)
            for (int64_t i = first; i < nrest; i++) {
                uint64_t v_ = S[i][k] % pp;
                const uint32_t *mi = Mm + (size_t) i * (size_t) B;
                for (int64_t t_ = 0; t_ < nb; t_++) {
                    uint64_t x_ = v_ + (uint64_t) mi[t_] * wk[t_];
                    v_ = x_ >= M ? x_ - M : x_;
                }
                v_ %= pp;
                colv[i] = v_;
                if (v_ && i < qmin) qmin = i;
            }
            if (qmin == nrest) {
                if (!probe) { free(Mm); free(colv); free(wk); free(cb); return -1 - k; }
                k++;
                continue;
            }
            if (qmin != first) {
                uint64_t *tr = S[first]; S[first] = S[qmin]; S[qmin] = tr;
                if (P) { int64_t ti = P[first]; P[first] = P[qmin]; P[qmin] = ti; }
                uint32_t *ma = Mm + (size_t) first * (size_t) B, *mb = Mm + (size_t) qmin * (size_t) B;
                for (int64_t t_ = 0; t_ < nb; t_++) { uint32_t tm = ma[t_]; ma[t_] = mb[t_]; mb[t_] = tm; }
                uint64_t tc = colv[first]; colv[first] = colv[qmin]; colv[qmin] = tc;
            }
            uint64_t *pr = S[first];
            const uint32_t *mp = Mm + (size_t) first * (size_t) B;
            for (int64_t t_ = 0; t_ < nb; t_++) {                 /* bring the new pivot row up to date from column k on */
                if (!mp[t_]) continue;
                uint64_t w = pp - mp[t_];
                const uint64_t *ut = S[rank0 + t_];
                #pragma omp parallel for simd schedule(static) if (r2_ - k > 32768)
                for (int64_t j = k; j < r2_; j++) {
                    uint64_t x_ = pr[j] + ut[j] * w;
                    pr[j] = x_ >= M ? x_ - M : x_;
                }
            }
            #pragma omp parallel for simd schedule(static) if (r2_ - k > 32768)
            for (int64_t j = k; j < r2_; j++) pr[j] %= pp;
            if (pr[k] != colv[first]) { fprintf(stderr, "blocked elimination: inconsistent pivot\n"); exit(2); }
            if (!probe) for (int64_t t_ = 0; t_ < nb; t_++) pr[cb[t_]] = mp[t_];       /* its L part inside the block */
            uint64_t inv = modinv(pr[k]);
            #pragma omp parallel for schedule(static)
            for (int64_t i = first + 1; i < nrest; i++)
                Mm[(size_t) i * (size_t) B + nb] = (uint32_t) ((colv[i] * inv) % pp);
            cb[nb] = k;
            if (pc) pc[first] = k;
            nb++; k++;
        }
        if (nb) {
            int64_t ntile = (r2_ - k + TILE - 1) / TILE;
            #pragma omp parallel for schedule(dynamic, 1)
            for (int64_t tile = 0; tile < ntile; tile++) {
                int64_t j0 = k + tile * TILE, j1 = j0 + TILE < r2_ ? j0 + TILE : r2_;
                for (int64_t i = rank0 + nb; i < nrest; i++) {
                    uint64_t *ri = S[i];
                    const uint32_t *mi = Mm + (size_t) i * (size_t) B;
                    for (int64_t t_ = 0; t_ < nb; t_++) {
                        if (!mi[t_]) continue;
                        uint64_t w = pp - mi[t_];
                        const uint64_t *ut = S[rank0 + t_];
                        #pragma omp simd
                        for (int64_t j = j0; j < j1; j++) {
                            uint64_t x_ = ri[j] + ut[j] * w;
                            ri[j] = x_ >= M ? x_ - M : x_;
                        }
                    }
                }
            }
            if (!probe) {
                #pragma omp parallel for schedule(static)
                for (int64_t i = rank0 + nb; i < nrest; i++)
                    for (int64_t t_ = 0; t_ < nb; t_++) S[i][cb[t_]] = Mm[(size_t) i * (size_t) B + t_];
            }
            rank = rank0 + nb;
            int64_t step = probe ? 10000 : 1000;
            if (rank / step != rank0 / step) {
                printf(probe ? "PROBE pivot %ld at dense column %ld of %ld time %.0f\n" : "LU column %ld (scanned %ld) of %ld time %.0f\n",
                       (long) rank, (long) k, (long) r2_, now() - tl);
                fflush(stdout);
            }
        }
    }
    free(Mm); free(colv); free(wk); free(cb);
    return rank;
}

/* The blocked elimination with column skipping on 32-bit storage (probe mode with ABCD_S32=1 in the environment):
   every entry is kept reduced mod p in a uint32; a row tile is widened to 64 bits, the pivots of the block are
   applied, the tile is reduced and stored again.  Half the memory and half the memory traffic of `eliminate`;
   the same pivots.  pc[a] = the column of pivot a; the pivot rows end at the positions 0..rank-1.  Returns the rank. */
static int64_t eliminate32(uint32_t **S, int64_t nrest, int64_t r2_, int64_t *pc, int64_t B, double tl)
{
    enum { TILE32 = 2048 };
    int64_t rank = 0, k = 0;
    uint32_t *Mm = malloc((size_t) (nrest + 1) * (size_t) B * 4);
    uint64_t *colv = malloc((nrest + 1) * 8), *wk = malloc(B * 8);
    if (!Mm || !colv) { fprintf(stderr, "no memory for the block multipliers\n"); exit(2); }
    while (k < r2_ && rank < nrest) {
        int64_t rank0 = rank, nb = 0;
        while (nb < B && k < r2_ && rank0 + nb < nrest) {
            int64_t first = rank0 + nb, qmin = nrest;
            for (int64_t t_ = 0; t_ < nb; t_++) wk[t_] = pp - S[rank0 + t_][k];
            #pragma omp parallel for schedule(static) reduction(min:qmin)
            for (int64_t i = first; i < nrest; i++) {
                uint64_t v_ = S[i][k];
                const uint32_t *mi = Mm + (size_t) i * (size_t) B;
                for (int64_t t_ = 0; t_ < nb; t_++) {
                    uint64_t x_ = v_ + (uint64_t) mi[t_] * wk[t_];
                    v_ = x_ >= M ? x_ - M : x_;
                }
                v_ %= pp;
                colv[i] = v_;
                if (v_ && i < qmin) qmin = i;
            }
            if (qmin == nrest) { k++; continue; }
            if (qmin != first) {
                uint32_t *tr = S[first]; S[first] = S[qmin]; S[qmin] = tr;
                uint32_t *ma = Mm + (size_t) first * (size_t) B, *mb = Mm + (size_t) qmin * (size_t) B;
                for (int64_t t_ = 0; t_ < nb; t_++) { uint32_t tm = ma[t_]; ma[t_] = mb[t_]; mb[t_] = tm; }
                uint64_t tc = colv[first]; colv[first] = colv[qmin]; colv[qmin] = tc;
            }
            uint32_t *pr = S[first];
            const uint32_t *mp = Mm + (size_t) first * (size_t) B;
            int64_t ntile = (r2_ - k + TILE32 - 1) / TILE32;
            #pragma omp parallel for schedule(static) if (ntile > 16)
            for (int64_t tile = 0; tile < ntile; tile++) {       /* the new pivot row, up to date from column k on */
                uint64_t buf[TILE32];
                int64_t j0 = k + tile * TILE32, j1 = j0 + TILE32 < r2_ ? j0 + TILE32 : r2_;
                for (int64_t j = j0; j < j1; j++) buf[j - j0] = pr[j];
                for (int64_t t_ = 0; t_ < nb; t_++) {
                    if (!mp[t_]) continue;
                    uint64_t w = pp - mp[t_];
                    const uint32_t *ut = S[rank0 + t_];
                    for (int64_t j = j0; j < j1; j++) {
                        uint64_t x_ = buf[j - j0] + (uint64_t) ut[j] * w;
                        buf[j - j0] = x_ >= M ? x_ - M : x_;
                    }
                }
                for (int64_t j = j0; j < j1; j++) pr[j] = (uint32_t) (buf[j - j0] % pp);
            }
            if (pr[k] != colv[first]) { fprintf(stderr, "blocked elimination (32 bits): inconsistent pivot\n"); exit(2); }
            uint64_t inv = modinv(pr[k]);
            #pragma omp parallel for schedule(static)
            for (int64_t i = first + 1; i < nrest; i++)
                Mm[(size_t) i * (size_t) B + nb] = (uint32_t) ((colv[i] * inv) % pp);
            pc[first] = k;
            nb++; k++;
        }
        if (nb) {
            int64_t ntile = (r2_ - k + TILE32 - 1) / TILE32;
            #pragma omp parallel for schedule(dynamic, 1)
            for (int64_t tile = 0; tile < ntile; tile++) {
                uint64_t buf[TILE32];
                int64_t j0 = k + tile * TILE32, j1 = j0 + TILE32 < r2_ ? j0 + TILE32 : r2_;
                for (int64_t i = rank0 + nb; i < nrest; i++) {
                    const uint32_t *mi = Mm + (size_t) i * (size_t) B;
                    int any = 0;
                    for (int64_t t_ = 0; t_ < nb; t_++) if (mi[t_]) { any = 1; break; }
                    if (!any) continue;
                    uint32_t *ri = S[i];
                    for (int64_t j = j0; j < j1; j++) buf[j - j0] = ri[j];
                    for (int64_t t_ = 0; t_ < nb; t_++) {
                        if (!mi[t_]) continue;
                        uint64_t w = pp - mi[t_];
                        const uint32_t *ut = S[rank0 + t_];
                        #pragma omp simd
                        for (int64_t j = j0; j < j1; j++) {
                            uint64_t x_ = buf[j - j0] + (uint64_t) ut[j] * w;
                            buf[j - j0] = x_ >= M ? x_ - M : x_;
                        }
                    }
                    for (int64_t j = j0; j < j1; j++) ri[j] = (uint32_t) (buf[j - j0] % pp);
                }
            }
            rank = rank0 + nb;
            if (rank / 10000 != rank0 / 10000) {
                printf("PROBE pivot %ld at dense column %ld of %ld time %.0f\n", (long) rank, (long) k, (long) r2_, now() - tl);
                fflush(stdout);
            }
        }
    }
    free(Mm); free(colv); free(wk);
    return rank;
}

/* ---------------------------------------------------------------------------------------------------------------
   M122: the probe as a ROW-INCREMENTAL elimination with an append-only checkpoint (probe mode with a 7th argument,
   the checkpoint directory: dixon_abcd IN OUT THREADS probe NT CKDIR).

   Why it gives the same answers as the right-looking probe above: the outputs of the probe are invariants of the row
   space of the dense block S: its rank, its column rank profile (the pivot columns of ANY row echelon form of S are
   the columns not in the span of the columns before them), and the space  rowspace(S) ∩ span(target columns)  (the
   echelon rows whose pivot is a target column span it).  The caller (luprobe.py) only keeps these: the pivot columns
   sorted, and the REDUCED echelon form of the target rows.  So any echelon form will do.

   The rows of S (the Schur complement rows, in the order of `rest`) are taken in chunks of h rows (ABCD_CHUNK, 8192
   by default).  State: E = the echelon rows found so far, each stored from its pivot column on (a staircase), with
   distinct pivot columns.  For each chunk: (1) its rows of S are computed from the sparse input (as in SCHUR);
   (2) they are reduced by E, the rows of E taken in increasing pivot column, B at a time (multipliers first, then
   the update tile by tile, as in `eliminate32`); afterwards they vanish on every pivot column of E; (3) the chunk is
   eliminated with column skipping (`eliminate32`); its pivot rows have new pivot columns and become rows of E.
   E stays an echelon basis of the rows taken so far: its rows have distinct leading columns and span them.

   Checkpoint: the new rows of E are APPENDED to CKDIR/E.bin (int64 pivot column, then the r2 - pc residues as
   uint32), the file is fsync'ed, and CKDIR/E.commit (chunks done, rows of E, bytes, a hash of E.bin, the fingerprint
   of the input) is replaced atomically (write + fsync + rename).  A restart with the same input reads E.bin up to the
   committed length (checking the hash; a partial append is cut off) and continues with the next chunk; a different
   input is refused (exit 2).  Storage and memory: E, i.e. 4 bytes per entry of the staircase, plus one chunk
   (h x r2 x 4 bytes).  Nothing else is kept: the dense block is never allocated. */

static int64_t nE = 0;                       /* rows of E */
static int64_t *Epc, *Eoff, *Eord;           /* per row of E: dense pivot column, offset in Edat; rows sorted by pc */
static uint64_t *Einv;                       /* inverse of the pivot entry */
static uint32_t *Edat;                       /* row e: Edat[Eoff[e] + j - Epc[e]] = entry at dense column j >= Epc[e] */
static size_t Edat_n = 0, Edat_cap = 0;

static uint64_t hmix(uint64_t h, uint64_t v) { return (h ^ v) * 0x100000001b3ULL + (h >> 29); }

static void E_push(int64_t c, const uint32_t *src)       /* append row with pivot c; src[j] for j in [c, r2) */
{
    size_t need = Edat_n + (size_t) (r2 - c);
    if (need > Edat_cap) {
        size_t nc = Edat_cap ? Edat_cap + Edat_cap / 2 : ((size_t) 1 << 20);
        while (nc < need) nc += nc / 2;
        uint32_t *nd = realloc(Edat, nc * 4);
        if (!nd) { fprintf(stderr, "no memory for the echelon rows (%.1f GB)\n", nc * 4.0 / 1073741824.0); exit(2); }
        Edat = nd; Edat_cap = nc;
    }
    memcpy(Edat + Edat_n, src + c, (size_t) (r2 - c) * 4);
    Epc[nE] = c; Eoff[nE] = (int64_t) Edat_n; Einv[nE] = modinv(src[c]);
    Edat_n = need; nE++;
}

/* reduce the rows C[0..hc) (entries < p, dense columns) by E: afterwards they vanish on every pivot column of E */
static void reduce_by_E(uint32_t **C, int64_t hc, int64_t B)
{
    enum { TILE = 2048, RG = 128 };
    if (!nE || !hc) return;
    uint32_t *Mm = malloc((size_t) hc * (size_t) B * 4);
    uint64_t *Tm = malloc((size_t) B * (size_t) B * 8), *ei = malloc(B * 8);
    const uint32_t **er = malloc(B * sizeof *er);
    int64_t *ec = malloc(B * 8);
    if (!Mm || !Tm) { fprintf(stderr, "no memory for the multipliers\n"); exit(2); }
    for (int64_t b0 = 0; b0 < nE; b0 += B) {
        int64_t nb = nE - b0 < B ? nE - b0 : B;
        for (int64_t t_ = 0; t_ < nb; t_++) {
            int64_t e = Eord[b0 + t_];
            er[t_] = Edat + Eoff[e]; ec[t_] = Epc[e]; ei[t_] = Einv[e];
        }
        for (int64_t u = 0; u < nb; u++)                     /* Tm[u][t] = -e_u[c_t]  (u < t) */
            for (int64_t t_ = u + 1; t_ < nb; t_++) Tm[u * B + t_] = (pp - er[u][ec[t_] - ec[u]]) % pp;
        #pragma omp parallel for schedule(static)
        for (int64_t i = 0; i < hc; i++) {                   /* multipliers: m_t = (C_i[c_t] - sum_{u<t} m_u e_u[c_t]) / e_t[c_t] */
            uint32_t *mi = Mm + (size_t) i * (size_t) B;
            const uint32_t *ci = C[i];
            for (int64_t t_ = 0; t_ < nb; t_++) {
                uint64_t v = ci[ec[t_]];
                for (int64_t u = 0; u < t_; u++) {
                    uint64_t x_ = v + (uint64_t) mi[u] * Tm[u * B + t_];
                    v = x_ >= M ? x_ - M : x_;
                }
                mi[t_] = (uint32_t) (((v % pp) * ei[t_]) % pp);
            }
        }
        int64_t c0 = ec[0], ntile = (r2 - c0 + TILE - 1) / TILE, nrg = (hc + RG - 1) / RG;
        #pragma omp parallel for collapse(2) schedule(dynamic, 1)
        for (int64_t tile = 0; tile < ntile; tile++)
            for (int64_t g = 0; g < nrg; g++) {
                uint64_t buf[TILE];
                int64_t j0 = c0 + tile * TILE, j1 = j0 + TILE < r2 ? j0 + TILE : r2;
                int64_t i1 = (g + 1) * RG < hc ? (g + 1) * RG : hc;
                for (int64_t i = g * RG; i < i1; i++) {
                    const uint32_t *mi = Mm + (size_t) i * (size_t) B;
                    int any = 0;
                    for (int64_t t_ = 0; t_ < nb && ec[t_] < j1; t_++) if (mi[t_]) { any = 1; break; }
                    if (!any) continue;
                    uint32_t *ri = C[i];
                    for (int64_t j = j0; j < j1; j++) buf[j - j0] = ri[j];
                    for (int64_t t_ = 0; t_ < nb && ec[t_] < j1; t_++) {
                        if (!mi[t_]) continue;
                        uint64_t w = pp - mi[t_];
                        int64_t js = j0 > ec[t_] ? j0 : ec[t_];
                        const uint32_t *et = er[t_] - ec[t_] + js;      /* entry at column js */
                        uint64_t *bb = buf + (js - j0);
                        int64_t len = j1 - js;
                        #pragma omp simd
                        for (int64_t j = 0; j < len; j++) {
                            uint64_t x_ = bb[j] + (uint64_t) et[j] * w;
                            bb[j] = x_ >= M ? x_ - M : x_;
                        }
                    }
                    for (int64_t j = j0; j < j1; j++) ri[j] = (uint32_t) (buf[j - j0] % pp);
                }
            }
    }
    free(Mm); free(Tm); free(ei); free(er); free(ec);
}

static void write_commit(const char *ckdir, const int64_t *rec, int nrec)
{
    char tmp[4096], fin[4096];
    snprintf(tmp, sizeof tmp, "%s/E.commit.tmp", ckdir);
    snprintf(fin, sizeof fin, "%s/E.commit", ckdir);
    FILE *f = fopen(tmp, "wb");
    if (!f || fwrite(rec, 8, nrec, f) != (size_t) nrec || fflush(f) || fsync(fileno(f)) || fclose(f)) {
        fprintf(stderr, "cannot write the commit record %s\n", tmp); exit(2);
    }
    if (rename(tmp, fin)) { perror("rename of the commit record"); exit(2); }
}

static int probe_chunked(const char *outpath, int64_t nrest, int64_t ntc, const char *ckdir, double t0)
{
    enum { NREC = 14 };
    const int64_t MAGIC = 0x4d31323250524b31LL;           /* "M122PRK1" */
    int64_t h = getenv("ABCD_CHUNK") ? atol(getenv("ABCD_CHUNK")) : 8192;
    int64_t B = getenv("ABCD_BLOCK") ? atol(getenv("ABCD_BLOCK")) : 64;
    if (B < 2) B = 64;
    if (h < 1) h = 8192;
    if (ntc < 0 || ntc > r2) { fprintf(stderr, "bad number of target columns\n"); return 2; }
    int64_t ntd = 0, *dorig = malloc((r2 + 1) * 8);
    for (int64_t c = r - ntc; c < r; c++) if (dcol[c] >= 0) ntd++;
    for (int64_t c = 0; c < r; c++) if (dcol[c] >= 0) dorig[dcol[c]] = c;
    Epc = malloc((r2 + 1) * 8); Eoff = malloc((r2 + 1) * 8); Eord = malloc((r2 + 1) * 8); Einv = malloc((r2 + 1) * 8);
    int64_t *ordtmp = malloc((r2 + 1) * 8);
    char binpath[4096], compath[4096];
    snprintf(binpath, sizeof binpath, "%s/E.bin", ckdir);
    snprintf(compath, sizeof compath, "%s/E.commit", ckdir);
    int64_t done = 0, bytes = 0;
    uint64_t ehash = 1469598103934665603ULL;
    FILE *cf = fopen(compath, "rb");
    FILE *eb;
    if (cf) {                                                /* resume */
        int64_t rec[NREC];
        if (fread(rec, 8, NREC, cf) != NREC) { fprintf(stderr, "short commit record %s\n", compath); return 2; }
        fclose(cf);
        if (rec[0] != MAGIC || (uint64_t) rec[1] != fph || rec[2] != N || rec[3] != r || rec[4] != r1 || rec[5] != p
            || rec[6] != ntc || rec[7] != nrest) {
            fprintf(stderr, "the checkpoint in %s belongs to another input (fingerprint or sizes differ); not resumed\n", ckdir);
            return 2;
        }
        h = rec[8]; done = rec[9]; int64_t ne = rec[10]; bytes = rec[11];
        if (h < 1 || done < 0 || done > (nrest + h - 1) / h || ne < 0 || ne > r2 || bytes < 0) {
            fprintf(stderr, "the commit record %s is not consistent; not resumed\n", compath); return 2;
        }
        double tr = now();
        eb = fopen(binpath, "r+b");
        if (!eb) { fprintf(stderr, "checkpoint %s without %s\n", compath, binpath); return 2; }
        uint32_t *row = malloc((size_t) (r2 + 1) * 4);
        int64_t got = 0;
        for (int64_t e = 0; e < ne; e++) {
            int64_t c;
            if (fread(&c, 8, 1, eb) != 1 || c < 0 || c >= r2) { fprintf(stderr, "bad record %ld in %s\n", (long) e, binpath); return 2; }
            if (fread(row + c, 4, r2 - c, eb) != (size_t) (r2 - c)) { fprintf(stderr, "short record %ld in %s\n", (long) e, binpath); return 2; }
            ehash = hmix(ehash, (uint64_t) c);
            for (int64_t j = c; j < r2; j++) {
                if (row[j] >= pp) { fprintf(stderr, "entry out of range in %s\n", binpath); return 2; }
                ehash = hmix(ehash, row[j]);
            }
            if (!row[c]) { fprintf(stderr, "zero pivot in %s\n", binpath); return 2; }
            E_push(c, row);
            got += 8 + 4 * (r2 - c);
        }
        free(row);
        if (got != bytes || ehash != (uint64_t) rec[12]) { fprintf(stderr, "checkpoint %s does not match its commit record (bytes or hash)\n", binpath); return 2; }
        if (ftruncate(fileno(eb), bytes)) { perror("ftruncate"); return 2; }
        fseek(eb, bytes, SEEK_SET);
        for (int64_t e = 0; e < nE; e++) Eord[e] = e;     /* sort by pivot column (distinct) */
        {
            /* counting sort by pivot column: the pivot columns are distinct and < r2 */
            int64_t *where = malloc((r2 + 1) * 8);
            for (int64_t c = 0; c < r2; c++) where[c] = -1;
            for (int64_t e = 0; e < nE; e++) {
                if (where[Epc[e]] >= 0) { fprintf(stderr, "two rows of the checkpoint with pivot column %ld\n", (long) Epc[e]); return 2; }
                where[Epc[e]] = e;
            }
            int64_t q = 0;
            for (int64_t c = 0; c < r2; c++) if (where[c] >= 0) Eord[q++] = where[c];
            free(where);
        }
        printf("RESUME checkpoint %s: chunk %ld done (chunk size %ld), %ld echelon rows, %.2f GB, read in %.0f s\n", ckdir,
               (long) done, (long) h, (long) nE, bytes / 1073741824.0, now() - tr);
        fflush(stdout);
    } else {
        eb = fopen(binpath, "w+b");                      /* a fresh start (an E.bin without commit record is dropped) */
        if (!eb) { fprintf(stderr, "cannot create %s\n", binpath); return 2; }
    }
    int64_t nchunk = (nrest + h - 1) / h;
    uint32_t *Cd = malloc((size_t) (h < nrest ? h : (nrest ? nrest : 1)) * (size_t) (r2 > 0 ? r2 : 1) * 4);
    uint32_t **Cr = malloc((h + 1) * sizeof(uint32_t *));
    int64_t *pcc = malloc((r2 + 1) * 8);
    if (!Cd || !Cr) { fprintf(stderr, "no memory for a chunk\n"); return 2; }
    printf("CHUNKED probe: %ld rows of the dense block in %ld chunks of %ld, %ld columns; block of %ld echelon rows; checkpoint %s\n",
           (long) nrest, (long) nchunk, (long) h, (long) r2, (long) B, ckdir);
    fflush(stdout);
    for (int64_t j = done; j < nchunk; j++) {
        double tc = now();
        int64_t q0 = j * h, q1 = q0 + h < nrest ? q0 + h : nrest, hc = q1 - q0;
        for (int64_t q = 0; q < hc; q++) Cr[q] = Cd + (size_t) q * (size_t) r2;
        #pragma omp parallel
        {
            uint64_t *work = malloc(r * 8);
            #pragma omp for schedule(dynamic, 16)
            for (int64_t q = 0; q < hc; q++) {
                int64_t i = rest[q0 + q], first = r;
                memset(work, 0, r * 8);
                memset(Cr[q], 0, (size_t) r2 * 4);
                for (int64_t e = rowptr[i]; e < rowptr[i + 1]; e++) { work[col[e]] = vmod[e]; if (col[e] < first) first = col[e]; }
                reduce(work, first, NULL);
                for (int64_t c = first; c < r; c++) if (dcol[c] >= 0) Cr[q][dcol[c]] = (uint32_t) (work[c] % pp);
            }
            free(work);
        }
        double ts = now();
        reduce_by_E(Cr, hc, B);
        double tE = now();
        int64_t rk = r2 > 0 ? eliminate32(Cr, hc, r2, pcc, B, tc) : 0;
        int64_t ne0 = nE;
        for (int64_t a = 0; a < rk; a++) {
            int64_t c = pcc[a];
            const uint32_t *src = Cr[a];
            if (c < 0 || c >= r2 || !src[c]) { fprintf(stderr, "chunk %ld: bad pivot\n", (long) j); return 2; }
            E_push(c, src);
            if (fwrite(&c, 8, 1, eb) != 1 || fwrite(src + c, 4, r2 - c, eb) != (size_t) (r2 - c)) { fprintf(stderr, "cannot write %s\n", binpath); return 2; }
            ehash = hmix(ehash, (uint64_t) c);
            for (int64_t jj = c; jj < r2; jj++) ehash = hmix(ehash, src[jj]);
            bytes += 8 + 4 * (r2 - c);
        }
        /* merge the new rows (sorted by pivot column, as eliminate32 finds them) into Eord */
        {
            int64_t a = 0, b = ne0, q = 0;
            while (a < ne0 || b < nE) {
                if (b >= nE || (a < ne0 && Epc[Eord[a]] < Epc[b])) ordtmp[q++] = Eord[a++];
                else ordtmp[q++] = b++;
            }
            memcpy(Eord, ordtmp, nE * 8);
        }
        for (int64_t a = 1; a < nE; a++) if (Epc[Eord[a]] <= Epc[Eord[a - 1]]) { fprintf(stderr, "two echelon rows with one pivot column\n"); return 2; }
        if (fflush(eb) || fsync(fileno(eb))) { fprintf(stderr, "cannot sync %s\n", binpath); return 2; }
        int64_t rec[NREC] = { MAGIC, (int64_t) fph, N, r, r1, p, ntc, nrest, h, j + 1, nE, bytes, (int64_t) ehash, 0 };
        write_commit(ckdir, rec, NREC);
        printf("CHUNK %ld of %ld: %ld rows, %ld new pivots, %ld echelon rows (%.2f GB); schur %.0f s, reduce %.0f s, eliminate %.0f s; "
               "committed; time %.0f\n", (long) (j + 1), (long) nchunk, (long) hc, (long) (nE - ne0), (long) nE,
               bytes / 1073741824.0, ts - tc, tE - ts, now() - tE, now() - t0);
        fflush(stdout);
        if (getenv("ABCD_STOP_AFTER") && j + 1 >= atol(getenv("ABCD_STOP_AFTER"))) {     /* tests: a kill after a commit */
            printf("STOP after chunk %ld (ABCD_STOP_AFTER)\n", (long) (j + 1)); fflush(stdout);
            return 9;
        }
    }
    fclose(eb);
    free(Cd); free(Cr);
    int64_t nk = 0;
    for (int64_t a = 0; a < nE; a++) if (Epc[Eord[a]] >= r2 - ntd) nk++;
    FILE *out = fopen(outpath, "wb");
    if (!out) { perror("output"); return 2; }
    int64_t head[4] = { r1 + nE, r1, nE, nk };
    fwrite(head, 8, 4, out);
    fwrite(pivcol, 8, r1, out);
    for (int64_t a = 0; a < nE; a++) fwrite(&dorig[Epc[Eord[a]]], 8, 1, out);
    int64_t *krow = malloc((ntc + 1) * 8);
    for (int64_t a = 0; a < nE; a++) {
        int64_t e = Eord[a], c = Epc[e];
        if (c < r2 - ntd) continue;
        memset(krow, 0, (ntc + 1) * 8);
        for (int64_t jj = c; jj < r2; jj++) krow[dorig[jj] - (r - ntc)] = (int64_t) Edat[Eoff[e] + jj - c];
        fwrite(krow, 8, ntc, out);
    }
    if (fclose(out)) { perror("output"); return 2; }
    printf("PROBE rank=%ld (triangular %ld, dense %ld of %ld columns, %ld rows) target pivots %ld time %.0f\n",
           (long) (r1 + nE), (long) r1, (long) nE, (long) r2, (long) nrest, (long) nk, now() - t0);
    fflush(stdout);
    return 0;
}

/* M122: the LU of the certificate step, kept beside OUT as OUT.lu after it is computed (header, the row permutation P,
   the r2 packed rows of L and U, 4 bytes per entry), so that a restart of the lifting (maccert.py's checkpoint) reads
   it instead of computing it again.  Same input (fingerprint), same LU, same digits: the certificate is unchanged.
   ABCD_NO_LUFILE=1 in the environment disables it. */
static const int64_t LUMAGIC = 0x4d3132324c553031LL;    /* "M122LU01" */

/* M135: the LU file is read by all threads in parallel (pread, rows interleaved over the threads), so that the pages
   of the 195 GB block are first touched by many threads and spread over the NUMA nodes of the job's cores; the
   single fread of M122 put them all on one node.  ABCD_LUFILE in the environment names the LU file (default OUT.lu),
   so that a test can read another directory's LU without writing there. */
static const char *lu_path(const char *outpath, char *buf, size_t n)
{
    const char *e = getenv("ABCD_LUFILE");
    if (e && *e) snprintf(buf, n, "%s", e);
    else snprintf(buf, n, "%s.lu", outpath);
    return buf;
}

static int lu_load(const char *outpath, int64_t nrest, uint64_t ***Sp, int64_t **Pp, uint64_t **invdp)
{
    char path[4096];
    lu_path(outpath, path, sizeof path);
    int fd = open(path, O_RDONLY);
    if (fd < 0) return 0;
    double t0_ = now();
    int64_t h[8];
    if (pread(fd, h, 64, 0) != 64 || h[0] != LUMAGIC || (uint64_t) h[1] != fph || h[2] != N || h[3] != r || h[4] != r1
        || h[5] != r2 || h[6] != nrest || h[7] != p) {
        close(fd);
        printf("LU file %s belongs to another input: ignored (the LU is computed)\n", path); fflush(stdout);
        return 0;
    }
    int64_t st = r2 + (r2 & 1);                          /* row stride in uint32 (even: 8-byte aligned rows) */
    uint32_t *buf = malloc((size_t) (r2 > 0 ? r2 : 1) * (size_t) (st > 0 ? st : 2) * 4);
    uint64_t **S = malloc((nrest + 1) * sizeof(uint64_t *));
    int64_t *P = malloc((nrest + 1) * 8);
    uint64_t *invd = malloc((r2 + 1) * 8);
    if (!buf || !S || !P || !invd) { fprintf(stderr, "no memory for the LU file\n"); exit(2); }
    int ok = 1;
    {
        size_t want = (size_t) nrest * 8, got = 0;
        while (got < want) {
            ssize_t k = pread(fd, (char *) P + got, want - got, 64 + (off_t) got);
            if (k <= 0) { ok = 0; break; }
            got += (size_t) k;
        }
    }
    for (int64_t i = 0; i < nrest; i++) S[i] = NULL;
    off_t base = 64 + (off_t) nrest * 8;
    int64_t bad = 0;
    #pragma omp parallel for schedule(static, 1) reduction(+:bad)
    for (int64_t i = 0; i < r2; i++) {
        if (!ok) continue;
        uint32_t *row = buf + (size_t) i * (size_t) st;
        size_t want = (size_t) r2 * 4, got = 0;
        off_t off = base + (off_t) i * (off_t) r2 * 4;
        while (got < want) {
            ssize_t k = pread(fd, (char *) row + got, want - got, off + (off_t) got);
            if (k <= 0) break;
            got += (size_t) k;
        }
        if (got != want || !row[i] || row[i] >= pp) { bad++; continue; }
        S[i] = (uint64_t *) row;
        invd[i] = modinv(row[i]);
    }
    posix_fadvise(fd, 0, 0, POSIX_FADV_DONTNEED);       /* the page cache of the file is not needed any more */
    close(fd);
    if (!ok || bad) {
        free(buf); free(S); free(P); free(invd);
        printf("LU file %s is short or damaged: ignored (the LU is computed)\n", path); fflush(stdout);
        return 0;
    }
    *Sp = S; *Pp = P; *invdp = invd;
    printf("LU read from %s (%.1f GB) in %.0f s (parallel)\n", path, (double) r2 * r2 * 4 / 1073741824.0, now() - t0_); fflush(stdout);
    return 1;
}

static void lu_save(const char *outpath, int64_t nrest, uint64_t **S, const int64_t *P)
{
    char path[4096], tmp[4096];
    lu_path(outpath, path, sizeof path);
    snprintf(tmp, sizeof tmp, "%s.tmp", path);
    double t0_ = now();
    FILE *f = fopen(tmp, "wb");
    int64_t h[8] = { LUMAGIC, (int64_t) fph, N, r, r1, r2, nrest, p };
    int ok = f && fwrite(h, 8, 8, f) == 8 && fwrite(P, 8, nrest, f) == (size_t) nrest;
    for (int64_t i = 0; ok && i < r2; i++) ok = fwrite((const uint32_t *) S[i], 4, r2, f) == (size_t) r2;
    if (f) { ok = ok && !fflush(f) && !fsync(fileno(f)); ok = !fclose(f) && ok; }
    if (ok && !rename(tmp, path)) printf("LU saved to %s (%.1f GB) in %.0f s\n", path, (double) r2 * r2 * 4 / 1073741824.0, now() - t0_);
    else { remove(tmp); printf("LU not saved (%s): a restart computes it again\n", path); }
    fflush(stdout);
}

int main(int argc, char **argv)
{
    int probe = (argc == 6 || argc == 7) && !strcmp(argv[4], "probe");     /* argv[6]: checkpoint directory (M122) */
    int resume = argc == 6 && !strcmp(argv[4], "resume");      /* argv[5]: a saved residual d (r values of 16 bytes) */
    if (argc != 4 && !probe && !resume) { fprintf(stderr, "usage: dixon_abcd IN OUT THREADS [probe NT [CKDIR] | resume DFILE]\n"); return 2; }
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
    if (probe && argc == 7) return probe_chunked(argv[2], nrest, ntc, argv[6], t0);      /* M122: resumable probe */
    uint64_t **S = NULL, *invd = NULL;
    int64_t *P = NULL;
    int use_lufile = !probe && !getenv("ABCD_NO_LUFILE");
    int lu_given = !probe && getenv("ABCD_LUFILE") && *getenv("ABCD_LUFILE");
    if (lu_given && !lu_load(argv[2], nrest, &S, &P, &invd)) {
        printf("FAIL the LU file named by ABCD_LUFILE cannot be used (it is read-only here: never computed or written)\n");
        return 3;
    }
    if (lu_given) use_lufile = 0;                         /* M135: a named LU file is never written */
    if (!(lu_given || (use_lufile && lu_load(argv[2], nrest, &S, &P, &invd)))) {   /* M122: else the LU is computed */
    /* 1. Schur complement */
    int64_t w2 = r2 > 0 ? r2 : 1;
    int s32 = probe && getenv("ABCD_S32") && atol(getenv("ABCD_S32")) > 0;         /* probe on 32-bit storage */
    uint64_t *Sdata = calloc(s32 ? 1 : (size_t) nrest * (size_t) w2, 8);
    S = malloc((nrest + 1) * sizeof(uint64_t *));
    uint32_t *Sdata32 = s32 ? calloc((size_t) nrest * (size_t) w2, 4) : NULL;
    uint32_t **S32 = malloc((nrest + 1) * sizeof(uint32_t *));
    if (s32 && !Sdata32) { fprintf(stderr, "no memory for the dense block\n"); return 2; }
    if (s32) for (int64_t q = 0; q < nrest; q++) S32[q] = Sdata32 + (size_t) q * (size_t) w2;
    P = malloc((nrest + 1) * 8);
    if (!Sdata) { fprintf(stderr, "no memory for the dense block\n"); return 2; }
    for (int64_t q = 0; q < nrest; q++) { S[q] = s32 ? NULL : Sdata + (size_t) q * (size_t) w2; P[q] = q; }
    #pragma omp parallel
    {
        uint64_t *work = malloc(r * 8);
        #pragma omp for schedule(dynamic, 16)
        for (int64_t q = 0; q < nrest; q++) {
            int64_t i = rest[q], first = r;
            memset(work, 0, r * 8);
            for (int64_t e = rowptr[i]; e < rowptr[i + 1]; e++) { work[col[e]] = vmod[e]; if (col[e] < first) first = col[e]; }
            reduce(work, first, NULL);
            if (s32) { for (int64_t c = first; c < r; c++) if (dcol[c] >= 0) S32[q][dcol[c]] = (uint32_t) (work[c] % pp); }
            else for (int64_t c = first; c < r; c++) if (dcol[c] >= 0) S[q][dcol[c]] = work[c] % pp;
        }
        free(work);
    }
    printf("SCHUR %ld x %ld time %.0f\n", (long) nrest, (long) r2, now() - t0); fflush(stdout);
    double tl = now();
    int64_t blk = getenv("ABCD_BLOCK") ? atol(getenv("ABCD_BLOCK")) : 64;      /* pivots per block; 1 = the plain loop */
    if (probe) {
        /* elimination with column skipping: pivot number `rank` sits in dense column pc[rank] */
        if (ntc < 0 || ntc > r2) { fprintf(stderr, "bad number of target columns\n"); return 2; }
        /* target columns that are triangular pivots (rows supported on target columns only) stay in the triangular
           block; the caller adds those rows to the span.  ntd = the target columns of the dense block (its last ones). */
        int64_t ntd = 0;
        for (int64_t c = r - ntc; c < r; c++) if (dcol[c] >= 0) ntd++;
        int64_t rank = 0, *pc = malloc((r2 + 1) * 8), *dorig = malloc((r2 + 1) * 8);
        for (int64_t c = 0; c < r; c++) if (dcol[c] >= 0) dorig[dcol[c]] = c;
        if (s32) rank = eliminate32(S32, nrest, r2, pc, blk > 1 ? blk : 64, tl);
        else if (blk > 1) rank = eliminate(S, NULL, nrest, r2, 1, pc, blk, tl);
        else for (int64_t k = 0; k < r2 && rank < nrest; k++) {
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
            for (int64_t j = pc[a]; j < r2; j++) krow[dorig[j] - (r - ntc)] = s32 ? (int64_t) S32[a][j] : (int64_t) (S[a][j] % pp);
            fwrite(krow, 8, ntc, out);
        }
        fclose(out);
        printf("PROBE rank=%ld (triangular %ld, dense %ld of %ld columns, %ld rows) target pivots %ld time %.0f\n",
               (long) (r1 + rank), (long) r1, (long) rank, (long) r2, (long) nrest, (long) nk, now() - t0);
        fflush(stdout);
        return 0;
    }
    /* 2. LU of S in place: afterwards row k (k < r2) holds the multipliers L[k][j] (j < k) and U[k][j] (j >= k) */
    if (blk > 1) {
        int64_t rk = eliminate(S, P, nrest, r2, 0, NULL, blk, tl);
        if (rk < 0) { printf("FAIL rank (column %ld of the dense block)\n", (long) (-1 - rk)); return 3; }
    } else for (int64_t k = 0; k < r2; k++) {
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
    invd = malloc((r2 + 1) * 8);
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
    if (use_lufile) lu_save(argv[2], nrest, S, P);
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
    /* 3. lifting (M135: blocked triangular sweeps inside one parallel region each, the sparse products by columns in
       parallel; same digits as M120/M122, which this file reproduces with ABCD_OLDSWEEP=1) */
    i128 *d = calloc(r, sizeof(i128));
    uint64_t *work = malloc(r * 8), *b = malloc((r2 + 1) * 8), *dm = malloc(r * 8);
    uint32_t *x = malloc(r * 4);
    for (int64_t e = 0; e < t; e++) d[tcol[e]] += tval[e];
    char dpath[4096], dtmp[4096];
    snprintf(dpath, sizeof dpath, "%s.d", argv[2]);
    snprintf(dtmp, sizeof dtmp, "%s.d.tmp", argv[2]);
    if (resume) {                                    /* continue a lifting: the residual after the steps done so far */
        FILE *df = fopen(argv[5], "rb");
        if (!df || fread(d, sizeof(i128), r, df) != (size_t) r) { fprintf(stderr, "cannot read the saved residual\n"); return 2; }
        fclose(df);
        printf("RESUME residual read from %s\n", argv[5]); fflush(stdout);
    }
    /* A[R, :] by columns: for column c the entries k (position in R, ascending), the value and its residue; csplit[c]
       = the first entry with k >= r1 (the rows R2 of the dense block) */
    double tc0 = now();
    int64_t *cptr = calloc(r + 1, 8), *csplit = malloc(r * 8);
    for (int64_t k = 0; k < r; k++) { int64_t i = R[k]; for (int64_t e = rowptr[i]; e < rowptr[i + 1]; e++) cptr[col[e] + 1]++; }
    for (int64_t c = 0; c < r; c++) cptr[c + 1] += cptr[c];
    int64_t cnnz = cptr[r];
    int32_t *crow = malloc((cnnz + 1) * 4);
    i128 *cval = malloc((cnnz + 1) * sizeof(i128));
    uint32_t *cvm = malloc((cnnz + 1) * 4);
    if (!crow || !cval || !cvm) { fprintf(stderr, "no memory for the columns of A[R, :]\n"); return 2; }
    {
        int64_t *fill = malloc(r * 8);
        memcpy(fill, cptr, r * 8);
        for (int64_t c = 0; c < r; c++) csplit[c] = -1;
        for (int64_t k = 0; k < r; k++) {
            int64_t i = R[k];
            for (int64_t e = rowptr[i]; e < rowptr[i + 1]; e++) {
                int64_t c = col[e], q = fill[c]++;
                if (k >= r1 && csplit[c] < 0) csplit[c] = q;
                crow[q] = (int32_t) k; cval[q] = val[e]; cvm[q] = vmod[e];
            }
        }
        for (int64_t c = 0; c < r; c++) if (csplit[c] < 0) csplit[c] = cptr[c + 1];
        free(fill);
    }
    printf("COLUMNS of A[R, :]: %ld entries, %.1f GB, %.0f s\n", (long) cnnz, cnnz * 24.0 / 1073741824.0, now() - tc0); fflush(stdout);
    int oldsweep = getenv("ABCD_OLDSWEEP") && atol(getenv("ABCD_OLDSWEEP")) > 0;
    int usepred = !(getenv("ABCD_PREDUCE") && atol(getenv("ABCD_PREDUCE")) == 0);    /* default: the parallel reduction */
    if (usepred) preduce_init();
    int64_t SWB = getenv("ABCD_SWEEP_B") ? atol(getenv("ABCD_SWEEP_B")) : 512;
    if (SWB < 1) SWB = 512;
    int keepdig = getenv("ABCD_DIGITS_KEEP") && atol(getenv("ABCD_DIGITS_KEEP")) > 0;
    int64_t hdr = 16 + 8 * r;
    long total = 0, n;
    double tm_fwd = 0, tm_bwd = 0, tm_red = 0, tm_sp = 0, tm_io = 0;
    printf("READY\n"); fflush(stdout);
    int oldsweep0 = oldsweep;
    while (scanf("%ld", &n) == 1 && n != 0) {
        oldsweep = oldsweep0;
        if (n < 0) { oldsweep = 1; n = -n; }           /* M135, timing: a negative count runs M122's sweeps */
        if (!keepdig) {                              /* M135: the digit file holds the digits of this batch only */
            fflush(out);
            if (ftruncate(fileno(out), hdr) || fseeko(out, hdr, SEEK_SET)) { printf("FAIL cannot reset the digit file\n"); return 3; }
        }
        tm_fwd = tm_bwd = tm_red = tm_sp = tm_io = 0;
        long done_ = 0;
        for (long s = 0; s < n; s++) {
            double q0 = now();
            #pragma omp parallel for schedule(static)
            for (int64_t j = 0; j < r; j++) {
                int64_t m = (int64_t) (d[j] % (i128) p);
                if (m < 0) m += p;
                dm[j] = (uint64_t) m;
            }
            memcpy(work, dm, r * 8);
            double q1 = now();
            /* pass A: reduce by the pivot rows; the dense part of the right-hand side is left on the non-pivot columns */
            if (usepred) {
                preduce(dm, NULL, work);
                for (int64_t c = 0; c < r; c++) if (dcol[c] >= 0) b[dcol[c]] = work[c];
            } else {
                reduce(work, 0, NULL);
                for (int64_t c = 0; c < r; c++) if (dcol[c] >= 0) b[dcol[c]] = work[c] % pp;
            }
            double q2 = now();
            tm_sp += q1 - q0; tm_red += q2 - q1;
            if (oldsweep) {
                /* y2 (L_top U) = b:  U^T z = b (forward over the rows of U), then L_top^T y2 = z (backward over L) */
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
                double q3 = now(); tm_fwd += q3 - q2;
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
                tm_bwd += now() - q3;
            } else {
                /* forward: blocks [i0, i1) of SWB rows; one thread solves the block's triangle, then every thread
                   updates its share of the columns >= i1 with the block's rows (the panel); two barriers per block */
                #pragma omp parallel
                {
                    int T_ = omp_get_num_threads(), t_ = omp_get_thread_num();
                    for (int64_t i0 = 0; i0 < r2; i0 += SWB) {
                        int64_t i1 = i0 + SWB < r2 ? i0 + SWB : r2;
                        #pragma omp single
                        for (int64_t i = i0; i < i1; i++) {
                            uint64_t zi = ((b[i] % pp) * invd[i]) % pp;
                            b[i] = zi;
                            if (!zi) continue;
                            uint64_t w = pp - zi;
                            const uint32_t *row = (const uint32_t *) S[i];
                            for (int64_t j = i + 1; j < i1; j++) {
                                uint64_t a = b[j] + (uint64_t) row[j] * w;
                                b[j] = a >= M ? a - M : a;
                            }
                        }
                        int64_t nc = r2 - i1;
                        if (nc > 0) {
                            int64_t ja = i1 + nc * t_ / T_, jb = i1 + nc * (t_ + 1) / T_;
                            for (int64_t i = i0; i < i1; i++) {
                                uint64_t zi = b[i];
                                if (!zi) continue;
                                uint64_t w = pp - zi;
                                const uint32_t *row = (const uint32_t *) S[i];
                                #pragma omp simd
                                for (int64_t j = ja; j < jb; j++) {
                                    uint64_t a = b[j] + (uint64_t) row[j] * w;
                                    b[j] = a >= M ? a - M : a;
                                }
                            }
                        }
                        #pragma omp barrier
                    }
                }
                double q3 = now(); tm_fwd += q3 - q2;
                /* backward: blocks [i0, i1) from the end; the block's triangle (rows i1-1 down to i0, columns >= i0),
                   then the panel: columns < i0 */
                #pragma omp parallel
                {
                    int T_ = omp_get_num_threads(), t_ = omp_get_thread_num();
                    for (int64_t i1 = r2; i1 > 0; i1 -= SWB) {
                        int64_t i0 = i1 - SWB > 0 ? i1 - SWB : 0;
                        #pragma omp single
                        for (int64_t i = i1 - 1; i >= i0; i--) {
                            uint64_t xi = b[i] % pp;
                            b[i] = xi;
                            x[r1 + i] = (uint32_t) xi;
                            if (!xi) continue;
                            uint64_t w = pp - xi;
                            const uint32_t *row = (const uint32_t *) S[i];
                            for (int64_t j = i0; j < i; j++) {
                                uint64_t a = b[j] + (uint64_t) row[j] * w;
                                b[j] = a >= M ? a - M : a;
                            }
                        }
                        int64_t nc = i0;
                        if (nc > 0) {
                            int64_t ja = nc * t_ / T_, jb = nc * (t_ + 1) / T_;
                            for (int64_t i = i0; i < i1; i++) {
                                uint64_t xi = b[i];
                                if (!xi) continue;
                                uint64_t w = pp - xi;
                                const uint32_t *row = (const uint32_t *) S[i];
                                #pragma omp simd
                                for (int64_t j = ja; j < jb; j++) {
                                    uint64_t a = b[j] + (uint64_t) row[j] * w;
                                    b[j] = a >= M ? a - M : a;
                                }
                            }
                        }
                        #pragma omp barrier
                    }
                }
                tm_bwd += now() - q3;
            }
            double q4 = now();
            /* pass B: work = d - y2 A[R2, :] mod p (by columns), then the coefficients of the pivot rows */
            #pragma omp parallel for schedule(dynamic, 4096)
            for (int64_t c = 0; c < r; c++) {
                uint64_t acc = dm[c];
                for (int64_t q = csplit[c]; q < cptr[c + 1]; q++) {
                    uint32_t xk = x[crow[q]];
                    if (!xk) continue;
                    acc = lazy(acc + (uint64_t) cvm[q] * (pp - xk));
                }
                work[c] = acc;
            }
            double q5 = now();
            int64_t nbad = 0;
            if (usepred) {
                memcpy(dm, work, r * 8);                 /* dm (the residual mod p) is not needed any more in this step */
                preduce(dm, x, work);
                #pragma omp parallel for schedule(static) reduction(+:nbad)
                for (int64_t c = 0; c < r; c++) if (ispiv[c] < 0 && work[c]) nbad++;
            } else {
                reduce(work, 0, x);
                #pragma omp parallel for schedule(static) reduction(+:nbad)
                for (int64_t c = 0; c < r; c++) if (work[c] % pp) nbad++;
            }
            double q6 = now();
            if (nbad) { printf("FAIL the solve mod p is wrong at step %ld\n", total); return 3; }
            /* d = (d - x A[R, :]) / p, by columns */
            int64_t ninexact = 0, nnzd = 0;
            #pragma omp parallel for schedule(dynamic, 4096) reduction(+:ninexact, nnzd)
            for (int64_t c = 0; c < r; c++) {
                i128 v_ = 0;
                for (int64_t q = cptr[c]; q < cptr[c + 1]; q++) {
                    uint32_t xk = x[crow[q]];
                    if (xk) v_ += cval[q] * (i128) xk;
                }
                i128 qq = d[c] - v_;
                if (qq % (i128) p != 0) { ninexact++; continue; }
                d[c] = qq / (i128) p;
                if (d[c] != 0) nnzd++;
            }
            if (ninexact) { printf("FAIL inexact division at step %ld\n", total); return 3; }
            double q7 = now();
            fwrite(x, 4, r, out);
            total++; done_++;
            double q8 = now();
            tm_sp += (q5 - q4) + (q7 - q6); tm_red += q6 - q5; tm_io += q8 - q7;
            if (!nnzd) { printf("ZERO residual after %ld steps\n", total); break; }
        }
        double q9 = now();
        fflush(out);
        {                                            /* the residual after `total` steps, for a later resume */
            FILE *df = fopen(dtmp, "wb");
            if (df) { fwrite(d, sizeof(i128), r, df); fclose(df); rename(dtmp, dpath); }
        }
        tm_io += now() - q9;
        if (done_)
            printf("TIMES per step (s): forward %.3f backward %.3f reduce %.3f sparse %.3f io %.3f; sweeps %s, block %ld, threads %d, reduce %s\n",
                   tm_fwd / done_, tm_bwd / done_, tm_red / done_, tm_sp / done_, tm_io / done_, oldsweep ? "old" : "blocked",
                   (long) SWB, omp_get_max_threads(), usepred ? "parallel" : "sequential");
        printf("BATCH total=%ld time %.0f\n", total, now() - t0); fflush(stdout);
    }
    fclose(out);
    return 0;
}
