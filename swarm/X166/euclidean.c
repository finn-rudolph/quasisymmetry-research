/* Physical-space vacuum guiding centers. The torus solve enters only
   before launch and after the output is returned to the caller. */
#include <math.h>

enum { ORBIT, SECTION, LONGITUDE };

typedef struct {
    const double *x,*y,*z,*c,*rk;
    int ns,lines;
    double G,scale,kappa,period;
} Vacuum;

typedef struct {double y,h; int count,max;} Launch;
typedef struct {double phi,b,db;} Field;

static inline int evaluate(const Vacuum *v,const Launch *t,const double *a,int mode,
                           double *d,Field *field) {
    const double R=a[0],phi=a[1],Z=a[2],u=a[3];
    if (!(R>.05 && R<100. && fabs(phi)<1.e3 && fabs(Z)<100. && fabs(u)<1.2)) return 1;
    double c=cos(phi),s=sin(phi),X=R*c,Y=R*s;
    double U=0.,bx=0.,by=0.,bz=0.,xx=0.,xy=0.,xz=0.,yy=0.,yz=0.,zz=0.;
    const double *px=v->x,*py=v->y,*pz=v->z,*ch=v->c;
    if (mode!=ORBIT) {
        /* A field-line step needs no Hessian. */
        #pragma omp simd reduction(+:bx,by,bz)
        for (int i=0;i<v->ns;i++) {
            double x=X-px[i],y=Y-py[i],z=Z-pz[i];
            double inv=1./sqrt(x*x+y*y+z*z),g=ch[i]*inv*(inv*inv);
            bx-=g*x; by-=g*y; bz-=g*z;
        }
    } else {
        #pragma omp simd reduction(+:U,bx,by,bz,xx,xy,xz,yy,yz,zz)
        for (int i=0;i<v->ns;i++) {
            double x=X-px[i],y=Y-py[i],z=Z-pz[i];
            double inv=1./sqrt(x*x+y*y+z*z),r2=inv*inv;
            double f=ch[i]*inv,g=f*r2,h=3*g*r2;
            U+=f; bx-=g*x; by-=g*y; bz-=g*z;
            xx+=h*x*x-g; yy+=h*y*y-g; zz+=h*z*z-g;
            xy+=h*x*y; xz+=h*x*z; yz+=h*y*z;
        }
    }
    double G=v->G,Gp=G/R;
    bx-=s*Gp; by+=c*Gp;
    double b2=bx*bx+by*by+bz*bz;
    if (!(b2>1.e-8 && b2<1.e4 && c*by-s*bx>.05)) return 1;
    if (mode!=ORBIT) {
        double f=(mode==SECTION)?R/(c*by-s*bx):G/b2;
        d[0]=f*(c*bx+s*by);
        d[1]=(mode==SECTION)?1.:f*(c*by-s*bx)/R;
        d[2]=f*bz; d[3]=0.;
        return 0;
    }
    double K=Gp/R;
    xx+=2*c*s*K; xy+=(s*s-c*c)*K; yy-=2*c*s*K;
    double b=sqrt(b2),hx=bx/b,hy=by/b,hz=bz/b;
    double gx=xx*hx+xy*hy+xz*hz,gy=xy*hx+yy*hy+yz*hz,gz=xz*hx+yz*hy+zz*hz;
    double drift=v->kappa*(u*u+.5*b/(t->y*v->scale))/b2;
    double speed=G/v->scale;
    double vx=speed*(u*hx+drift*(hy*gz-hz*gy));
    double vy=speed*(u*hy+drift*(hz*gx-hx*gz));
    double vz=speed*(u*hz+drift*(hx*gy-hy*gx));
    double db=gx*hx+gy*hy+gz*hz;
    d[0]=c*vx+s*vy; d[1]=(c*vy-s*vx)/R; d[2]=vz;
    d[3]=-.5*speed*db/(t->y*v->scale);
    if (field) {
        field->phi=phi+U/G; field->b=b;
        field->db=db*G/b;
    }
    return 0;
}

/* The 12-stage DOP853 tableau is passed by the caller, with b as row 13.
   Input and output may alias. */
static inline int advance(const Vacuum *v,const Launch *t,const double *x,int mode,
                          double step,double *y) {
    double k[12][4],z[4];
    for (int i=0;i<=12;i++) {
        double inc[4]={0.,0.,0.,0.};
        const double *row=v->rk+i*12;
        for (int j=0;j<i;j++) {
            double coeff=row[j];
            for (int a=0;a<4;a++) inc[a]+=coeff*k[j][a];
        }
        for (int a=0;a<4;a++) z[a]=x[a]+step*inc[a];
        if (i<12 && evaluate(v,t,z,mode,k[i],0)) return 1;
    }
    for (int j=0;j<4;j++) y[j]=z[j];
    return 0;
}

static int follow(const Vacuum *v,const Launch *t,const double *x,int mode,
                  double delta,double *y) {
    int n=1+(int)(fabs(delta)*v->lines/v->period);
    if (n<1 || n>5000) return 1;
    for (int j=0;j<4;j++) y[j]=x[j];
    for (int i=0;i<n;i++) if (advance(v,t,y,mode,delta/n,y)) return 1;
    return 0;
}

static int solve(const Vacuum *v,int turns,int steps,const double *q,double *out,double *test) {
    /* R, Z on the geometric section, potential longitude estimate, y, dt, w */
    Launch start={q[3],q[4],turns*2,steps};
    const Launch *t=&start;
    double x[4]={q[0],0.,q[1],0.},d[4],y[4],z[4],section[4];
    Field f;
    if (evaluate(v,t,x,ORBIT,d,&f)) return 1;
    if (follow(v,t,x,LONGITUDE,q[2]-f.phi,x)) return 2;
    for (int j=0;j<6;j++) {
        if (evaluate(v,t,x,ORBIT,d,&f)) return 3;
        double e=f.b/(v->scale*t->y)-1.;
        if (!j) {
            test[0]=fabs(e);
            test[1]=fabs(f.phi-q[2]);
        }
        if (fabs(e)<2.e-14) break;
        if (!(fabs(f.db)>1.e-10)) return 4;
        double h=(t->y*v->scale-f.b)/f.db;
        if (fabs(h)>1.e-4 || advance(v,t,x,LONGITUDE,h,x)) return 5;
    }
    if (!(fabs(f.b/(v->scale*t->y)-1.)<3.e-13 && d[3]*q[5]>0.)) return 6;
    test[2]=fabs(f.phi-q[2]);
    double err=0.,energy=0.,tighter=0.;
    int event=0;
    for (int i=0;i<t->max;i++) {
        if (advance(v,t,x,ORBIT,t->h,y)) return 7;
        if (evaluate(v,t,y,ORBIT,d,&f)) return 8;
        double e=fabs(y[3]*y[3]+f.b/(v->scale*t->y)-1.);
        if (!(e<1.e-4)) return 9;
        energy=fmax(energy,e);
        if (i && (x[3]>0.)!=(y[3]>0.)) {
            double a=x[3]/(x[3]-y[3]);
            if (!((event%2==0?1.:-1.)*x[3]*q[5]>0.)) return 10;
            for (int j=0;j<7;j++) {
                if (!(a>=0. && a<=1.)) return 11;
                if (advance(v,t,x,ORBIT,t->h*a,z)) return 12;
                if (evaluate(v,t,z,ORBIT,d,&f)) return 13;
                if (fabs(z[3])<5.e-14) break;
                if (fabs(d[3])<1.e-10) return 14;
                a-=z[3]/(d[3]*t->h);
            }
            if (!(fabs(z[3])<1.e-12)) return 15;
            err=fmax(err,fabs(z[3]));
            tighter=fmax(tighter,fabs(f.b/(v->scale*t->y)-1.));
            double near=round(z[1]/v->period)*v->period;
            double *b=out+8*event;
            b[0]=(i+a)*t->h; b[1]=f.phi; b[2]=near;
            if (follow(v,t,z,SECTION,near-z[1],section)) return 16;
            b[3]=section[0]; b[4]=section[2];
            if (event==0 || event==1 || event==t->count-1) {
                double other=near+((z[1]>near)?1.:-1.)*v->period;
                if (follow(v,t,z,SECTION,other-z[1],section)) return 17;
                b[5]=other; b[6]=section[0]; b[7]=section[2];
            } else b[5]=b[6]=b[7]=0.;
            if (++event==t->count) {
                test[3]=energy; test[4]=tighter; test[5]=err; test[6]=i+1;
                return 0;
            }
        }
        for (int j=0;j<4;j++) x[j]=y[j];
    }
    return 18;
}


int simulate(int ns,int n,int turns,int steps,int lines,double G,double scale,double kappa,
             double period,const double *sources,const double *rk,const double *q,
             double *out,double *test) {
    Vacuum v={sources,sources+ns,sources+2*ns,sources+3*ns,rk,ns,lines,G,scale,kappa,period};
    int failed=0;
    #pragma omp parallel for schedule(dynamic,1) reduction(+:failed)
    for (int i=0;i<n;i++) {
        int err=solve(&v,turns,steps,q+6*i,out+16*turns*i,test+8*i);
        test[8*i+7]=err;
        if (err) failed++;
    }
    return failed;
}
