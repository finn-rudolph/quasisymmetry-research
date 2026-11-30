/* M123: ranks of a polynomial matrix (line_matrix.py / curve_matrix.py format) at points t0, mod p.
   For each t0: rank M(t0), rank [M(t0); e_0]; e_0 in the row span iff equal (a point certificate exists mod p).
   build: cc -O2 -o pointrank pointrank.c -lflint
   usage: pointrank MATRIX t0 [t0 ...]      (t0 integers mod p) */
#include <stdio.h>
#include <stdlib.h>
#include <flint/flint.h>
#include <flint/nmod.h>
#include <flint/nmod_mat.h>

typedef struct { long row, col, deg; ulong *c; } ent;

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: pointrank MATRIX t0 ...\n"); return 2; }
    FILE *f = fopen(argv[1], "r"); long nr, nc, maxdeg; ulong p; nmod_t mod;
    if (!f || fscanf(f, "%ld %ld %ld %lu", &nr, &nc, &maxdeg, &p) != 4) return 2;
    nmod_init(&mod, p);
    long cap = 1 << 20, n = 0; ent *E = malloc(cap * sizeof(ent));
    for (long i = 0; i < nr; i++) {
        long nnz; if (fscanf(f, "%ld", &nnz) != 1) return 2;
        for (long e = 0; e < nnz; e++) {
            if (n == cap) { cap *= 2; E = realloc(E, cap * sizeof(ent)); }
            ent *x = &E[n++]; x->row = i;
            if (fscanf(f, "%ld %ld", &x->col, &x->deg) != 2) return 2;
            x->c = malloc((x->deg + 1) * sizeof(ulong));
            for (long k = 0; k <= x->deg; k++) if (fscanf(f, "%lu", &x->c[k]) != 1) return 2;
        }
    }
    fclose(f);
    for (int a = 2; a < argc; a++) {
        ulong t0 = strtoul(argv[a], 0, 10) % p;
        nmod_mat_t M; nmod_mat_init(M, nr + 1, nc, p);
        for (long e = 0; e < n; e++) {
            ulong v = 0; for (long k = E[e].deg; k >= 0; k--) v = nmod_add(nmod_mul(v, t0, mod), E[e].c[k], mod);
            nmod_mat_entry(M, E[e].row, E[e].col) = nmod_add(nmod_mat_entry(M, E[e].row, E[e].col), v, mod);
        }
        nmod_mat_t A; nmod_mat_window_init(A, M, 0, 0, nr, nc);
        nmod_mat_t B; nmod_mat_init_set(B, A); long r0 = nmod_mat_rank(B); nmod_mat_clear(B);
        nmod_mat_window_clear(A);
        nmod_mat_entry(M, nr, 0) = 1;
        long r1 = nmod_mat_rank(M);
        printf("t0 = %lu: rank M = %ld, rank [M; e0] = %ld: %s\n", t0, r0, r1, r0 == r1 ? "e0 IN row span" : "e0 NOT in row span");
        fflush(stdout);
        nmod_mat_clear(M);
    }
    return 0;
}
