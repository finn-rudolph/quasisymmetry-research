// Independent action integration. The caller checks topology separately.
// Uniform line data in grid units 0 ... n on [-pi,pi]. Eighth-order interpolation.
#include <math.h>
#include <stdlib.h>
static inline double interp(const double *row, double x){
    int i = (int)x;
    double a = x-i;
    // Pairs about i+1/2. Lagrange basis on eight consecutive integers.
    double s = 0, p = 1;
    static const double d[8]={-1./5040,1./720,-1./240,1./144,-1./144,1./240,-1./720,1./5040};
    for(int j=0;j<8;++j) {
        double h = (a+3-j);
        s = h*s + p*d[j]*row[i-3+j];
        p *= h;
    }
    return s;
}

static inline double end(const double *row, int n, int edge, double y) {
    int inside=n/2;
    while (abs(inside-edge)>1) {
        int mid=(inside+edge)/2;
        if(row[mid]<y) inside=mid;
        else edge=mid;
    }
    if(inside<5 || inside>n-5) return NAN;
    double a=inside,b=edge;
    for (int k=0;k<38;k++){
        double mid=.5*(a+b);
        if(interp(row,mid)<y) a=mid;
        else b=mid;
    }
    return .5*(a+b);
}

int integral(int n, int nu, int ny, int nb, const double *data, const double *y,
             const double *x, const double *weights, double *J, double *T){
    for(int l=0;l<nu;l++){
        const double *row=data+l*(n+1);
        for(int i=0;i<ny;i++){
            if(row[0]<=y[i] || row[n]<=y[i] || row[n/2]>=y[i]) return 1;
            double a=end(row,n,0,y[i]), b=end(row,n,n,y[i]);
            if(!(a<b)) return 2;
            double act=0, tau=0;
            for(int h=0;h<nb;h++){
                double f=interp(row,a+(b-a)*x[h]);
                if(!(f>0 && f<y[i])) return 3;
                double speed=sqrt((y[i]-f)/y[i]);
                act+=weights[h]*speed/f;
                tau+=weights[h]/(speed*f);
            }
            J[l*ny+i]=act*(b-a)*2*M_PI/n;
            T[l*ny+i]=tau*(b-a)*2*M_PI/n;
        }
    }
    return 0;
}
