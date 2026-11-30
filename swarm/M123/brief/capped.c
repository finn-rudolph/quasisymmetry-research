/* M123 brief writer: is there a POLYNOMIAL family certificate of degree <= K in the parameter?
   For a polynomial matrix M(t) mod p (format of line_matrix.py / beta_matrix.py; target = column 0, at t^SHIFT):
   does  y(t)^T M(t) = t^SHIFT e_0^T  have a solution with deg y <= K ?

   build: cc -O2 -o capped capped.c -lflint
   usage: capped MATRIX K [SHIFT]
   Linear system over F_p: unknowns y_{i,a} (row i, t^a, a <= K); one equation per (column c, t^b), b <= K + maxdeg:
   the R x C matrix A (R = nrows (K+1)) and e = (column 0, t^SHIFT). e is in the row span of A iff
   rank [A; e] = rank A. Both ranks are computed after a random projection of the C columns to R + 1 columns
   (structured: the entry for column (c, t^b) and output j is alpha[c][j] * gamma[b][j], alpha, gamma pseudo-random;
   rank is preserved with high probability by Schwartz-Zippel), so the memory is one R x (R+1) matrix (reduced in place) and the rref's workspace.  Prints "SOLUTION" or "no solution". */
#include <stdio.h>
#include <stdlib.h>
#include <flint/flint.h>
#include <flint/nmod.h>
#include <flint/nmod_mat.h>

typedef struct { long col, deg; ulong *c; } entry;
static ulong mix(ulong z) { z += 0x9e3779b97f4a7c15UL; z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9UL; z = (z ^ (z >> 27)) * 0x94d049bb133111ebUL; return z ^ (z >> 31); }

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: capped MATRIX K [SHIFT]\n"); return 2; }
    FILE *f = fopen(argv[1], "r"); long K = atol(argv[2]), SH = argc > 3 ? atol(argv[3]) : 0;
    long nr, nc, maxdeg; ulong p; nmod_t mod;
    if (!f || fscanf(f, "%ld %ld %ld %lu", &nr, &nc, &maxdeg, &p) != 4) return 2;
    nmod_init(&mod, p);
    long *rnnz = malloc(nr * sizeof(long)); entry **rows = malloc(nr * sizeof(entry *));
    for (long i = 0; i < nr; i++) {
        if (fscanf(f, "%ld", &rnnz[i]) != 1) return 2;
        rows[i] = malloc(rnnz[i] * sizeof(entry));
        for (long e = 0; e < rnnz[i]; e++) {
            entry *E = &rows[i][e];
            if (fscanf(f, "%ld %ld", &E->col, &E->deg) != 2) return 2;
            E->c = malloc((E->deg + 1) * sizeof(ulong));
            for (long k = 0; k <= E->deg; k++) if (fscanf(f, "%lu", &E->c[k]) != 1) return 2;
        }
    }
    fclose(f);
    long R = nr * (K + 1), B = K + maxdeg + 1, W = R + 1;
    if (SH >= B) { fprintf(stderr, "SHIFT too large\n"); return 2; }
    fprintf(stderr, "K = %ld, shift %ld: system %ld x %ld, projected to %ld x %ld (%.2f GB)\n", K, SH, R, nc * B, W, W, 16.0 * W * W / 1e9);
    /* structured random projection: Pi[(col, b), j] = alpha[col][j] * gamma[b][j] (rank-preserving w.h.p.) */
    ulong *alpha = malloc((size_t) nc * W * sizeof(ulong)), *gam = malloc((size_t) B * W * sizeof(ulong));
    for (long c = 0; c < nc; c++) for (long j = 0; j < W; j++) alpha[(size_t) c * W + j] = mix((ulong) c * 1000003UL + j) % p;
    for (long b = 0; b < B; b++) for (long j = 0; j < W; j++) gam[(size_t) b * W + j] = mix(0x5bd1e995UL + (ulong) b * 7919UL * 1000003UL + j) % p;
    nmod_mat_t P; nmod_mat_init(P, R, W, p);
    ulong *ev = malloc(W * sizeof(ulong));
    ulong *tmp = malloc(W * sizeof(ulong));
    for (long i = 0; i < nr; i++) for (long a = 0; a <= K; a++) {
        ulong *dst = nmod_mat_entry_ptr(P, i * (K + 1) + a, 0);
        for (long e = 0; e < rnnz[i]; e++) { entry *E = &rows[i][e];
            /* tmp_j = sum_k c_k gamma[a+k][j] */
            for (long j = 0; j < W; j++) tmp[j] = 0;
            for (long k = 0; k <= E->deg; k++) { if (!E->c[k]) continue; ulong *g = gam + (size_t) (a + k) * W;
                for (long j = 0; j < W; j++) tmp[j] = nmod_add(tmp[j], nmod_mul(E->c[k], g[j], mod), mod); }
            ulong *al = alpha + (size_t) E->col * W;
            for (long j = 0; j < W; j++) dst[j] = nmod_add(dst[j], nmod_mul(tmp[j], al[j], mod), mod);
        }
    }
    for (long j = 0; j < W; j++) ev[j] = nmod_mul(alpha[j], gam[(size_t) SH * W + j], mod);   /* column 0 at t^SH */
    free(alpha); free(gam);
    /* rref of the projected A in place; then reduce the projected e against it */
    long r0 = nmod_mat_rref(P), r1 = r0;
    for (long i = 0; i < r0; i++) {
        ulong *row = nmod_mat_entry_ptr(P, i, 0); long pc = 0; while (pc < W && row[pc] == 0) pc++;
        if (pc == W || row[pc] != 1) { fprintf(stderr, "unexpected rref row %ld\n", i); return 3; }
        ulong c = ev[pc]; if (!c) continue;
        for (long j = pc; j < W; j++) ev[j] = nmod_sub(ev[j], nmod_mul(c, row[j], mod), mod);
    }
    for (long j = 0; j < W; j++) if (ev[j]) { r1 = r0 + 1; break; }
    printf("K = %ld, shift %ld: rank A = %ld, rank [A; e] = %ld (of %ld rows): %s\n", K, SH, r0, r1, R,
           r0 == r1 ? "SOLUTION" : "no solution");
    return 0;
}
