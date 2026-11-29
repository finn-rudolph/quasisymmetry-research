/*
 * Upper bound a row rank over a rational function field. The entries are
 * integer polynomials in at most three variables. Every division is exact.
 * A line of the pivot file specifies one row to set aside.
 *
 * R13 strategy copy (pivot_full.c): the same elimination, run on the FULL matrix A (not A_O) along a schedule chosen
 * mod p at the test point.  It prints every set-aside pivot entry ("PIVOT k poly") and every non-unit content divided
 * out of a row ("CONTENT poly").  Lower bound: at a parameter point where no printed polynomial vanishes, the
 * set-aside rows stay in the row space of A(point) (contents nonzero) and are in echelon form with nonzero pivots, so
 * rank A(point) >= steps.  Source: swarm/M112/astra/parameter_rank.c (astra-AX).
 */
#include <flint/fmpz_mpoly.h>
#include <omp.h>
#include <stdio.h>
#include <stdlib.h>

typedef fmpz_mpoly_struct Poly;

typedef struct {
    fmpz_mpoly_t factor, quotient, left, right, product1, product2;
} Workspace;

static void init_workspace(Workspace *w, const fmpz_mpoly_ctx_t ctx)
{
    fmpz_mpoly_init(w->factor, ctx);
    fmpz_mpoly_init(w->quotient, ctx);
    fmpz_mpoly_init(w->left, ctx);
    fmpz_mpoly_init(w->right, ctx);
    fmpz_mpoly_init(w->product1, ctx);
    fmpz_mpoly_init(w->product2, ctx);
}

static void clear_workspace(Workspace *w, const fmpz_mpoly_ctx_t ctx)
{
    fmpz_mpoly_clear(w->factor, ctx);
    fmpz_mpoly_clear(w->quotient, ctx);
    fmpz_mpoly_clear(w->left, ctx);
    fmpz_mpoly_clear(w->right, ctx);
    fmpz_mpoly_clear(w->product1, ctx);
    fmpz_mpoly_clear(w->product2, ctx);
}

static void divide_exact(Poly *q, const Poly *a, const Poly *b, const fmpz_mpoly_ctx_t ctx)
{
    if (!fmpz_mpoly_divides(q, a, b, ctx)) abort();
}

static void primitive_row(Poly *row, slong cols, Workspace *w, const fmpz_mpoly_ctx_t ctx)
{
    slong shortest = -1;
    for (slong j=0; j<cols; ++j)
        if (!fmpz_mpoly_is_zero(row+j,ctx) &&
            (shortest < 0 || row[j].length < row[shortest].length))
            shortest = j;
    if (shortest < 0) return;
    fmpz_mpoly_set(w->factor,row+shortest,ctx);
    for (slong j=0; j<cols && !fmpz_mpoly_is_one(w->factor,ctx); ++j) {
        if (j==shortest || fmpz_mpoly_is_zero(row+j,ctx)) continue;
        if (!fmpz_mpoly_divides(w->quotient,row+j,w->factor,ctx))
            if (!fmpz_mpoly_gcd(w->factor,w->factor,row+j,ctx)) abort();
    }
    if (fmpz_mpoly_is_one(w->factor,ctx)) return;
    if (fmpz_mpoly_total_degree_si(w->factor,ctx) > 0) {
        char *s = fmpz_mpoly_get_str_pretty(w->factor, NULL, ctx);
        #pragma omp critical
        { printf("CONTENT %s\n", s); }
        flint_free(s);
    }
    for (slong j=0; j<cols; ++j) {
        if (!fmpz_mpoly_is_zero(row+j,ctx)) {
            divide_exact(w->quotient,row+j,w->factor,ctx);
            fmpz_mpoly_swap(w->quotient,row+j,ctx);
        }
    }
}

static void eliminate(Poly *row, const Poly *pivot, slong col, slong cols,
                      Workspace *w, const fmpz_mpoly_ctx_t ctx)
{
    if (fmpz_mpoly_is_zero(row+col,ctx)) return;
    if (!fmpz_mpoly_gcd(w->factor,pivot+col,row+col,ctx)) abort();
    divide_exact(w->left,pivot+col,w->factor,ctx);
    divide_exact(w->right,row+col,w->factor,ctx);
    for (slong j=0; j<cols; ++j) {
        if (fmpz_mpoly_is_zero(row+j,ctx) && fmpz_mpoly_is_zero(pivot+j,ctx)) continue;
        fmpz_mpoly_mul(w->product1,w->left,row+j,ctx);
        fmpz_mpoly_mul(w->product2,w->right,pivot+j,ctx);
        fmpz_mpoly_sub(row+j,w->product1,w->product2,ctx);
        if (fmpz_mpoly_is_zero(row+j,ctx)) {
            fmpz_mpoly_clear(row+j,ctx);
            fmpz_mpoly_init(row+j,ctx);
        }
    }
    primitive_row(row,cols,w,ctx);
}

int main(void)
{
    slong rows,cols,ncoeff,nvars,steps;
    if (scanf("%ld%ld%ld%ld%ld",&rows,&cols,&ncoeff,&nvars,&steps)!=5 ||
        rows<=0 || cols<=0 || ncoeff<=0 || nvars<1 || nvars>3 || steps>rows) return 1;
    const char *names[]={"A","B","C"};
    fmpz_mpoly_ctx_t ctx;
    fmpz_mpoly_ctx_init(ctx,nvars,ORD_DEGREVLEX);
    Poly *coeff=calloc(ncoeff,sizeof(*coeff)), *matrix=calloc(rows*cols,sizeof(*matrix));
    int *active=calloc(rows,sizeof(*active));
    char *buffer=malloc(1000000);
    if (!coeff || !matrix || !active || !buffer) return 1;
    for (slong i=0; i<ncoeff; ++i) {
        fmpz_mpoly_init(coeff+i,ctx);
        if (scanf("%999999s",buffer)!=1 || fmpz_mpoly_set_str_pretty(coeff+i,buffer,names,ctx))
            return 1;
    }
    free(buffer);
    for (slong i=0; i<rows*cols; ++i) fmpz_mpoly_init(matrix+i,ctx);
    for (slong i=0; i<rows; ++i) {
        slong n;
        if (scanf("%ld",&n)!=1 || n<0 || n>cols) return 1;
        active[i]=1;
        for (slong k=0; k<n; ++k) {
            slong j,l;
            if (scanf("%ld%ld",&j,&l)!=2 || j<0 || j>=cols || l<0 || l>=ncoeff) return 1;
            fmpz_mpoly_set(matrix+i*cols+j,coeff+l,ctx);
        }
    }
    for (slong i=0; i<ncoeff; ++i) fmpz_mpoly_clear(coeff+i,ctx);
    free(coeff);

    int threads=omp_get_max_threads();
    if (threads>4) threads=4;
    Workspace *work=calloc(threads,sizeof(*work));
    if (!work) return 1;
    for (int k=0; k<threads; ++k) init_workspace(work+k,ctx);
    #pragma omp parallel for num_threads(threads) schedule(dynamic)
    for (slong i=0; i<rows; ++i)
        primitive_row(matrix+i*cols,cols,work+omp_get_thread_num(),ctx);
    for (slong k=0; k<steps; ++k) {
        slong i,j;
        if (scanf("%ld%ld",&i,&j)!=2 || i<0 || i>=rows || j<0 || j>=cols) return 1;
        Poly *pivot=matrix+i*cols;
        if (!active[i] || fmpz_mpoly_is_zero(pivot+j,ctx)) return 1;
        active[i]=0;
        {
            char *s = fmpz_mpoly_get_str_pretty(pivot+j, NULL, ctx);
            printf("PIVOT %ld %s\n", k, s);
            fflush(stdout);
            flint_free(s);
        }
        #pragma omp parallel for num_threads(threads) schedule(dynamic)
        for (slong l=0; l<rows; ++l)
            if (active[l]) eliminate(matrix+l*cols,pivot,j,cols,work+omp_get_thread_num(),ctx);
        for (slong t=0; t<cols; ++t) {
            fmpz_mpoly_clear(pivot+t,ctx);
            fmpz_mpoly_init(pivot+t,ctx);
        }
    }
    slong nonzero=0;
    for (slong i=0; i<rows; ++i) if (active[i])
        for (slong j=0; j<cols; ++j) if (!fmpz_mpoly_is_zero(matrix+i*cols+j,ctx)) { nonzero++; break; }
    printf("REMAINING_NONZERO_ROWS %ld\n", nonzero);
    for (int k=0; k<threads; ++k) clear_workspace(work+k,ctx);
    for (slong i=0; i<rows*cols; ++i) fmpz_mpoly_clear(matrix+i,ctx);
    fmpz_mpoly_ctx_clear(ctx);
    free(work);
    free(matrix);
    free(active);
    return 0;
}
