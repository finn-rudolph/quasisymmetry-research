#include <stdio.h>
#include <string.h>
#include <flint/fmpz_mat.h>
#include <flint/fmpz_vec.h>
#include <stdlib.h>
#include <flint/fmpz.h>
#include <flint/fmpz_poly.h>
#include <flint/fmpz_poly_factor.h>
#include <flint/fmpz_poly_mat.h>
/* The caller proves a degree bound by row and column weights.  Evaluating at
   bound+1 distinct integers then determines the determinant over Z[Q]. */
static void bounded_det(fmpz_poly_t det, const fmpz_poly_mat_t M, int bound) {
    int n = bound+1;
    fmpz *xs = _fmpz_vec_init(n), *ys = _fmpz_vec_init(n);
    slong size = fmpz_poly_mat_nrows(M);
    #pragma omp parallel for num_threads(4) schedule(dynamic,4)
    for(int v=0; v<n; v++) {
        fmpz_mat_t value;
        fmpz_mat_init(value,size,size);
        fmpz_set_si(xs+v,v-bound/2);
        for(slong i=0; i<size; i++)
            for(slong j=0; j<size; j++)
                fmpz_poly_evaluate_fmpz(fmpz_mat_entry(value,i,j),fmpz_poly_mat_entry(M,i,j),xs+v);
        fmpz_mat_det(ys+v,value);
        fmpz_mat_clear(value);
    }
    fmpz_poly_interpolate_exact_newton(det,xs,ys,n);
    _fmpz_vec_clear(xs,n);
    _fmpz_vec_clear(ys,n);
}
int main(int argc, char **argv) {
    int count = argc > 1 ? atoi(argv[1]) : 4;
    if (count <= 0) return 1;
    int rows,cols,terms,i,j,k,selected;
    if(scanf("%d%d",&rows,&cols)!=2) return 1;
    fmpz_poly_mat_t matrix,minor;
    fmpz_poly_mat_init(matrix,rows,cols); fmpz_poly_mat_init(minor,cols,cols);
    fmpz_poly_t determinant,gcd;
    fmpz_poly_init(determinant); fmpz_poly_init(gcd);
    fmpz_t c; fmpz_init(c);
    for(i=0;i<rows;i++) {
        if(scanf("%d",&terms)!=1) return 1;
        while(terms--) {
            if(scanf("%d%d",&j,&k)!=2 || !fmpz_fread(stdin,c)) return 1;
            fmpz_poly_set_coeff_fmpz(fmpz_poly_mat_entry(matrix,i,j),k,c);
        }
    }
    for(int m=0;m<count;m++) {
        int bound=-1;
        if(argc>2 && !strcmp(argv[2],"bounded") && (scanf("%d",&bound)!=1 || bound<0)) return 1;
        for(i=0;i<cols;i++){
            if(scanf("%d",&selected)!=1) return 1;
            for(j=0;j<cols;j++)
                fmpz_poly_set(fmpz_poly_mat_entry(minor,i,j),fmpz_poly_mat_entry(matrix,selected,j));
        }
        if(bound>=0) bounded_det(determinant,minor,bound);
        else fmpz_poly_mat_det_interpolate(determinant,minor);
        fmpz_poly_gcd(gcd,determinant,gcd);
    }
    fmpz_poly_factor_t fac; fmpz_poly_factor_init(fac); fmpz_poly_factor(fac,gcd);
    for(i=0;i<fac->num;i++){
        printf("%ld ",fac->exp[i]); fmpz_poly_print_pretty(fac->p+i,"Q"); puts("");
    }
    return 0;
}
