/* M123: does a polynomial family certificate of bounded GRADED degree exist?  (mod p)
   For a polynomial matrix M(t) (curve_matrix.py format, with its OUT.deg file of graded degrees R_r, nu.gamma):
   is there y(t) with  y(t)^T M(t) = d(t) e_0^T  and  deg y_r <= cap_r, where
     mode t:  cap_r = N - R_r                 (graded degree N in the line's homogeneous coordinates),
     mode e:  cap_r = floor((N - R_r) / 2)    (eps-line (Q, eps): eps has weight 2)?
   d(t) is given by its coefficients (low to high).

   Linear system over F_p: unknowns y_{r,a} (a <= cap_r); one equation per (column c, t^b). Its columns are projected
   by a structured random matrix Pi[(c, b), j] = alpha[c][j] * beta[b][j] to W = U + 1 columns (U = number of unknowns);
   Pi can select any W equations, so by Schwartz-Zippel it preserves the rank of the system and of the system with the
   target, with high probability. The transposed projected system [ (A Pi)^T | (e Pi)^T ] (W x (U+1)) is reduced in
   place (nmod_mat_lu: row echelon form with the column rank profile). The target is reachable iff the last column is
   not a pivot column.
   With OUTFILE: the particular solution (free unknowns = 0) is written and CHECKED on all equations of the
   unprojected system (exit 3 if the check fails).

   build: cc -O2 -o graded_capped graded_capped.c -lflint -lpthread
   usage: graded_capped MATRIX DEGFILE MODE N d0,d1,... [OUTFILE]
   env: THREADS (default 1); CAPMAX (optional upper bound on every cap_r, for tests)
   OUTFILE format: 'p U' then per row r: 'cap_r y_{r,0} .. y_{r,cap_r}' (cap_r = -1: no unknowns). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <flint/flint.h>
#include <flint/nmod.h>
#include <flint/nmod_mat.h>

typedef struct { long col, deg; ulong *c; } entry;
static ulong mix(ulong z) { z += 0x9e3779b97f4a7c15UL; z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9UL; z = (z ^ (z >> 27)) * 0x94d049bb133111ebUL; return z ^ (z >> 31); }
static double now(void) { struct timespec ts; clock_gettime(CLOCK_MONOTONIC, &ts); return ts.tv_sec + 1e-9 * ts.tv_nsec; }

int main(int argc, char **argv) {
    if (argc < 6) { fprintf(stderr, "usage: graded_capped MATRIX DEGFILE MODE N d0,d1,... [OUTFILE]\n"); return 2; }
    const char *env = getenv("THREADS"); if (env) flint_set_num_threads(atoi(env));
    long capmax = getenv("CAPMAX") ? atol(getenv("CAPMAX")) : -1;   /* optional: cap_r <= CAPMAX (tests) */
    double t0 = now();
    FILE *f = fopen(argv[1], "r"); char mode = argv[3][0]; long N = atol(argv[4]);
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
    long *R = malloc(nr * sizeof(long)), *cdeg = malloc(nc * sizeof(long));
    FILE *g = fopen(argv[2], "r"); if (!g) return 2;
    for (long i = 0; i < nr; i++) if (fscanf(g, "%ld", &R[i]) != 1) return 2;
    for (long c = 0; c < nc; c++) if (fscanf(g, "%ld", &cdeg[c]) != 1) return 2;
    fclose(g);
    /* target d */
    long nd = 1; for (char *s = argv[5]; *s; s++) if (*s == ',') nd++;
    ulong *d = malloc(nd * sizeof(ulong)); { char *s = argv[5]; for (long k = 0; k < nd; k++) { d[k] = strtoul(s, &s, 10) % p; if (*s == ',') s++; } }
    /* caps and unknown offsets */
    long *cap = malloc(nr * sizeof(long)), *off = malloc(nr * sizeof(long)), U = 0, B = 0;
    for (long i = 0; i < nr; i++) {
        long c = mode == 'e' ? ((N - R[i]) >= 0 ? (N - R[i]) / 2 : -1) : N - R[i];
        if (c < -1) c = -1;
        if (capmax >= 0 && c > capmax) c = capmax;
        cap[i] = c; off[i] = U; U += c + 1;
        long rd = 0; for (long e = 0; e < rnnz[i]; e++) if (rows[i][e].deg > rd) rd = rows[i][e].deg;
        if (c >= 0 && c + rd + 1 > B) B = c + rd + 1;
    }
    if (nd > B) B = nd;
    long W = U + 1;
    fprintf(stderr, "mode %c, N = %ld: %ld unknowns, t-powers 0..%ld, projected to %ld (%.2f GB)\n", mode, N, U, B - 1, W, 8.0 * W * (U + 1) / 1e9);
    if (U == 0) { printf("mode %c N = %ld: no unknowns\n", mode, N); return 0; }
    ulong *alpha = malloc((size_t) nc * W * sizeof(ulong)), *beta = malloc((size_t) B * W * sizeof(ulong));
    ulong seed = 0x2545F4914F6CDD1DUL ^ (ulong) N;
    for (long c = 0; c < nc; c++) for (long j = 0; j < W; j++) alpha[(size_t) c * W + j] = mix(seed + (ulong) c * 1000003UL + (ulong) j * 7919UL) % p;
    for (long b = 0; b < B; b++) for (long j = 0; j < W; j++) beta[(size_t) b * W + j] = mix(~seed + (ulong) b * 99991UL * 1000003UL + (ulong) j) % p;
    /* T = [ (A Pi)^T | (e Pi)^T ], W x (U + 1): column u = unknown (r, a) */
    nmod_mat_t T; nmod_mat_init(T, W, U + 1, p);
    ulong *tmp = malloc(W * sizeof(ulong));
    ulong **S = malloc((maxdeg + 1) * sizeof(ulong *)); for (long k = 0; k <= maxdeg; k++) S[k] = malloc(W * sizeof(ulong));
    for (long i = 0; i < nr; i++) {
        if (cap[i] < 0) continue;
        /* S_k = sum_e c_{e,k} alpha[col_e]  (k = 0..row degree) */
        long rd = 0; for (long e = 0; e < rnnz[i]; e++) if (rows[i][e].deg > rd) rd = rows[i][e].deg;
        for (long k = 0; k <= rd; k++) memset(S[k], 0, W * sizeof(ulong));
        for (long e = 0; e < rnnz[i]; e++) { entry *E = &rows[i][e]; ulong *al = alpha + (size_t) E->col * W;
            for (long k = 0; k <= E->deg; k++) { ulong ck = E->c[k]; if (!ck) continue; ulong *sk = S[k];
                for (long j = 0; j < W; j++) sk[j] = nmod_add(sk[j], nmod_mul(ck, al[j], mod), mod); } }
        for (long a = 0; a <= cap[i]; a++) {
            long u = off[i] + a;
            memset(tmp, 0, W * sizeof(ulong));
            for (long k = 0; k <= rd; k++) { ulong *be = beta + (size_t) (a + k) * W, *sk = S[k];
                for (long j = 0; j < W; j++) tmp[j] = nmod_add(tmp[j], nmod_mul(sk[j], be[j], mod), mod); }
            for (long j = 0; j < W; j++) nmod_mat_entry(T, j, u) = tmp[j];
        }
    }
    for (long j = 0; j < W; j++) { ulong s = 0; for (long k = 0; k < nd; k++) s = nmod_add(s, nmod_mul(d[k], nmod_mul(alpha[j], beta[(size_t) k * W + j], mod), mod), mod); nmod_mat_entry(T, j, U) = s; }
    free(alpha); free(beta);
    double t1 = now();
    /* in-place generalised LU (row echelon form with the column rank profile in the upper part) */
    slong *perm = malloc(W * sizeof(slong));
    long rk = nmod_mat_lu(perm, T, 0);
    double t2 = now();
    long *pc = malloc((rk + 1) * sizeof(long)); int target_pivot = 0;
    { long c = 0; for (long i = 0; i < rk; i++) { while (c <= U && nmod_mat_entry(T, i, c) == 0) c++;
        if (c > U) { fprintf(stderr, "LU: row %ld has no pivot\n", i); return 3; } pc[i] = c; if (c == U) target_pivot = 1; c++; } }
    long rA = target_pivot ? rk - 1 : rk;
    printf("mode %c, N = %ld: %ld unknowns, rank %ld, kernel %ld: %s   (build %.1f s, lu %.1f s)\n", mode, N, U, rA, U - rA,
           target_pivot ? "no solution" : "SOLUTION", t1 - t0, t2 - t1);
    fflush(stdout);
    if (target_pivot || argc < 7) return 0;
    /* particular solution, free unknowns 0: back substitution in the echelon form  sum_{c >= pc[i]} T[i][c] y[c] = T[i][U] */
    ulong *y = calloc(U, sizeof(ulong));
    for (long i = rk - 1; i >= 0; i--) {
        ulong s = nmod_mat_entry(T, i, U);
        for (long k = i + 1; k < rk; k++) { ulong a = nmod_mat_entry(T, i, pc[k]); if (a) s = nmod_sub(s, nmod_mul(a, y[pc[k]], mod), mod); }
        y[pc[i]] = nmod_mul(s, nmod_inv(nmod_mat_entry(T, i, pc[i]), mod), mod);
    }
    nmod_mat_clear(T);
    /* check on all equations: sum_r y_r(t) M_r(t) = d(t) e_0 */
    long Bc = B + 1; ulong *acc = calloc((size_t) nc * Bc, sizeof(ulong));
    for (long i = 0; i < nr; i++) for (long a = 0; a <= cap[i]; a++) { ulong ya = y[off[i] + a]; if (!ya) continue;
        for (long e = 0; e < rnnz[i]; e++) { entry *E = &rows[i][e]; ulong *ac = acc + (size_t) E->col * Bc;
            for (long k = 0; k <= E->deg; k++) ac[a + k] = nmod_add(ac[a + k], nmod_mul(ya, E->c[k], mod), mod); } }
    long bad = 0;
    for (long c = 0; c < nc; c++) for (long b = 0; b < Bc; b++) { ulong want = (c == 0 && b < nd) ? d[b] : 0; if (acc[(size_t) c * Bc + b] != want) bad++; }
    printf("check on all %ld x %ld equations: %s (%ld mismatches)\n", nc, Bc, bad ? "FAILED" : "passed", bad);
    FILE *o = fopen(argv[6], "w"); fprintf(o, "%lu %ld\n", p, U);
    for (long i = 0; i < nr; i++) { fprintf(o, "%ld", cap[i]); for (long a = 0; a <= cap[i]; a++) fprintf(o, " %lu", y[off[i] + a]); fprintf(o, "\n"); }
    fclose(o);
    return bad ? 3 : 0;
}
