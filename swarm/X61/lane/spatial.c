#include "flow.c"
static int extended(const double *Y,const double *p,double *dY) {
    if(!vf(Y,p,dY))return 0;
    const double k=sqrt(Y[0]),tau=Y[3];
    /* Rows T,N,B in the initial Cartesian basis, followed by position. */
    for(int j=0;j<3;j++){
        dY[6+j]=k*Y[9+j];dY[9+j]=-k*Y[6+j]+tau*Y[12+j];
        dY[12+j]=-tau*Y[9+j];dY[15+j]=Y[6+j];
    }
    return 1;
}
int frhs(const double *Y,const double *p,double *dY){return extended(Y,p,dY);}
int frameflow(const double *z,const double *p,double time,int steps,double *Y){
    double t[18],k1[18],k2[18],k3[18],k4[18];
    const double h=time/steps;
    memset(Y,0,18*sizeof(double));memcpy(Y,z,6*sizeof(double));
    Y[6]=Y[10]=Y[14]=1.;
    for(int i=0;i<steps;i++){
        if(!extended(Y,p,k1))return 0;
        for(int j=0;j<18;j++)t[j]=Y[j]+h*k1[j]/2;
        if(!extended(t,p,k2))return 0;
        for(int j=0;j<18;j++)t[j]=Y[j]+h*k2[j]/2;
        if(!extended(t,p,k3))return 0;
        for(int j=0;j<18;j++)t[j]=Y[j]+h*k3[j];
        if(!extended(t,p,k4))return 0;
        for(int j=0;j<18;j++)Y[j]+=h*(k1[j]+2*k2[j]+2*k3[j]+k4[j])/6;
    }
    return 1;
}
void batchframe(int n,const double *z,const double *p,double time,int steps,double *G,int *oks){
    for(int i=0;i<n;i++){
        double Y[18];double *M=G+16*i;
        oks[i]=frameflow(z+6*i,p,time,steps,Y);
        memset(M,0,16*sizeof(double));M[15]=1.;
        if(!oks[i]){M[0]=M[5]=M[10]=1.;continue;}
        for(int j=0;j<3;j++){
            for(int k=0;k<3;k++)M[4*j+k]=Y[6+3*k+j];
            M[4*j+3]=Y[15+j];
        }
    }
}
