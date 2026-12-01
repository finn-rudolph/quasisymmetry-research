/* Regular-arc shooting, real residuals, and Taylor jets in arclength. */
#include <complex.h>
#include <math.h>
#include <stddef.h>
#include <string.h>

static int vf(const double *z,const double *par,double *v){
    const double w=z[0], m=z[1], x=z[2], y=z[3], s=z[4], A=z[5];
    const double a=par[0],d=par[1],g=par[2],c=par[3],R=x*x+y*y;
    if(!(w>1e-8 && w<1e6 && R>1e-13 && R<1e6 && fabs(A)<1e12))return 0;
    const double u=1/w,lam=w*a*m/(2*R),h=(s-w*y/2)/R-2*y;
    v[0]=2*x*w; v[1]=2*u*y;
    v[2]=lam*x-h*y-w/4; v[3]=lam*y+h*x;
    v[4]=A;
    v[5]=w*(c-d*m-g*(m*m+u*u)/2+3*a*m*(v[3]+2*x*y))
                      -a*(3*v[2]+(x*x-11*y*y)/2);
    return 1;
}
int rhs(const double *z,const double *p,double *v){return vf(z,p,v);}

/* Each independent arc has signed duration dt. Record at equal subintervals.
   The failure code is per arc; only completed arcs are used for verification. */
void flow(int n,int outn,int steps,double dt,const double *states,const double *p,
          double *out,int *ok){
    const double h=dt/(outn*steps);
    for(int i=0;i<n;i++){
        double z[6],t[6],v1[6],v2[6],v3[6],v4[6];
        memcpy(z,states+6*i,6*sizeof(double));
        ok[i]=1;
        for(int j=0;j<outn;j++){
            for(int k=0;k<steps && ok[i];k++){
                if(!vf(z,p,v1)){ok[i]=0;break;}
                for(int l=0;l<6;l++)t[l]=z[l]+h*v1[l]/2;
                if(!vf(t,p,v2)){ok[i]=0;break;}
                for(int l=0;l<6;l++)t[l]=z[l]+h*v2[l]/2;
                if(!vf(t,p,v3)){ok[i]=0;break;}
                for(int l=0;l<6;l++)t[l]=z[l]+h*v3[l];
                if(!vf(t,p,v4)){ok[i]=0;break;}
                for(int l=0;l<6;l++)z[l]+=h*(v1[l]+2*v2[l]+2*v3[l]+v4[l])/6;
                if(!vf(z,p,t)){ok[i]=0;break;}
            }
            memcpy(out+6*(i*outn+j),z,6*sizeof(double));
        }
    }
}

static double complex poly(double u,double m,double aF,double dFG,double dGG,
                 double aFFF, const double complex *P){
    const double complex p0=P[0],p1=P[1],p2=P[2],p3=P[3],p4=P[4];
    const double complex q0=conj(p0),q1=conj(p1),q2=conj(p2),q3=conj(p3);
    #include "poly.inc"
}
typedef struct { double v[5]; } jet;
static inline jet con(double t){jet a={{t,0,0,0,0}};return a;}
static inline jet add(jet a,jet b){for(int i=0;i<5;i++)a.v[i]+=b.v[i];return a;}
static inline jet sub(jet a,jet b){for(int i=0;i<5;i++)a.v[i]-=b.v[i];return a;}
static inline jet mul(jet a,jet b){
    jet c=con(0);for(int i=0;i<5;i++)for(int j=0;j<=i;j++)c.v[i]+=a.v[j]*b.v[i-j];
    return c;
}
static inline jet sc(double t,jet a){for(int i=0;i<5;i++)a.v[i]*=t;return a;}
static inline jet inv(jet a){
    jet c=con(1/a.v[0]);for(int i=1;i<5;i++){
        for(int j=1;j<=i;j++)c.v[i]-=a.v[j]*c.v[i-j]; c.v[i]/=a.v[0];
    }return c;
}
void defects(int n,const double *states,const double *p,double *out){
    for(int i=0;i<n;i++){
        const double *z=states+6*i;
        double a=p[0],d=p[1],g=p[2],c=p[3],complex_fac[]={1,1,2,6,24};
        jet w=con(z[0]),m=con(z[1]),x=con(z[2]),y=con(z[3]),S=con(z[4]),A=con(z[5]);
        for(int j=1;j<=4;j++){
            jet u=inv(w),xx=mul(x,x),yy=mul(y,y),R=add(xx,yy),iR=inv(R);
            jet lam=sc(a/2,mul(mul(w,m),iR)),h=sub(mul(sub(S,sc(.5,mul(w,y))),iR),sc(2,y));
            jet dx=sub(sub(mul(lam,x),mul(h,y)),sc(.25,w)),dy=add(mul(lam,y),mul(h,x));
            jet q=add(mul(m,m),mul(u,u));
            jet phi=mul(w,add(sub(sub(con(c),sc(d,m)),sc(g/2,q)),sc(3*a,mul(m,add(dy,sc(2,mul(x,y)))))));
            phi=sub(phi,sc(a,add(sc(3,dx),sc(.5,sub(xx,sc(11,yy))))));
            jet dw=sc(2,mul(x,w)),dm=sc(2,mul(u,y));
            w.v[j]=dw.v[j-1]/j; m.v[j]=dm.v[j-1]/j;
            x.v[j]=dx.v[j-1]/j; y.v[j]=dy.v[j-1]/j;
            S.v[j]=A.v[j-1]/j; A.v[j]=phi.v[j-1]/j;
        }
        double complex P[5];for(int j=0;j<5;j++)P[j]=complex_fac[j]*(x.v[j]+I*y.v[j]);
        double complex val=poly(1/z[0],z[1],a,d,g,0,P);
        const double u=1/z[0],R=z[2]*z[2]+z[3]*z[3],E=R+z[0]/4;
        const double b=(z[4]-z[0]*z[3]/2)/R,H=2*E*E-b*z[4],q=z[1]*z[1]+u*u;
        /* K uses constant E only (a=0). */
        out[4*i]=creal(val);out[4*i+1]=cimag(val);
        out[4*i+2]=-2*u*u*(z[2]*H+(b*R+E*z[3])*z[5]/R)-u*z[1]*A.v[1]-2*c*z[1]+d*q/2;
        out[4*i+3]=E;
    }
}
