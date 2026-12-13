/* Quadrature for the same action as bounce.c with independent pitches
 * per label and a second derivative channel at fixed Clebsch label.
 * The caller supplies the strength, angular and radial drives on a grid.
 */
#include "bounce.c"

/* Same weights as interp() in bounce.c. Evaluate all three channels
 * with the same work for the Lagrange weights. */
static inline void three(const double *b,const double *kb,const double *sb,
                         double q,double *B,double *D,double *S) {
    const int j=(int)floor(q)-5;
    const double x=q-j;
    const double inv[NW]={
        -1./39916800,1./3628800,-1./725760,1./241920,-1./120960,1./86400,
        -1./86400,1./120960,-1./241920,1./725760,-1./3628800,1./39916800
    };
    double left[NW],prod=1.;
    for (int i=0;i<NW;i++) { left[i]=prod; prod*=x-i; }
    double r=0.,d=0.,s=0.;
    prod=1.;
    for (int i=NW-1;i>=0;i--) {
        const double w=left[i]*inv[i]*prod;
        r+=w*b[j+i]; d+=w*kb[j+i]; s+=w*sb[j+i];
        prod*=x-i;
    }
    *B=r; *D=d; *S=s;
}

/* Output J, T, integral of Kb, negative integral of fixed-alpha B_s.
   See precession.md. Input arrays have contiguous rows (one per label).
   If only J is needed, the other channels are still evaluated. */
int two_drives(int count, int ng, int np, int nb, const double *b,
    const double *kb, const double *sb, const double *pitch,
    const double *ct, const double *st, double *out) {
    const double pi=acos(-1.);
    const double factor=(2*pi/ng)*(pi/nb);
    int errors=0;
    #pragma omp parallel for reduction(+:errors) schedule(static)
    for (int h=0;h<count;h++) {
        const double *v=b+h*(ng+1), *k=kb+h*(ng+1), *s=sb+h*(ng+1);
        for (int l=0;l<np;l++) {
            const double y=pitch[h*np+l];
            const double x0=root(v,ng,y,-1), x1=root(v,ng,y,1);
            if (x0<=0 || x1<=x0 || x1>=ng) { errors++; continue; }
            const double amp=(x1-x0)/2, mid=(x1+x0)/2;
            double J=0,T=0,C=0,Z=0;
            for (int j=0;j<nb;j++) {
                double B,D,S;
                const double ix=mid-amp*ct[j];
                three(v,k,s,ix,&B,&D,&S);
                const double r2=(y-B)/(1.+y);
                if (!(r2>0. && 1+B>0.)) { errors++; break; }
                const double wt=st[j]/((1.+B)*sqrt(r2));
                const double p=wt*.5*(1.+r2)/(1.+B);
                J+=wt*r2;
                T+=wt;
                C+=p*D;
                Z-=p*S;
            }
            double *z=out+4*(h*np+l);
            z[0]=J*amp*factor; z[1]=T*amp*factor;
            z[2]=C*amp*factor; z[3]=Z*amp*factor;
        }
    }
    return errors;
}
