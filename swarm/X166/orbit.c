/* Guiding-center system of orbit.md on a radial polynomial and periodic
 * quintic B-splines, differentiated consistently. compile -DNR=...
 */
#include <math.h>

#ifndef NR
#define NR 7
#endif

typedef struct {
    int nt, nu, period;
    double lo, hi, x0, ix, thetaunit, phiunit, eta;
    const double *coeff, *w, *flux;
} Model;

typedef struct {
    double y, h, start, startF;
} Particle;

typedef struct {
    double B, Bt, Bp, Bs, w, F;
} Field;

/* Centered cardinal quintic and derivative, span i-2 ... i+3. */
static inline void bs(double x, double *v, double *d) {
    for (int j=0;j<2;j++) {
        double a=j?1.-x:x,b=a+1.,c=b+1.;
        double A=(a*a)*(a*a),B=(b*b)*(b*b),C=(c*c)*(c*c);
        double s=(j?-1.:1.)/24.;
        d[j?0:5]=s*A;
        d[j?1:4]=s*(B-6*A);
        d[j?2:3]=s*(C-6*B+15*A);
        A*=a; B*=b; C*=c;
        v[j?0:5]=A/120.;
        v[j?1:4]=(B-6*A)/120.;
        v[j?2:3]=(C-6*B+15*A)/120.;
    }
}

static inline int lookup(const Model *m, double s, double t, double u, Field *f) {
    if (!(s>=m->lo && s<=m->hi && fabs(t)<10. && fabs(u)<1.e5)) return 1;
    double r=sqrt(s), x=(r-m->x0)*m->ix;
    double a=t*m->thetaunit,b=u*m->phiunit;
    int i=(int)floor(a), j=(int)floor(b);
    double p[6],dp[6],q[6],dq[6];
    bs(a-i,p,dp); bs(b-j,q,dq);
    i=(i%m->nt+m->nt)%m->nt; j=(j%m->nu+m->nu)%m->nu;
    double B[NR]={0},Bt[NR]={0},Bu[NR]={0};
    for (int tix=0;tix<6;tix++) {
        const double *row=m->coeff+((i+tix)*(m->nu+5)+j)*NR;
        double v[NR]={0}, dv[NR]={0};
        for (int uix=0;uix<6;uix++) {
            const double *c=row+uix*NR;
            for (int k=0;k<NR;k++) {
                v[k]+=q[uix]*c[k];
                dv[k]+=dq[uix]*c[k];
            }
        }
        for (int k=0;k<NR;k++) {
            B[k]+=p[tix]*v[k];
            Bt[k]+=dp[tix]*v[k];
            Bu[k]+=p[tix]*dv[k];
        }
    }
    double z=0.,zt=0.,zu=0.,zx=0.,w=0.,F=m->flux[NR+1]*x+m->flux[NR];
    for (int k=NR-1;k>=0;k--) {
        zx=zx*x+z;
        z=z*x+B[k]; zt=zt*x+Bt[k]; zu=zu*x+Bu[k];
        w=w*x+m->w[k];
        F=F*x+m->flux[k];
    }
    f->B=z;
    f->Bt=m->thetaunit*zt;
    f->Bp=(m->period*m->phiunit)*zu;
    f->Bs=zx*m->ix/(2*r);
    f->w=w;
    f->F=F;
    return !(z>.1 && z<5.);
}

static inline int rhs(const Model *m, const Particle *p, const double *x, double *y, Field *f) {
    if (lookup(m,x[0],x[1],x[2],f)) return 1;
    double xi=x[3],a=m->eta*(xi*xi/f->B+.5/p->y),vel=xi*f->B;
    y[0]=-a*f->Bt;
    y[1]=f->w*vel+a*f->Bs;
    y[2]=m->period*vel;
    y[3]=-.5*(f->B/p->y)*(f->w*f->Bt+f->Bp);
    y[4]=-a*f->Bp;
    return 0;
}

static inline double herm(double x,double y,double u,double v,double z) {
    return x+z*(u+z*(3*(y-x)-2*u-v+z*(2*(x-y)+u+v)));
}

static int solve(const Model *m, int count, int maxstep, const double *init,
                 double *tips, double *checks) {
    /* init: s, u0 (period-scaled), y, dt, w */
    double s=init[0], u=init[1], y=init[2], h=init[3], w=init[4];
    Field f;
    double l=-acos(-1.),r=0.,z=0.;
    for (int step=0;step<55;step++) {
        z=.5*(l+r);
        if (lookup(m,s,z,u+m->period*z/w,&f)) return 1;
        if (f.B>y) l=z; else r=z;
    }
    if (fabs(f.B-y)>1.e-12 || fabs(f.w-w)>1.e-12) return 2;
    double x[5]={s,z,u+m->period*z/w,0.,0.};
    double k1[5],k2[5],k3[5],k4[5],trial[5],xn[5];
    Particle particle={y,h,s,f.F};
    if (rhs(m,&particle,x,k1,&f)) return 3;
    if (!(k1[3]*w>0.)) return 4;
    int n=0;
    double emin=0.,pmax=0.,smin=s,smax=s,tmax=0.,qmax=0.;
    for (int it=0;it<maxstep;it++) {
        for (int j=0;j<5;j++) trial[j]=x[j]+.5*h*k1[j];
        if (rhs(m,&particle,trial,k2,&f)) return 5;
        for (int j=0;j<5;j++) trial[j]=x[j]+.5*h*k2[j];
        if (rhs(m,&particle,trial,k3,&f)) return 6;
        for (int j=0;j<5;j++) trial[j]=x[j]+h*k3[j];
        if (rhs(m,&particle,trial,k4,&f)) return 7;
        for (int j=0;j<5;j++) xn[j]=x[j]+(h/6.)*(k1[j]+2*(k2[j]+k3[j])+k4[j]);
        if (rhs(m,&particle,xn,k2,&f)) return 8;
        double e=fabs(xn[3]*xn[3]+f.B/y-1.);
        double err=fabs(m->eta*xn[3]/f.B-(f.F-particle.startF)-xn[4]);
        if (e>emin) emin=e;
        if (err>pmax) pmax=err;
        if (xn[0]<smin) smin=xn[0];
        if (xn[0]>smax) smax=xn[0];
        if (fabs(xn[1])>tmax) tmax=fabs(xn[1]);
        if (it>0 && (x[3]>0.)!=(xn[3]>0.)) {
            /* Find the mirror in a cubic dense reconstruction. */
            double a=0.,b=1.;
            for (int j=0;j<35;j++) {
                double z=.5*(a+b);
                if ((herm(x[3],xn[3],h*k1[3],h*k2[3],z)>0.)==(x[3]>0.)) a=z;
                else b=z;
            }
            double *out=tips+5*n;
            double c=.5*(a+b);
            out[0]=(it+c)*h;
            out[1]=herm(x[0],xn[0],h*k1[0],h*k2[0],c);
            out[2]=herm(x[4],xn[4],h*k1[4],h*k2[4],c);
            out[3]=herm(x[2],xn[2],h*k1[2],h*k2[2],c);
            out[4]=herm(x[1],xn[1],h*k1[1],h*k2[1],c);
            if (lookup(m,out[1],out[4],out[3],&f)) return 9;
            double q=fabs((f.F-particle.startF)+out[2]);
            if (q>qmax) qmax=q;
            n++;
            if (n==count) {
                checks[0]=emin; checks[1]=pmax; checks[2]=smin;
                checks[3]=smax; checks[4]=tmax; checks[5]=qmax; checks[6]=it+1;
                return 0;
            }
        }
        for (int j=0;j<5;j++) { x[j]=xn[j]; k1[j]=k2[j]; }
    }
    return 10;
}

static inline Model input(int nt, int nu, int P, const double *params, const double *coeff,
                          const double *w, const double *F) {
    double tau=2*acos(-1.);
    Model m={nt,nu,P,params[0],params[1],params[2],params[3],nt/tau,nu/tau,params[4],coeff,w,F};
    return m;
}

int track(int nt, int nu, int P, const double *params, const double *coeff, const double *w,
    const double *F, int count, int maxstep, int n, const double *init, double *out,
    double *check) {
    Model m=input(nt,nu,P,params,coeff,w,F);
    int errors=0;
    #pragma omp parallel for reduction(+:errors) schedule(dynamic,4)
    for (int i=0; i<n; i++) {
        int fail=solve(&m,count,maxstep,init+5*i,out+5*count*i,check+8*i);
        if (fail) errors++;
        check[8*i+7]=fail;
    }
    return errors;
}

int values(int nt, int nu, int P, const double *params, const double *coeff, const double *w,
    const double *F, int n, const double *points, double *out) {
    Model m=input(nt,nu,P,params,coeff,w,F);
    int errors=0;
    for (int i=0;i<n;i++) {
        Field f;
        if (lookup(&m,points[3*i],points[3*i+1],points[3*i+2],&f)) {
            errors++; continue;
        }
        double *row=out+i*6;
        row[0]=f.B; row[1]=f.Bt; row[2]=f.Bp; row[3]=f.Bs; row[4]=f.w; row[5]=f.F;
    }
    return errors;
}
