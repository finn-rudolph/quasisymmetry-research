/* Taylor consistency of the unused real equation on a regular shooting arc.
   No symbolic elimination. Coefficients use ordinary powers of t=s/scale. */
#include <math.h>
#define N 18
typedef struct {long double f[N+1];} J;
static J cn(long double a){J z={{0}};z.f[0]=a;return z;}
static long double cv(J a,J b,int j){
    long double val=0;for(int i=0;i<=j;i++)val+=a.f[i]*b.f[j-i];return val;
}
static long double quotient(long double num,J den,J old,int j){
    for(int k=1;k<=j;k++)num-=den.f[k]*old.f[j-k];
    return num/den.f[0];
}
static J add(J a,J b){for(int j=0;j<=N;j++)a.f[j]+=b.f[j];return a;}
static J sub(J a,J b){for(int j=0;j<=N;j++)a.f[j]-=b.f[j];return a;}
static J sc(long double t,J a){for(int j=0;j<=N;j++)a.f[j]*=t;return a;}
static J mul(J a,J b){J c;for(int j=0;j<=N;j++)c.f[j]=cv(a,b,j);return c;}
static J der(J a,long double scale){
    for(int j=0;j<N;j++)a.f[j]=(j+1)*a.f[j+1]/scale;
    a.f[N]=0;return a;
}
/* v=(y0,xprime0,A0,a,d,g,c), gauge w0=1,m0=x0=0. */
void jets(int which,const double *v,double scale,double *out){
    long double y0=v[0],q0=v[1],a=v[3],d=v[4],g=v[5],c=v[6],dt=scale;
    J w=cn(1),m=cn(0),x=cn(0),y=cn(y0),S=cn(y0*(2*y0*y0+.25L-q0)),A=cn(v[2]);
    J R=cn(0),u=cn(0),xx=cn(0),yy=cn(0),q=cn(0),b=cn(0),rot=cn(0),lam=cn(0),
      source=cn(0),dy2=cn(0),dx=cn(0),dy=cn(0);
    for(int j=0;j<=N;j++){
        const long double fac=dt/(j+1);
        u.f[j]=quotient(j==0?1:0,w,u,j);
        xx.f[j]=cv(x,x,j);yy.f[j]=cv(y,y,j);R.f[j]=xx.f[j]+yy.f[j];
        q.f[j]=cv(m,m,j)+cv(u,u,j);
        b.f[j]=quotient(S.f[j]-cv(w,y,j)/2,R,b,j);rot.f[j]=b.f[j]-2*y.f[j];
        lam.f[j]=quotient(a*cv(w,m,j)/2,R,lam,j);
        dx.f[j]=cv(lam,x,j)-cv(rot,y,j)-w.f[j]/4;
        dy.f[j]=cv(lam,y,j)+cv(rot,x,j);dy2.f[j]=dy.f[j]+2*cv(x,y,j);
        source.f[j]=(j==0?c:0)-d*m.f[j]-g*q.f[j]/2+3*a*cv(m,dy2,j);
        if(j==N)break;
        w.f[j+1]=fac*2*cv(w,x,j);m.f[j+1]=fac*2*cv(u,y,j);
        x.f[j+1]=fac*dx.f[j];y.f[j+1]=fac*dy.f[j];S.f[j+1]=fac*A.f[j];
        A.f[j+1]=fac*(cv(w,source,j)-a*(3*dx.f[j]+(xx.f[j]-11*yy.f[j])/2));
    }
    J E=add(R,sc(.25L,w)),val;
    if(which==0){
        J dx2=sub(dx,sc(2,yy));
        J H=sub(add(sc(2,mul(E,E)),sc(1.L/16,mul(w,w))),add(mul(dx2,dx2),mul(dy2,dy2)));
        J u2=mul(u,u), V=sc(a,m);
        J B0=mul(u2,sub(H,sc(2,mul(y,S))));
        J B1=add(sc(2,mul(mul(x,u2),H)),sc(2,mul(mul(u2,sub(dy,sc(4,mul(x,y)))),S)));
        B1=add(B1,sub(sc(g/2,mul(m,q)),sc(3*c,m)));
        B1=add(B1,mul(mul(u,V),add(sub(sc(2,dx),sc(4,xx)),add(sc(2,yy),sc(6,E)))));
        B1=add(B1,sub(sc(a,mul(u2,sub(sc(2,dy),sc(6,mul(x,y))))),sc(25.L/8,V)));
        J F=add(add(sc(3,mul(V,V)),sc(1.5L*a*a,q)),sc(3*a,mul(u2,add(S,sc(2,mul(E,y))))));
        val=sub(add(der(der(B0,dt),dt),der(B1,dt)),F);
    }else{
        J H=sub(cn(2*(y0*y0+.25L)*(y0*y0+.25L)),mul(b,S));
        J T=sub(mul(u,H),mul(m,A));
        val=add(sub(mul(u,der(T,dt)),sc(2*c,m)),sc(d/2,q));
    }
    for(int j=0;j<=N-3;j++)out[j]=val.f[j];
}
