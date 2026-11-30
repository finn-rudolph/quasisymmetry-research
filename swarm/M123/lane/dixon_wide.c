#define _DEFAULT_SOURCE
/* M123: dixon_wide.c = M120's lane/dixon_abcd.c with WIDE matrix entries (copied 30 Nov at the version in
   swarm/M120/lane/, then changed by M123): each entry is val = hi * 2^64 + lo with hi a signed and lo an unsigned
   64-bit integer (|val| < 2^127), stored as two limbs, and the residual d of the lifting is kept as
   d = dhi * 2^64 + dlo (dhi a signed 128-bit integer, 0 <= dlo < 2^64), so that the products val * x (x < 2^31)
   cannot overflow: the sums  sum hi * x  and  sum lo * x  are accumulated separately in 128 bits and the exact
   division by p is done limb by limb (checked). Probe mode and the elimination are unchanged (they use val mod p).
   The rest of this comment is M120's.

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
static int64_t *vhi;      /* M123: val = vhi * 2^64 + vlo */
static uint64_t *vlo;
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

/* M123: the blocked LU of the dense block on 32-bit storage for the SOLVE mode (ABCD_S32=1): eliminate32 above with
   the row permutation P and the multipliers kept (as `eliminate` with probe = 0): afterwards row k holds L[k][j]
   (j < k) and U[k][j] (j >= k), all reduced mod p.  Returns r2, or -1 - k if column k has no pivot. */
static int64_t eliminate32lu(uint32_t **S, int64_t *P, int64_t nrest, int64_t r2_, int64_t B, double tl)
{
    enum { TILE32 = 2048 };
    int64_t rank = 0, k = 0;
    uint32_t *Mm = malloc((size_t) (nrest + 1) * (size_t) B * 4);
    uint64_t *colv = malloc((nrest + 1) * 8), *wk = malloc(B * 8);
    int64_t *cb = malloc(B * 8);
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
            if (qmin == nrest) { free(Mm); free(colv); free(wk); free(cb); return -1 - k; }
            if (qmin != first) {
                uint32_t *tr = S[first]; S[first] = S[qmin]; S[qmin] = tr;
                int64_t ti = P[first]; P[first] = P[qmin]; P[qmin] = ti;
                uint32_t *ma = Mm + (size_t) first * (size_t) B, *mb = Mm + (size_t) qmin * (size_t) B;
                for (int64_t t_ = 0; t_ < nb; t_++) { uint32_t tm = ma[t_]; ma[t_] = mb[t_]; mb[t_] = tm; }
                uint64_t tc = colv[first]; colv[first] = colv[qmin]; colv[qmin] = tc;
            }
            uint32_t *pr = S[first];
            const uint32_t *mp = Mm + (size_t) first * (size_t) B;
            int64_t ntile = (r2_ - k + TILE32 - 1) / TILE32;
            #pragma omp parallel for schedule(static) if (ntile > 16)
            for (int64_t tile = 0; tile < ntile; tile++) {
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
            if (pr[k] != colv[first]) { fprintf(stderr, "blocked LU (32 bits): inconsistent pivot\n"); exit(2); }
            for (int64_t t_ = 0; t_ < nb; t_++) pr[cb[t_]] = mp[t_];        /* its L part inside the block */
            uint64_t inv = modinv(pr[k]);
            #pragma omp parallel for schedule(static)
            for (int64_t i = first + 1; i < nrest; i++)
                Mm[(size_t) i * (size_t) B + nb] = (uint32_t) ((colv[i] * inv) % pp);
            cb[nb] = k;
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
            #pragma omp parallel for schedule(static)
            for (int64_t i = rank0 + nb; i < nrest; i++)
                for (int64_t t_ = 0; t_ < nb; t_++) S[i][cb[t_]] = Mm[(size_t) i * (size_t) B + t_];
            rank = rank0 + nb;
            if (rank / 1000 != rank0 / 1000) {
                printf("LU32 column %ld of %ld time %.0f\n", (long) rank, (long) r2_, now() - tl);
                fflush(stdout);
            }
        }
    }
    free(Mm); free(colv); free(wk); free(cb);
    return rank == r2_ ? r2_ : -1 - k;
}

int main(int argc, char **argv)
{
    int probe = argc == 6 && !strcmp(argv[4], "probe");
    int resume = argc == 6 && !strcmp(argv[4], "resume");      /* argv[5]: a saved residual d (r values of 16 bytes) */
    if (argc != 4 && !probe && !resume) { fprintf(stderr, "usage: dixon_abcd IN OUT THREADS [probe NT | resume DFILE]\n"); return 2; }
    int64_t ntc = probe ? atol(argv[5]) : 0;
    int threads = atoi(argv[3]);
    omp_set_num_threads(threads);
    double t0 = now();
    FILE *in = fopen(argv[1], "rb");
    if (!in) { perror("input"); return 2; }
    N = rd(in); r = rd(in); r1 = rd(in); p = rd(in); t = rd(in);          /* t = number of entries of the right-hand side */
    if (p <= 2 || p >= ((int64_t) 1 << 31) || r <= 0 || (!probe && N < r) || r1 < 0 || r1 > r || t < 1 || t > r) { fprintf(stderr, "bad header\n"); return 2; }
    int64_t *tcol = malloc(t * 8), *tval = malloc(t * 8);
    uint64_t *tlo = malloc(t * 8);                     /* M123: right-hand side entries are (col, hi, lo) = hi*2^64+lo */
    for (int64_t e = 0; e < t; e++) {
        tcol[e] = rd(in); tval[e] = rd(in); tlo[e] = (uint64_t) rd(in);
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
    col = malloc(cap * 4); vhi = malloc(cap * 8); vlo = malloc(cap * 8); vmod = malloc(cap * 4);
    const uint64_t two64modp = (uint64_t) ((((unsigned __int128) 1) << 64) % (unsigned __int128) p);
    for (int64_t i = 0; i < N; i++) {
        rowptr[i] = nnz;
        int64_t k = rd(in);
        if (nnz + k > cap) {
            while (nnz + k > cap) cap *= 2;
            col = realloc(col, cap * 4); vhi = realloc(vhi, cap * 8); vlo = realloc(vlo, cap * 8); vmod = realloc(vmod, cap * 4);
        }
        int64_t first = r; uint32_t lead = 0;
        for (int64_t e = 0; e < k; e++) {
            int64_t c = rd(in), hi = rd(in), lo_ = rd(in);
            uint64_t lo = (uint64_t) lo_;                /* M123: val = hi * 2^64 + lo, lo the unsigned bit pattern */
            if (c < 0 || c >= r) { fprintf(stderr, "bad entry\n"); return 2; }
            int64_t mh = (int64_t) (hi % p); if (mh < 0) mh += p;
            int64_t m = (int64_t) (((unsigned __int128) mh * two64modp + (lo % (uint64_t) p)) % (unsigned __int128) p);
            col[nnz] = (int32_t) c; vhi[nnz] = hi; vlo[nnz] = lo; vmod[nnz] = (uint32_t) m; nnz++;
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
    int s32 = getenv("ABCD_S32") && atol(getenv("ABCD_S32")) > 0;         /* M123: 32-bit storage, probe AND solve */
    uint64_t *Sdata = calloc(s32 ? 1 : (size_t) nrest * (size_t) w2, 8);
    uint64_t **S = malloc((nrest + 1) * sizeof(uint64_t *));
    uint32_t *Sdata32 = s32 ? calloc((size_t) nrest * (size_t) w2, 4) : NULL;
    uint32_t **S32 = malloc((nrest + 1) * sizeof(uint32_t *));
    if (s32 && !Sdata32) { fprintf(stderr, "no memory for the dense block\n"); return 2; }
    if (s32) for (int64_t q = 0; q < nrest; q++) S32[q] = Sdata32 + (size_t) q * (size_t) w2;
    int64_t *P = malloc((nrest + 1) * 8);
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
    if (s32) {                                       /* M123: the LU on 32-bit storage; the rows stay 32-bit */
        int64_t rk = eliminate32lu(S32, P, nrest, r2, blk > 1 ? blk : 64, tl);
        if (rk < 0) { printf("FAIL rank (column %ld of the dense block)\n", (long) (-1 - rk)); return 3; }
        for (int64_t q = 0; q < nrest; q++) S[q] = (uint64_t *) S32[q];
    } else if (blk > 1) {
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
    uint64_t *invd = malloc((r2 + 1) * 8);
    for (int64_t i = 0; i < r2; i++) invd[i] = modinv(s32 ? (uint64_t) S32[i][i] : S[i][i]);
    /* pack the r2 pivot rows to 32 bits in place (all their entries are reduced): half the memory traffic per sweep;
       the freed halves and the rows that are not pivot rows go back to the system */
    if (!s32) {
    #pragma omp parallel for schedule(static)
    for (int64_t i = 0; i < r2; i++) {
        uint64_t *src = S[i];
        uint32_t *dst = (uint32_t *) S[i];
        for (int64_t j = 0; j < r2; j++) dst[j] = (uint32_t) (src[j] % pp);
    }
    }
    if (!s32) {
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
    i128 *d = calloc(r, sizeof(i128)), *v = malloc(r * sizeof(i128));     /* M123: d = dhi, plus dlo below */
    uint64_t *dlo = calloc(r, 8);
    i128 *vl = malloc(r * sizeof(i128));
    const uint64_t two64p = (uint64_t) ((((unsigned __int128) 1) << 64) % (unsigned __int128) p);
    uint64_t *work = malloc(r * 8), *b = malloc((r2 + 1) * 8);
    uint32_t *x = malloc(r * 4);
    for (int64_t e = 0; e < t; e++) {                 /* M123: the right-hand side hi*2^64 + lo as (dhi, dlo) */
        d[tcol[e]] = (i128) tval[e]; dlo[tcol[e]] = tlo[e];   /* each column appears once */
    }
    char dpath[4096], dtmp[4096];
    snprintf(dpath, sizeof dpath, "%s.d", argv[2]);
    snprintf(dtmp, sizeof dtmp, "%s.d.tmp", argv[2]);
    if (resume) {                                    /* continue a lifting: the residual after the steps done so far */
        FILE *df = fopen(argv[5], "rb");
        if (!df || fread(d, sizeof(i128), r, df) != (size_t) r || fread(dlo, 8, r, df) != (size_t) r) { fprintf(stderr, "cannot read the saved residual\n"); return 2; }
        fclose(df);
        printf("RESUME residual read from %s\n", argv[5]); fflush(stdout);
    }
    long total = 0, n;
    printf("READY\n"); fflush(stdout);
    while (scanf("%ld", &n) == 1 && n > 0) {
        for (long s = 0; s < n; s++) {
            for (int64_t j = 0; j < r; j++) {         /* M123: (dhi * 2^64 + dlo) mod p */
                int64_t mh = (int64_t) (d[j] % (i128) p);
                if (mh < 0) mh += p;
                work[j] = (uint64_t) (((unsigned __int128) mh * two64p + (dlo[j] % (uint64_t) p)) % (unsigned __int128) p);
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
            for (int64_t j = 0; j < r; j++) {         /* M123: (dhi * 2^64 + dlo) mod p */
                int64_t mh = (int64_t) (d[j] % (i128) p);
                if (mh < 0) mh += p;
                work[j] = (uint64_t) (((unsigned __int128) mh * two64p + (dlo[j] % (uint64_t) p)) % (unsigned __int128) p);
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
            memset(vl, 0, r * sizeof(i128));
            for (int64_t k = 0; k < r; k++) {         /* M123: v = sum vhi*x (times 2^64) + sum vlo*x, two 128-bit sums */
                if (!x[k]) continue;
                int64_t i = R[k];
                for (int64_t e = rowptr[i]; e < rowptr[i + 1]; e++) {
                    v[col[e]] += (i128) vhi[e] * (i128) x[k];
                    vl[col[e]] += (i128) vlo[e] * (i128) x[k];
                }
            }
            int zero = 1;
            for (int64_t j = 0; j < r; j++) {         /* M123: d = (d - v) / p, limb by limb, exact */
                i128 tl = (i128) dlo[j] - vl[j];           /* |tl| < 2^127 */
                i128 carry = tl >> 64;                     /* floor(tl / 2^64) (arithmetic shift) */
                uint64_t elo = (uint64_t) tl;
                i128 ehi = d[j] - v[j] + carry;
                i128 rh = ehi % (i128) p; if (rh < 0) rh += p;
                i128 qh = (ehi - rh) / (i128) p;
                unsigned __int128 L = ((unsigned __int128) rh << 64) | elo;
                if (L % (unsigned __int128) p != 0) { printf("FAIL inexact division at step %ld\n", total); return 3; }
                unsigned __int128 ql = L / (unsigned __int128) p;   /* < 2^64 */
                d[j] = qh + (i128) (ql >> 64);
                dlo[j] = (uint64_t) ql;
                if (d[j] != 0 || dlo[j] != 0) zero = 0;
            }
            fwrite(x, 4, r, out);
            total++;
            if (zero) { printf("ZERO residual after %ld steps\n", total); break; }
        }
        fflush(out);
        {                                            /* the residual after `total` steps, for a later resume */
            FILE *df = fopen(dtmp, "wb");
            if (df) { fwrite(d, sizeof(i128), r, df); fwrite(dlo, 8, r, df); fclose(df); rename(dtmp, dpath); }
        }
        printf("BATCH total=%ld time %.0f\n", total, now() - t0); fflush(stdout);
    }
    fclose(out);
    return 0;
}
