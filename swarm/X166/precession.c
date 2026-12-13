/* Quadrature for the same action as bounce.c with independent pitches
 * per label and a second derivative channel at fixed Clebsch label.
 * The caller supplies the strength, angular and radial drives on a grid.
 */
#include "bounce.c"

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
                double B,D,S,zero;
                const double ix=mid-amp*ct[j];
                interp(v,k,ix,&B,&D);
                interp(s,0,ix,&S,&zero);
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
