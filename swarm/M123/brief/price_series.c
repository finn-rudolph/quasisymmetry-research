/* M123 brief writer: power series of a preconditioned solution of  z^T A(t) = e_0^T  around a random point t*,
   for a polynomial matrix M(t) mod p (file of line_matrix.py), to order N; output the series of f = u . z.

   build: cc -O2 -o price_series price_series.c -lflint
   usage: price_series MATRIX SEED K N OUT
     SEED  fixes t* and the independent row set R (the same for every K); K selects the preconditioner G_K
           (K = -1: G = 0, i.e. the unique solution supported on the rows R).
     Preconditioner: A(t) = M_R(t) + G_K M_rest(t) (r x n, G_K random constant), S = pivot columns of A(t*).
     z(t) solves A_S(t)^T z = e_0|_S. In x = t - t*: z = sum_j z_j x^j, computed by
     z_j = (A_S(t*)^T)^{-1} ( e_0|_S [j = 0]  -  sum_{d >= 1} A_{S,d}^T z_{j-d} ),
     where A(t* + x) = sum_d A_d x^d. Every order is checked on ALL columns of A (not only S): the series must satisfy
     z^T A = e_0^T mod x^{j+1}; exit 3 if not.
   OUT: first line 'p tstar N rank', then f_0 .. f_{N-1} (one per line), f = u . z, u random from SEED and K.
   The denominator of f (a rational function of x) is, with high probability, that of z; it is a multiple of the line
   annihilator d_l. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <flint/flint.h>
#include <flint/nmod.h>
#include <flint/nmod_mat.h>
#include <flint/ulong_extras.h>

typedef struct { long row, col; ulong v; } trip;
static long nr, nc, maxdeg; static ulong p; static nmod_t mod;

int main(int argc, char **argv) {
    if (argc != 6) { fprintf(stderr, "usage: price_series MATRIX SEED K N OUT\n"); return 2; }
    FILE *f = fopen(argv[1], "r");
    ulong seed = strtoul(argv[2], 0, 10); long K = atol(argv[3]), N = atol(argv[4]);
    if (!f || fscanf(f, "%ld %ld %ld %lu", &nr, &nc, &maxdeg, &p) != 4) return 2;
    nmod_init(&mod, p);
    flint_rand_t st; flint_rand_init(st); flint_rand_set_seed(st, seed, seed ^ 0x9e3779b97f4a7c15UL);
    ulong tstar = n_randint(st, p);
    /* read rows; Taylor-shift every entry to x = t - t* ; store per degree d a list of triples */
    long *cnt = calloc(maxdeg + 1, sizeof(long)), *cap = malloc((maxdeg + 1) * sizeof(long));
    trip **Md = malloc((maxdeg + 1) * sizeof(trip *));
    for (long d = 0; d <= maxdeg; d++) { cap[d] = 1 << 16; Md[d] = malloc(cap[d] * sizeof(trip)); }
    ulong *c = malloc((maxdeg + 1) * sizeof(ulong));
    for (long i = 0; i < nr; i++) {
        long nnz; if (fscanf(f, "%ld", &nnz) != 1) return 2;
        for (long e = 0; e < nnz; e++) {
            long col, deg; if (fscanf(f, "%ld %ld", &col, &deg) != 2) return 2;
            for (long k = 0; k <= deg; k++) if (fscanf(f, "%lu", &c[k]) != 1) return 2;
            /* Taylor shift: c(t* + x), synthetic division */
            for (long k = 0; k < deg; k++) for (long l = deg - 1; l >= k; l--) c[l] = nmod_add(c[l], nmod_mul(c[l + 1], tstar, mod), mod);
            for (long d = 0; d <= deg; d++) if (c[d]) {
                if (cnt[d] == cap[d]) { cap[d] *= 2; Md[d] = realloc(Md[d], cap[d] * sizeof(trip)); }
                Md[d][cnt[d]++] = (trip){i, col, c[d]};
            }
        }
    }
    fclose(f);
    /* M(t*) dense = M_0 */
    nmod_mat_t M0, MT; nmod_mat_init(M0, nr, nc, p); nmod_mat_init(MT, nc, nr, p);
    for (long e = 0; e < cnt[0]; e++) nmod_mat_entry(M0, Md[0][e].row, Md[0][e].col) = nmod_add(nmod_mat_entry(M0, Md[0][e].row, Md[0][e].col), Md[0][e].v, mod);
    nmod_mat_transpose(MT, M0);
    slong *piv = malloc(nr * sizeof(slong)), *perm = malloc(nc * sizeof(slong));
    long r = _nmod_mat_rref(MT, piv, perm);
    long *pos = malloc(nr * sizeof(long)); /* pos[i] = index in R, or -1-(index in rest) */
    long *R = malloc(r * sizeof(long)), *Rc = malloc((nr - r) * sizeof(long)); char *inR = calloc(nr, 1);
    for (long i = 0; i < r; i++) { R[i] = piv[i]; inR[piv[i]] = 1; }
    for (long i = 0, k = 0; i < nr; i++) if (!inR[i]) Rc[k++] = i;
    for (long i = 0; i < r; i++) pos[R[i]] = i;
    for (long i = 0; i < nr - r; i++) pos[Rc[i]] = -1 - i;
    /* preconditioner K: advance the stream K times */
    nmod_mat_t G; nmod_mat_init(G, r, nr - r, p);
    ulong *u = malloc(r * sizeof(ulong));
    for (long k = 0; k <= (K < 0 ? 0 : K); k++) {   /* K < 0: no mixing (G = 0), the unique solution on the rows R */
        for (long i = 0; i < r; i++) for (long j = 0; j < nr - r; j++) nmod_mat_entry(G, i, j) = K < 0 ? 0 : n_randint(st, p);
        for (long i = 0; i < r; i++) u[i] = n_randint(st, p);
    }
    /* A0 = M0_R + G M0_rest; S = pivot columns */
    nmod_mat_t MR, MRc, A0, T; nmod_mat_init(MR, r, nc, p); nmod_mat_init(MRc, nr - r, nc, p);
    nmod_mat_init(A0, r, nc, p); nmod_mat_init(T, r, nc, p);
    for (long i = 0; i < r; i++) for (long cc = 0; cc < nc; cc++) nmod_mat_entry(MR, i, cc) = nmod_mat_entry(M0, R[i], cc);
    for (long i = 0; i < nr - r; i++) for (long cc = 0; cc < nc; cc++) nmod_mat_entry(MRc, i, cc) = nmod_mat_entry(M0, Rc[i], cc);
    nmod_mat_mul(T, G, MRc); nmod_mat_add(A0, MR, T);
    nmod_mat_t W; nmod_mat_init_set(W, A0);
    slong *pv = malloc(nc * sizeof(slong)), *pp = malloc(r * sizeof(slong));
    long rk = _nmod_mat_rref(W, pv, pp);
    if (rk != r) { fprintf(stderr, "preconditioner rank %ld != %ld\n", rk, r); return 3; }
    long *S = malloc(r * sizeof(long)), pos0 = -1; char *inS = calloc(nc, 1);
    for (long i = 0; i < r; i++) { S[i] = pv[i]; inS[pv[i]] = 1; if (pv[i] == 0) pos0 = i; }
    if (pos0 < 0) { fprintf(stderr, "column 0 not a pivot column\n"); return 3; }
    /* inverse of A0_S^T */
    nmod_mat_t AS, Inv; nmod_mat_init(AS, r, r, p); nmod_mat_init(Inv, r, r, p);
    for (long i = 0; i < r; i++) for (long j = 0; j < r; j++) nmod_mat_entry(AS, j, i) = nmod_mat_entry(A0, i, S[j]);
    if (!nmod_mat_inv(Inv, AS)) { fprintf(stderr, "singular\n"); return 3; }
    nmod_mat_t GT; nmod_mat_init(GT, nr - r, r, p); nmod_mat_transpose(GT, G);
    fprintf(stderr, "p %lu t* %lu rank %ld, preconditioner %ld, order %ld; nnz per degree:", p, tstar, r, K, N);
    for (long d = 0; d <= maxdeg; d++) fprintf(stderr, " %ld", cnt[d]);
    fprintf(stderr, "\n");
    nmod_mat_clear(W); nmod_mat_clear(T); nmod_mat_clear(MR); nmod_mat_clear(MRc); nmod_mat_clear(MT); nmod_mat_clear(M0);
    /* series: w_j in F^nr (w_R = z_j, w_rest = G^T z_j); ring buffer of the last maxdeg+1 */
    long L = maxdeg + 1;
    ulong **w = malloc(L * sizeof(ulong *)); for (long k = 0; k < L; k++) w[k] = calloc(nr, sizeof(ulong));
    ulong *acc = malloc(nc * sizeof(ulong)), *rhs = malloc(r * sizeof(ulong)), *z = malloc(r * sizeof(ulong));
    FILE *out = fopen(argv[5], "w");
    fprintf(out, "%lu %lu %ld %ld\n", p, tstar, N, r);
    for (long j = 0; j < N; j++) {
        /* acc = sum_{d=1}^{min(j,maxdeg)} M_d^T w_{j-d}  (all columns) */
        memset(acc, 0, nc * sizeof(ulong));
        for (long d = 1; d <= maxdeg && d <= j; d++) {
            ulong *wv = w[(j - d) % L];
            for (long e = 0; e < cnt[d]; e++) { trip *E = &Md[d][e]; acc[E->col] = nmod_add(acc[E->col], nmod_mul(E->v, wv[E->row], mod), mod); }
        }
        for (long i = 0; i < r; i++) rhs[i] = nmod_neg(acc[S[i]], mod);
        if (j == 0) rhs[pos0] = nmod_add(rhs[pos0], 1, mod);
        for (long i = 0; i < r; i++) {
            unsigned __int128 s = 0; ulong *row = nmod_mat_row_ptr(Inv, i);
            for (long k = 0; k < r; k++) s += (unsigned __int128) row[k] * rhs[k];
            z[i] = (ulong) (s % p);
        }
        ulong *wj = w[j % L];
        for (long i = 0; i < r; i++) wj[R[i]] = z[i];
        for (long i = 0; i < nr - r; i++) {
            unsigned __int128 s = 0; ulong *gr = nmod_mat_row_ptr(GT, i);
            for (long k = 0; k < r; k++) s += (unsigned __int128) gr[k] * z[k];
            wj[Rc[i]] = (ulong) (s % p);
        }
        /* full check on every column: acc + M_0^T w_j = e_0 [j = 0] */
        for (long e = 0; e < cnt[0]; e++) { trip *E = &Md[0][e]; acc[E->col] = nmod_add(acc[E->col], nmod_mul(E->v, wj[E->row], mod), mod); }
        for (long cc = 0; cc < nc; cc++) if (acc[cc] != (ulong) (j == 0 && cc == 0)) {
            fprintf(stderr, "check failed at order %ld, column %ld\n", j, cc); return 3; }
        unsigned __int128 s = 0; for (long i = 0; i < r; i++) s += (unsigned __int128) u[i] * z[i];
        fprintf(out, "%lu\n", (ulong) (s % p));
        if (j % 5000 == 0) { fflush(out); fprintf(stderr, "order %ld\n", j); }
    }
    fclose(out);
    return 0;
}
