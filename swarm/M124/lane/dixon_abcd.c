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
static int64_t eliminate32(uint32_t **S, int64_t nrest, int64_t r2_, int64_t *pc, int64_t B, double tl, int64_t *orig)
{
    /* M124: orig != NULL is the LU mode of the resumable LU (lu_chunked): orig[] is permuted with the rows, and the
       multipliers are kept in place, as in `eliminate` with probe = 0: afterwards pivot row a holds at the column pc[a']
       of every earlier pivot a' < a its multiplier (row_a = reduced row - sum_a' mult * pivot row a'), and its entries
       from pc[a] on (U).  Column skipping, the pivot choice and the entries from pc[a] on are those of orig == NULL. */
    int64_t *cb = malloc((B + 1) * 8);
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
                if (orig) { int64_t to = orig[first]; orig[first] = orig[qmin]; orig[qmin] = to; }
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
            if (orig) for (int64_t t_ = 0; t_ < nb; t_++) pr[cb[t_]] = mp[t_];        /* M124: its L part inside the block */
            uint64_t inv = modinv(pr[k]);
            #pragma omp parallel for schedule(static)
            for (int64_t i = first + 1; i < nrest; i++)
                Mm[(size_t) i * (size_t) B + nb] = (uint32_t) ((colv[i] * inv) % pp);
            pc[first] = k;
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
            if (orig) {                                                  /* M124: the multipliers of the rows below */
                #pragma omp parallel for schedule(static)
                for (int64_t i = rank0 + nb; i < nrest; i++)
                    for (int64_t t_ = 0; t_ < nb; t_++) S[i][cb[t_]] = Mm[(size_t) i * (size_t) B + t_];
            }
            rank = rank0 + nb;
            if (rank / 10000 != rank0 / 10000) {
                printf("PROBE pivot %ld at dense column %ld of %ld time %.0f\n", (long) rank, (long) k, (long) r2_, now() - tl);
                fflush(stdout);
            }
        }
    }
    free(Mm); free(colv); free(wk); free(cb);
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
static void reduce_by_E(uint32_t **C, int64_t hc, int64_t B, uint32_t *Lm)
{
    /* M124: Lm != NULL (the resumable LU): Lm[i * r2 + e] = the multiplier of row e of E (creation index) for row i,
       so that afterwards  C_i (before) = C_i (after) + sum_e Lm[i][e] * E_e */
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
            if (Lm) for (int64_t t_ = 0; t_ < nb; t_++) Lm[(size_t) i * (size_t) r2 + Eord[b0 + t_]] = mi[t_];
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

static void write_commit(const char *ckdir, const char *name, const int64_t *rec, int nrec)   /* M124: name */
{
    char tmp[4096], fin[4096];
    snprintf(tmp, sizeof tmp, "%s/%s.tmp", ckdir, name);
    snprintf(fin, sizeof fin, "%s/%s", ckdir, name);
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
        if (fread(rec, 8, NREC, cf) != NREC) { fprintf(stderr, "short commit record %s\n", compath); return 4; }
        fclose(cf);
        if (rec[0] != MAGIC || (uint64_t) rec[1] != fph || rec[2] != N || rec[3] != r || rec[4] != r1 || rec[5] != p
            || rec[6] != ntc || rec[7] != nrest) {
            fprintf(stderr, "the checkpoint in %s belongs to another input (fingerprint or sizes differ); not resumed\n", ckdir);
            return 4;
        }
        h = rec[8]; done = rec[9]; int64_t ne = rec[10]; bytes = rec[11];
        if (h < 1 || done < 0 || done > (nrest + h - 1) / h || ne < 0 || ne > r2 || bytes < 0) {
            fprintf(stderr, "the commit record %s is not consistent; not resumed\n", compath); return 4;
        }
        double tr = now();
        eb = fopen(binpath, "r+b");
        if (!eb) { fprintf(stderr, "checkpoint %s without %s\n", compath, binpath); return 4; }
        uint32_t *row = malloc((size_t) (r2 + 1) * 4);
        int64_t got = 0;
        for (int64_t e = 0; e < ne; e++) {
            int64_t c;
            if (fread(&c, 8, 1, eb) != 1 || c < 0 || c >= r2) { fprintf(stderr, "bad record %ld in %s\n", (long) e, binpath); return 4; }
            if (fread(row + c, 4, r2 - c, eb) != (size_t) (r2 - c)) { fprintf(stderr, "short record %ld in %s\n", (long) e, binpath); return 4; }
            ehash = hmix(ehash, (uint64_t) c);
            for (int64_t j = c; j < r2; j++) {
                if (row[j] >= pp) { fprintf(stderr, "entry out of range in %s\n", binpath); return 4; }
                ehash = hmix(ehash, row[j]);
            }
            if (!row[c]) { fprintf(stderr, "zero pivot in %s\n", binpath); return 4; }
            E_push(c, row);
            got += 8 + 4 * (r2 - c);
        }
        free(row);
        if (got != bytes || ehash != (uint64_t) rec[12]) { fprintf(stderr, "checkpoint %s does not match its commit record (bytes or hash)\n", binpath); return 4; }
        if (ftruncate(fileno(eb), bytes)) { perror("ftruncate"); return 2; }
        fseek(eb, bytes, SEEK_SET);
        for (int64_t e = 0; e < nE; e++) Eord[e] = e;     /* sort by pivot column (distinct) */
        {
            /* counting sort by pivot column: the pivot columns are distinct and < r2 */
            int64_t *where = malloc((r2 + 1) * 8);
            for (int64_t c = 0; c < r2; c++) where[c] = -1;
            for (int64_t e = 0; e < nE; e++) {
                if (where[Epc[e]] >= 0) { fprintf(stderr, "two rows of the checkpoint with pivot column %ld\n", (long) Epc[e]); return 4; }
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
        reduce_by_E(Cr, hc, B, NULL);
        double tE = now();
        int64_t rk = r2 > 0 ? eliminate32(Cr, hc, r2, pcc, B, tc, NULL) : 0;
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
        write_commit(ckdir, "E.commit", rec, NREC);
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

/* ---------------------------------------------------------------------------------------------------------------
   M124: the RESUMABLE LU of the certificate step (ABCD_LUCK=CKDIR in the environment; lane/maccert.py --lu-chunk).

   The chunked elimination of the probe (probe_chunked) applied to the dense block S of the certificate's matrix
   (nrest rows, r2 columns, rank r2), keeping the multipliers.  State: E = echelon rows found so far, in the order
   they were found (e = 0, 1, ..), each with its dense pivot column pc_e (distinct), its entries from pc_e on (U_e),
   the dense row q_e of S it comes from, and its multipliers L_e[0..e) on the earlier rows of E:
        S[q_e] = E_e + sum_{e' < e} L_e[e'] E_{e'}         (so  S[q_0..q_{r2-1}] = L E,  L unit lower triangular).
   A chunk of h rows of S (in the order of `rest`, as the right-looking LU and the probe): its rows are reduced by E
   (reduce_by_E, keeping the multipliers: L entries on the earlier rows of E), then eliminated with column skipping
   (eliminate32 in LU mode, keeping its multipliers in place: L entries on the earlier pivot rows of the chunk);
   its pivot rows are new rows of E, with the row they come from (eliminate32 permutes orig[] with the rows).
   Rows that become zero are dropped.  The LU is complete when E has r2 rows; the rows R2 = (q_e) are then a regular
   square system (E is regular: r2 distinct pivot columns; L is regular).  Another choice of rows than the
   right-looking LU (another certificate, checked exactly as every certificate); the same choice at every run with the
   same chunk size h (the reduced rows are unique, the pivot choice is deterministic; threads and ABCD_BLOCK do not
   matter), so a resumed run gives the certificate of an uninterrupted one.
   Checkpoint: as the probe's: CKDIR/LU.bin, append-only records (int64 pc_e, int64 q_e, the r2 - pc_e entries of
   U_e, the e entries of L_e, uint32), fsync'ed after every chunk; CKDIR/LU.commit (magic, fingerprint, sizes, h,
   chunks done, rows of E, bytes, hash) replaced atomically.  On a restart the records up to the committed length are
   read back and checked (hash, entries < p, non-zero pivots, distinct pivot columns, distinct rows q), a partial
   append is cut off, and the elimination continues with the next chunk; a complete LU goes straight to the lifting.
   Another input, or a damaged checkpoint: exit status 4 (remove CKDIR).  Memory and disk: r2^2 x 4 bytes (U and L)
   plus two chunks (h x r2 x 4 bytes each), not nrest x r2 x 8 bytes.
   For the lifting:  y2 S[R2] = b  <=>  w E = b (forward, in increasing pivot column) and  y2 L = w (backward, in
   the order of E). */
static uint32_t *Ldat;                       /* L_e = Ldat + e (e - 1) / 2, e entries */
static int64_t *Rq;                          /* q_e */

static int lu_chunked(const char *ckdir, int64_t nrest, double t0)
{
    enum { NREC = 14 };
    const int64_t MAGIC = 0x4d3132344c55434bLL;           /* "M124LUCK" */
    int64_t h = getenv("ABCD_CHUNK") ? atol(getenv("ABCD_CHUNK")) : 8192;
    int64_t B = getenv("ABCD_BLOCK") ? atol(getenv("ABCD_BLOCK")) : 64;
    if (B < 2) B = 64;
    if (h < 1) h = 8192;
    size_t ucap = (size_t) r2 * (size_t) (r2 + 1) / 2, lcap = (size_t) r2 * (size_t) (r2 > 0 ? r2 - 1 : 0) / 2;
    Epc = malloc((r2 + 1) * 8); Eoff = malloc((r2 + 1) * 8); Eord = malloc((r2 + 1) * 8); Einv = malloc((r2 + 1) * 8);
    Rq = malloc((r2 + 1) * 8);
    Edat = malloc((ucap + 1) * 4); Edat_cap = ucap + 1; Edat_n = 0; nE = 0;
    Ldat = malloc((lcap + 1) * 4);
    int64_t *ordtmp = malloc((r2 + 1) * 8);
    unsigned char *qused = calloc(nrest + 1, 1);
    if (!Epc || !Eoff || !Eord || !Einv || !Rq || !Edat || !Ldat || !ordtmp || !qused) {
        fprintf(stderr, "no memory for the LU (%.1f GB)\n", (ucap + lcap) * 4.0 / 1073741824.0); return 2;
    }
    char binpath[4096], compath[4096];
    snprintf(binpath, sizeof binpath, "%s/LU.bin", ckdir);
    snprintf(compath, sizeof compath, "%s/LU.commit", ckdir);
    int64_t done = 0, bytes = 0;
    uint64_t ehash = 1469598103934665603ULL;
    FILE *cf = fopen(compath, "rb");
    FILE *eb;
    if (cf) {                                                /* resume */
        int64_t rec[NREC];
        if (fread(rec, 8, NREC, cf) != NREC) { fprintf(stderr, "short commit record %s\n", compath); return 4; }
        fclose(cf);
        if (rec[0] != MAGIC || (uint64_t) rec[1] != fph || rec[2] != N || rec[3] != r || rec[4] != r1 || rec[5] != p
            || rec[6] != r2 || rec[7] != nrest) {
            fprintf(stderr, "the LU checkpoint in %s belongs to another input (fingerprint or sizes differ); not resumed\n", ckdir);
            return 4;
        }
        h = rec[8]; done = rec[9]; int64_t ne = rec[10]; bytes = rec[11];
        if (h < 1 || done < 0 || done > (nrest + h - 1) / h || ne < 0 || ne > r2 || bytes < 0) {
            fprintf(stderr, "the commit record %s is not consistent; not resumed\n", compath); return 4;
        }
        double tr = now();
        eb = fopen(binpath, "r+b");
        if (!eb) { fprintf(stderr, "checkpoint %s without %s\n", compath, binpath); return 4; }
        uint32_t *row = malloc((size_t) (r2 + 1) * 4);
        int64_t got = 0;
        for (int64_t e = 0; e < ne; e++) {
            int64_t cq[2];
            if (fread(cq, 8, 2, eb) != 2 || cq[0] < 0 || cq[0] >= r2 || cq[1] < 0 || cq[1] >= nrest || qused[cq[1]]) {
                fprintf(stderr, "bad record %ld in %s\n", (long) e, binpath); return 4;
            }
            int64_t c = cq[0];
            qused[cq[1]] = 1;
            if (fread(row + c, 4, r2 - c, eb) != (size_t) (r2 - c)) { fprintf(stderr, "short record %ld in %s\n", (long) e, binpath); return 4; }
            uint32_t *Le = Ldat + (size_t) e * (size_t) (e - 1) / 2;
            if (e && fread(Le, 4, e, eb) != (size_t) e) { fprintf(stderr, "short record %ld in %s\n", (long) e, binpath); return 4; }
            ehash = hmix(hmix(ehash, (uint64_t) c), (uint64_t) cq[1]);
            for (int64_t j = c; j < r2; j++) {
                if (row[j] >= pp) { fprintf(stderr, "entry out of range in %s\n", binpath); return 4; }
                ehash = hmix(ehash, row[j]);
            }
            for (int64_t j = 0; j < e; j++) {
                if (Le[j] >= pp) { fprintf(stderr, "entry out of range in %s\n", binpath); return 4; }
                ehash = hmix(ehash, Le[j]);
            }
            if (!row[c]) { fprintf(stderr, "zero pivot in %s\n", binpath); return 4; }
            Rq[e] = cq[1];
            E_push(c, row);
            got += 16 + 4 * (r2 - c) + 4 * e;
        }
        free(row);
        if (got != bytes || ehash != (uint64_t) rec[12]) { fprintf(stderr, "LU checkpoint %s does not match its commit record (bytes or hash)\n", binpath); return 4; }
        if (ftruncate(fileno(eb), bytes)) { perror("ftruncate"); return 2; }
        fseek(eb, bytes, SEEK_SET);
        int64_t *where = malloc((r2 + 1) * 8);
        for (int64_t c = 0; c < r2; c++) where[c] = -1;
        for (int64_t e = 0; e < nE; e++) {
            if (where[Epc[e]] >= 0) { fprintf(stderr, "two rows of the LU checkpoint with pivot column %ld\n", (long) Epc[e]); return 4; }
            where[Epc[e]] = e;
        }
        int64_t q = 0;
        for (int64_t c = 0; c < r2; c++) if (where[c] >= 0) Eord[q++] = where[c];
        free(where);
        printf("RESUME LU checkpoint %s: chunk %ld done (chunk size %ld), %ld of %ld rows of the LU, %.2f GB, read in %.0f s\n",
               ckdir, (long) done, (long) h, (long) nE, (long) r2, bytes / 1073741824.0, now() - tr);
        fflush(stdout);
    } else {
        eb = fopen(binpath, "w+b");
        if (!eb) { fprintf(stderr, "cannot create %s\n", binpath); return 2; }
    }
    int64_t nchunk = (nrest + h - 1) / h;
    int64_t hmax = h < nrest ? h : (nrest ? nrest : 1);
    uint32_t *Cd = malloc((size_t) hmax * (size_t) (r2 > 0 ? r2 : 1) * 4);
    uint32_t *Lm = malloc((size_t) hmax * (size_t) (r2 > 0 ? r2 : 1) * 4);
    uint32_t **Cr = malloc((hmax + 1) * sizeof(uint32_t *));
    int64_t *pcc = malloc((r2 + 1) * 8), *orig = malloc((hmax + 1) * 8);
    if (!Cd || !Lm || !Cr || !pcc || !orig) { fprintf(stderr, "no memory for a chunk\n"); return 2; }
    if (nE < r2) {
        printf("CHUNKED LU: %ld rows of the dense block in %ld chunks of %ld, %ld columns; block of %ld echelon rows; checkpoint %s\n",
               (long) nrest, (long) nchunk, (long) h, (long) r2, (long) B, ckdir);
        fflush(stdout);
    }
    for (int64_t j = done; j < nchunk && nE < r2; j++) {
        double tc = now();
        int64_t q0 = j * h, q1 = q0 + h < nrest ? q0 + h : nrest, hc = q1 - q0;
        for (int64_t q = 0; q < hc; q++) { Cr[q] = Cd + (size_t) q * (size_t) r2; orig[q] = q; }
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
        reduce_by_E(Cr, hc, B, Lm);
        double tE = now();
        int64_t rk = eliminate32(Cr, hc, r2, pcc, B, tc, orig);
        int64_t ne0 = nE;
        if (ne0 + rk > r2) { fprintf(stderr, "chunk %ld: more pivots than columns\n", (long) j); return 2; }
        for (int64_t a = 0; a < rk; a++) {
            int64_t c = pcc[a], e = nE, q = q0 + orig[a];
            const uint32_t *src = Cr[a];
            if (c < 0 || c >= r2 || !src[c] || orig[a] < 0 || orig[a] >= hc || qused[q]) { fprintf(stderr, "chunk %ld: bad pivot\n", (long) j); return 2; }
            qused[q] = 1;
            uint32_t *Le = Ldat + (size_t) e * (size_t) (e - 1) / 2;
            if (ne0) memcpy(Le, Lm + (size_t) orig[a] * (size_t) r2, (size_t) ne0 * 4);    /* on the earlier rows of E */
            for (int64_t b = 0; b < a; b++) Le[ne0 + b] = src[pcc[b]];                  /* on the earlier pivots of the chunk */
            Rq[e] = q;
            E_push(c, src);
            int64_t cq[2] = { c, q };
            if (fwrite(cq, 8, 2, eb) != 2 || fwrite(src + c, 4, r2 - c, eb) != (size_t) (r2 - c)
                || (e && fwrite(Le, 4, e, eb) != (size_t) e)) { fprintf(stderr, "cannot write %s\n", binpath); return 2; }
            ehash = hmix(hmix(ehash, (uint64_t) c), (uint64_t) q);
            for (int64_t jj = c; jj < r2; jj++) ehash = hmix(ehash, src[jj]);
            for (int64_t jj = 0; jj < e; jj++) ehash = hmix(ehash, Le[jj]);
            bytes += 16 + 4 * (r2 - c) + 4 * e;
        }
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
        int64_t rec[NREC] = { MAGIC, (int64_t) fph, N, r, r1, p, r2, nrest, h, j + 1, nE, bytes, (int64_t) ehash, 0 };
        write_commit(ckdir, "LU.commit", rec, NREC);
        printf("LUCHUNK %ld of %ld: %ld rows, %ld new pivots, %ld of %ld rows of the LU (%.2f GB); schur %.0f s, reduce %.0f s, "
               "eliminate %.0f s; committed; time %.0f\n", (long) (j + 1), (long) nchunk, (long) hc, (long) (nE - ne0), (long) nE,
               (long) r2, bytes / 1073741824.0, ts - tc, tE - ts, now() - tE, now() - t0);
        fflush(stdout);
        if (getenv("ABCD_STOP_AFTER") && j + 1 >= atol(getenv("ABCD_STOP_AFTER"))) {
            printf("STOP after chunk %ld (ABCD_STOP_AFTER)\n", (long) (j + 1)); fflush(stdout);
            return 9;
        }
    }
    fclose(eb);
    free(Cd); free(Lm); free(Cr); free(pcc); free(orig); free(qused); free(ordtmp);
    if (nE < r2) { printf("FAIL rank (%ld of %ld columns of the dense block)\n", (long) nE, (long) r2); return 3; }
    printf("LU rank=%ld (chunked, resumable) time %.0f\n", (long) r2, now() - t0); fflush(stdout);
    return 0;
}

/* M122: the LU of the certificate step, kept beside OUT as OUT.lu after it is computed (header, the row permutation P,
   the r2 packed rows of L and U, 4 bytes per entry), so that a restart of the lifting (maccert.py's checkpoint) reads
   it instead of computing it again.  Same input (fingerprint), same LU, same digits: the certificate is unchanged.
   ABCD_NO_LUFILE=1 in the environment disables it.
   M124 (M122's REVIEW, Errors 4): the header holds a hash of P and of every packed row (format "M124LU01"; a file of
   M122's format is ignored); on reading, P must be a permutation of 0..nrest-1, every entry < p, every diagonal
   entry non-zero, and the hash must match; a file that fails is removed and the LU is computed.  If the lifting
   finds the solve mod p wrong with an LU read from the file, the file is removed (a restart computes the LU). */
static const int64_t LUMAGIC = 0x4d3132344c553031LL;    /* "M124LU01" */
static int lu_loaded = 0;                                /* M124: the LU was read from OUT.lu */

static uint64_t lu_hash(int64_t nrest, uint64_t **S, const int64_t *P)   /* rows of S packed to r2 uint32 */
{
    uint64_t h = 1469598103934665603ULL;
    for (int64_t i = 0; i < nrest; i++) h = hmix(h, (uint64_t) P[i]);
    uint64_t *rh = malloc((r2 + 1) * 8);
    #pragma omp parallel for schedule(dynamic, 64)
    for (int64_t i = 0; i < r2; i++) {
        const uint32_t *row = (const uint32_t *) S[i];
        uint64_t x = 1469598103934665603ULL ^ (uint64_t) i;
        for (int64_t j = 0; j < r2; j++) x = hmix(x, row[j]);
        rh[i] = x;
    }
    for (int64_t i = 0; i < r2; i++) h = hmix(h, rh[i]);
    free(rh);
    return h;
}

static int lu_load(const char *outpath, int64_t nrest, uint64_t ***Sp, int64_t **Pp, uint64_t **invdp)
{
    char path[4096];
    snprintf(path, sizeof path, "%s.lu", outpath);
    FILE *f = fopen(path, "rb");
    if (!f) return 0;
    double t0_ = now();
    int64_t h[9];
    if (fread(h, 8, 9, f) != 9 || h[0] != LUMAGIC || (uint64_t) h[1] != fph || h[2] != N || h[3] != r || h[4] != r1
        || h[5] != r2 || h[6] != nrest || h[7] != p) {
        fclose(f);
        printf("LU file %s belongs to another input or format: ignored (the LU is computed)\n", path); fflush(stdout);
        return 0;
    }
    int64_t st = r2 + (r2 & 1);                          /* row stride in uint32 (even: 8-byte aligned rows) */
    uint32_t *buf = malloc((size_t) (r2 > 0 ? r2 : 1) * (size_t) (st > 0 ? st : 2) * 4);
    uint64_t **S = malloc((nrest + 1) * sizeof(uint64_t *));
    int64_t *P = malloc((nrest + 1) * 8);
    uint64_t *invd = malloc((r2 + 1) * 8);
    unsigned char *seen = calloc(nrest + 1, 1);
    if (!buf || !S || !P || !invd || !seen) { fprintf(stderr, "no memory for the LU file\n"); exit(2); }
    int ok = fread(P, 8, nrest, f) == (size_t) nrest;
    for (int64_t i = 0; ok && i < nrest; i++) {          /* M124: P is a permutation of 0..nrest-1 */
        if (P[i] < 0 || P[i] >= nrest || seen[P[i]]) ok = 0;
        else seen[P[i]] = 1;
    }
    free(seen);
    for (int64_t i = 0; i < nrest; i++) S[i] = NULL;
    for (int64_t i = 0; ok && i < r2; i++) {
        uint32_t *row = buf + (size_t) i * (size_t) st;
        ok = fread(row, 4, r2, f) == (size_t) r2 && row[i] && row[i] < pp;
        S[i] = (uint64_t *) row;
    }
    fclose(f);
    if (ok) {                                            /* M124: every entry < p, and the hash */
        int bad = 0;
        #pragma omp parallel for schedule(dynamic, 64) reduction(|:bad)
        for (int64_t i = 0; i < r2; i++) {
            const uint32_t *row = (const uint32_t *) S[i];
            for (int64_t j = 0; j < r2; j++) if (row[j] >= pp) bad = 1;
        }
        ok = !bad && lu_hash(nrest, S, P) == (uint64_t) h[8];
    }
    if (!ok) {
        free(buf); free(S); free(P); free(invd);
        remove(path);
        printf("LU file %s is short or damaged (permutation, range or hash): removed (the LU is computed)\n", path); fflush(stdout);
        return 0;
    }
    for (int64_t i = 0; i < r2; i++) invd[i] = modinv(((const uint32_t *) S[i])[i]);
    *Sp = S; *Pp = P; *invdp = invd;
    lu_loaded = 1;
    printf("LU read from %s (%.1f GB) in %.0f s\n", path, (double) r2 * r2 * 4 / 1073741824.0, now() - t0_); fflush(stdout);
    return 1;
}

static void lu_save(const char *outpath, int64_t nrest, uint64_t **S, const int64_t *P)
{
    char path[4096], tmp[4096];
    snprintf(path, sizeof path, "%s.lu", outpath);
    snprintf(tmp, sizeof tmp, "%s.lu.tmp", outpath);
    double t0_ = now();
    FILE *f = fopen(tmp, "wb");
    int64_t h[9] = { LUMAGIC, (int64_t) fph, N, r, r1, r2, nrest, p, (int64_t) lu_hash(nrest, S, P) };
    int ok = f && fwrite(h, 8, 9, f) == 9 && fwrite(P, 8, nrest, f) == (size_t) nrest;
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
    const char *luck = probe ? NULL : getenv("ABCD_LUCK");                    /* M124: the resumable LU */
    if (luck && *luck) {
        int rc = lu_chunked(luck, nrest, t0);
        if (rc) return rc;
    }
    int use_lufile = !probe && !getenv("ABCD_NO_LUFILE") && !(luck && *luck);
    if (!(luck && *luck) && !(use_lufile && lu_load(argv[2], nrest, &S, &P, &invd))) {   /* M122: else the LU is computed */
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
        if (s32) rank = eliminate32(S32, nrest, r2, pc, blk > 1 ? blk : 64, tl, NULL);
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
    for (int64_t k = 0; k < r2; k++) R[r1 + k] = rest[(luck && *luck) ? Rq[k] : P[k]];      /* M124: Rq (chunked LU) */
    FILE *out = fopen(argv[2], "wb");
    if (!out) { perror("output"); return 2; }
    int64_t head[2] = { r, p };
    fwrite(head, 8, 2, out);
    fwrite(R, 8, r, out);
    fflush(out);
    /* 3. lifting */
    i128 *d = calloc(r, sizeof(i128)), *v = malloc(r * sizeof(i128));
    uint64_t *work = malloc(r * 8), *b = malloc((r2 + 1) * 8), *wv = malloc((r2 + 1) * 8);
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
            if (luck && *luck) {                     /* M124: y2 L E = b:  w E = b (pivot columns ascending), y2 L = w */
                for (int64_t a = 0; a < r2; a++) {
                    int64_t e = Eord[a], c = Epc[e];
                    uint64_t we = ((b[c] % pp) * Einv[e]) % pp;
                    wv[e] = we;
                    if (we && c + 1 < r2) {
                        uint64_t w = pp - we;
                        const uint32_t *row = Edat + Eoff[e] - c;              /* row[j] = entry at column j >= c */
                        #pragma omp parallel for simd schedule(static) if (r2 - c > 16384)
                        for (int64_t j = c + 1; j < r2; j++) {
                            uint64_t a_ = b[j] + (uint64_t) row[j] * w;
                            b[j] = a_ >= M ? a_ - M : a_;
                        }
                    }
                }
                for (int64_t e = r2 - 1; e >= 0; e--) {
                    uint64_t ye = wv[e] % pp;
                    x[r1 + e] = (uint32_t) ye;
                    if (ye && e > 0) {
                        uint64_t w = pp - ye;
                        const uint32_t *Le = Ldat + (size_t) e * (size_t) (e - 1) / 2;
                        #pragma omp parallel for simd schedule(static) if (e > 16384)
                        for (int64_t j = 0; j < e; j++) {
                            uint64_t a_ = wv[j] + (uint64_t) Le[j] * w;
                            wv[j] = a_ >= M ? a_ - M : a_;
                        }
                    }
                }
            } else {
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
            for (int64_t c = 0; c < r; c++) if (work[c] % pp) {
                if (lu_loaded) {                     /* M124: the LU file is not trusted again */
                    char lp[4096];
                    snprintf(lp, sizeof lp, "%s.lu", argv[2]);
                    remove(lp);
                    printf("LU file %s removed: the solve with it is wrong; a restart computes the LU\n", lp);
                }
                printf("FAIL the solve mod p is wrong at step %ld\n", total); return 3;
            }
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
        {                                            /* the residual after `total` steps, for a later resume */
            FILE *df = fopen(dtmp, "wb");
            if (df) { fwrite(d, sizeof(i128), r, df); fclose(df); rename(dtmp, dpath); }
        }
        printf("BATCH total=%ld time %.0f\n", total, now() - t0); fflush(stdout);
    }
    fclose(out);
    return 0;
}
