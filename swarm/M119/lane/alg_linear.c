#include <stdio.h>
#include <stdlib.h>
#include <flint/flint.h>
#include <flint/fmpz.h>
#include <flint/nmod_mat.h>
#include <flint/fmpz_mat.h>
/* Compute an exact row-span membership using modularly independent rows,
   then verify against every column. */
int main(int argc,char **argv) {
    FILE *f=fopen(argv[1],"r");
    long nr,nc;
    if(!f || fscanf(f,"%ld%ld",&nr,&nc)!=2) return 1;
    fmpz_mat_t Z,A,b,X;
    nmod_mat_t M;
    fmpz_mat_init(Z,nr,nc);
    nmod_mat_init(M,nr,nc,32003);
    long *rows=malloc(nr*sizeof(long)),*cols=malloc(nc*sizeof(long));
    flint_set_num_threads(6);
    for(long i=0;i<nr;i++){
        long z,j;
        if(fscanf(f,"%ld",&z)!=1) return 1;
        for(long k=0;k<z;k++){
            if(fscanf(f,"%ld",&j)!=1 || !fmpz_fread(f,fmpz_mat_entry(Z,i,j))) return 1;
            nmod_mat_set_entry(M,i,j,fmpz_fdiv_ui(fmpz_mat_entry(Z,i,j),32003));
        }
    }
    fclose(f);
    long r=_nmod_mat_rref(M,cols,rows);
    printf("independent rows: %ld of %ld; columns: %ld\n",r,nr,nc);fflush(stdout);
    fmpz_mat_init(A,r,r); fmpz_mat_init(b,r,1); fmpz_mat_init(X,r,1);
    for(long i=0;i<r;i++) {
        if(cols[i]==0) fmpz_one(fmpz_mat_entry(b,i,0));
        for(long j=0;j<r;j++) fmpz_set(fmpz_mat_entry(A,i,j),fmpz_mat_entry(Z,rows[j],cols[i]));
    }
    fmpz_t den,u;fmpz_init(den);fmpz_init(u);
    int ok=fmpz_mat_solve_dixon_den(X,den,A,b);
    if(!ok) { puts("singular minor"); return 1;}
    for(long i=0;i<nc;i++) {
        fmpz_zero(u);
        for(long j=0;j<r;j++) fmpz_addmul(u,fmpz_mat_entry(X,j,0),fmpz_mat_entry(Z,rows[j],i));
        if((i==0 && !fmpz_equal(u,den)) || (i!=0 && !fmpz_is_zero(u))) {printf("Verification failed at %ld\n",i);return 1;}
    }
    printf("exact certificate verified; denominator bits: %ld\n",fmpz_bits(den));return 0;
}
