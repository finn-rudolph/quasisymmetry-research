/* Independent bounce evaluation on a supplied grid for one field period.
   Samples are B/B00-1 and K B/B00 on lines of fixed helical phase origin.
   Grid abscissa q=0..ng corresponds to t=-pi..pi.  Endpoints of the
   pitch band are strictly inside one well, checked before entering here. */
#include <math.h>
#include <float.h>

enum { NW = 12 };
/* Lagrange weights on the centered twelve-point stencil. */
static inline void interp(const double *b, const double *kb, double q,
                          double *f, double *g) {
    const int j=(int)floor(q)-5;
    const double x=q-j;
    const double inv[NW]={
        -1./39916800,1./3628800,-1./725760,1./241920,-1./120960,1./86400,
        -1./86400,1./120960,-1./241920,1./725760,-1./3628800,1./39916800
    };
    double left[NW], prod=1.0;
    for (int i=0;i<NW;i++) { left[i]=prod; prod*=x-i; }
    prod=1.;
    double s=0.,k=0.;
    for (int i=NW-1;i>=0;i--) {
        double w=left[i]*inv[i]*prod;
        s+=w*b[j+i];
        if (kb) k+=w*kb[j+i];
        prod*=x-i;
    }
    *f=s; *g=k;
}

static inline double root(const double *b, int ng, double y, int sign) {
    int i=sign>0?ng/2:0, j=i+ng/2;
    if (sign*(b[i]-y)>=0 || sign*(b[j]-y)<=0) return -1.;
    while (j-i>1) {
        int m=(i+j)/2;
        if (sign*(b[m]-y)>0) j=m;
        else i=m;
    }
    if (i<6 || j>ng-6) return -1.;
    double lo=i,hi=j;
    for (int step=0;step<49;step++) {
        double h=.5*(lo+hi),v,k;
        interp(b,0,h,&v,&k);
        if (sign*(v-y)>0) hi=h;
        else lo=h;
    }
    return .5*(lo+hi);
}

/* Outputs: action, time, signed drive integral, integrated square,
   minimum squared parallel speed fraction over quadrature nodes.
   Return a nonzero count if a trajectory or branch was unresolved. */
int bounce(int count, int ng, int np, int nquad, const double *b, const double *kb,
           const double *pitch, const double *ct, const double *st, double *out) {
    const double pi=acos(-1.);
    const double factor=(2*pi/ng)*(pi/nquad);
    int errors=0;
    #pragma omp parallel for reduction(+:errors) schedule(static)
    for (int h=0;h<count;h++) {
        const double *v=b+h*(ng+1), *k=kb+h*(ng+1);
        for (int l=0;l<np;l++) {
            const double y=pitch[l];
            const double x0=root(v,ng,y,-1),x1=root(v,ng,y,1);
            const double amp=(x1-x0)/2,mid=(x1+x0)/2;
            if (x0<=0 || x1<=x0 || x1>=ng) { errors++; continue; }
            double J=0,T=0,C=0,S=0,guard=DBL_MAX;
            for (int j=0;j<nquad;j++) {
                double B,D;
                interp(v,k,mid-amp*ct[j],&B,&D);
                double r2=(y-B)/(1.+y);
                if (!(r2>0. && 1+B>0.)) { errors++; break; }
                double r=sqrt(r2);
                double wt=st[j]/((1.+B)*r);
                double U=.5*(1.+r2)*D/(1.+B);
                J+=wt*r2;
                T+=wt;
                C+=wt*U;
                S+=wt*U*U;
                if (r2<guard) guard=r2;
            }
            double *z=out+5*(h*np+l);
            z[0]=J*amp*factor; z[1]=T*amp*factor;
            z[2]=C*amp*factor; z[3]=S*amp*factor;
            z[4]=guard;
        }
    }
    return errors;
}

