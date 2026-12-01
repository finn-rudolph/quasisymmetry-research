/* Ordinary Case B cusp. Launch a Taylor series for p/s and S/s, then shoot to a
   curvature minimum in either time direction. Uses the same regular vector field. */
#include "flow.c"
#define CJ 16
typedef long double cuspjet[CJ+1];
static long double at(const cuspjet a,const cuspjet b,int n){
    long double z=0;for(int j=0;j<=n;j++)z+=a[j]*b[n-j];return z;
}
static long double evaluate(const cuspjet a,long double s){
    long double v=0;for(int j=CJ;j>=0;j--)v=v*s+a[j];return v;
}
static void cuspseries(double H,double phi,double d,double g,double s,double *z,double *K){
    const long double h=H,Det0=1+h*h;
    cuspjet X={-h*h/Det0},Y={-h/Det0},Q={-h/Det0},A={-h/Det0},w={4},m={0},u={.25L};
    cuspjet R={h*h/Det0},beta={1/h},force={phi/4};
    for(int n=1;n<=CJ;n++){
        w[n]=2*at(X,w,n-2)/n;
        m[n]=2*at(Y,u,n-2)/n;
        u[n]=-at(w,u,n)/w[0];
        A[n]=at(w,force,n-1)/n;
        Q[n]=A[n]/(n+1);
        force[n]=-d*m[n]-g*(at(m,m,n)+at(u,u,n))/2;
        /* X[n],Y[n] are still zero. Form the inhomogeneous coefficients. */
        R[n]=at(X,X,n)+at(Y,Y,n);
        beta[n]=(Q[n]-at(w,Y,n)/2-at(R,beta,n))/R[0];
        long double rx=-at(beta,Y,n)+2*at(Y,Y,n-2)-w[n]/4;
        long double ry= at(beta,X,n)-2*at(X,Y,n-2);
        long double m00=n+1+2*Y[0]/h, m01=1/h-2*Y[0];
        long double m10=-1/h-2*X[0]/h, m11=n+1+2*X[0];
        long double det=(long double)n*n-1+1/(h*h);
        X[n]=(rx*m11-m01*ry)/det;
        Y[n]=(m00*ry-m10*rx)/det;
        R[n]+=2*(X[0]*X[n]+Y[0]*Y[n]);
        beta[n]+=2*X[n]/h-2*Y[n];
    }
    if(z){
        z[0]=evaluate(w,s);z[1]=evaluate(m,s);z[2]=s*evaluate(X,s);
        z[3]=s*evaluate(Y,s);z[4]=s*evaluate(Q,s);z[5]=evaluate(A,s);
    }
    if(K){
        cuspjet energyH={0},T={0},Tp={0};
        const long double c=phi/4+g/32;
        for(int n=0;n<=CJ;n++){
            energyH[n]=2*(n==0)-at(beta,Q,n);
            T[n]=at(u,energyH,n)-at(m,A,n);
            if(n)Tp[n-1]=n*T[n];
        }
        for(int n=0;n<CJ;n++)
            K[n]=at(u,Tp,n)-2*c*m[n]+d*(at(m,m,n)+at(u,u,n))/2;
    }
}
void cuspstart(double H,double phi,double d,double g,double s,double *z){
    cuspseries(H,phi,d,g,s,z,NULL);
}
void cuspmoment(double H,double phi,double d,double g,double *K){
    cuspseries(H,phi,d,g,0,NULL,K);
}
static int rk(const double *z,const double *p,double h,double *out){
    double t[6],a[6],b[6],c[6],d[6];
    if(!vf(z,p,a))return 0;
    for(int j=0;j<6;j++)t[j]=z[j]+h*a[j]/2;
    if(!vf(t,p,b))return 0;
    for(int j=0;j<6;j++)t[j]=z[j]+h*b[j]/2;
    if(!vf(t,p,c))return 0;
    for(int j=0;j<6;j++)t[j]=z[j]+h*c[j];
    if(!vf(t,p,d))return 0;
    for(int j=0;j<6;j++)out[j]=z[j]+h*(a[j]+2*b[j]+2*c[j]+d[j])/6;
    return 1;
}
/* Return code 1=event (or requested time with count=0); 0=failed/timed out. */
int cuspflow(const double *v,int side,double horizon,double maxstep,int count,double *out){
    const double h=v[0],phi=v[1],d=v[2],g=v[3];
    const double p[]={0,d,g,phi/4+g/32};
    double dt=fmin(.014,.025*fabs(h)/(1+fabs(phi)+sqrt(fabs(d)+fabs(g))));
    const double jet_scale=1+fabs(phi)*(1+h*h)+fabs(d)+fabs(g);
    dt=fmin(dt,.018/jet_scale);
    double t=fmin(dt,horizon),z[6],next[6];
    cuspstart(h,phi,d,g,side*t,z);
    int events=0,iter=0;
    while(t<horizon && iter++<80000){
        double R=z[2]*z[2]+z[3]*z[3];
        if(!(R>1e-13 && R<1.001 && z[0]>1e-8))break;
        double freq=fabs((z[4]-z[0]*z[3]/2)/R-2*z[3]);
        double step=fmin(fmin(maxstep,.09/(1+freq)),fmin(t*.12,horizon-t));
        if(step<2e-14)break;
        if(!rk(z,p,side*step,next))break;
        if(count && side*z[2]<0 && side*next[2]>=0 && ++events==count){
            double lo=0,hi=step,mid=0;
            for(int b=0;b<39;b++){
                mid=(lo+hi)/2;rk(z,p,side*mid,next);
                if(side*next[2]>=0)hi=mid;else lo=mid;
            }
            out[0]=t+mid;memcpy(out+1,next,6*sizeof(double));
            return 1;
        }
        memcpy(z,next,6*sizeof(double));t+=step;
    }
    out[0]=t;memcpy(out+1,z,6*sizeof(double));
    return !count && t>=horizon;
}
