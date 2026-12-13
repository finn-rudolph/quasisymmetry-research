/* Evaluate the archived stellarator-symmetric harmonic source fields.
   The output contains Phi-G*phi, the orthonormal cylindrical components
   of B, and the R,Z derivatives of those components at fixed phi. */
#include <math.h>

void evaluate(int count, int ns, double phi, double G,
              const double *R, const double *Z, const double *src,
              const double *weight, double *out) {
    const double c = cos(phi), s = sin(phi);
    double Rs[ns], negPs[ns], Zs[ns];
    for (int j=0; j<ns; j++) {
        Rs[j]= c*src[3*j] + s*src[3*j+1];
        negPs[j]= s*src[3*j] - c*src[3*j+1];
        Zs[j]=src[3*j+2];
    }
    #pragma omp parallel for if(count>=12)
    for (int i=0; i<count; i++) {
        double chi=0, br=0, bp=0, bz=0;
        double rr=0, rp=0, rz=0, pz=0, zz=0;
        #pragma omp simd reduction(+:chi,br,bp,bz,rr,rp,rz,pz,zz)
        for (int j=0; j<ns; j++) {
            double x=R[i]-Rs[j], y=negPs[j], z=Z[i]-Zs[j];
            double inv=1.0/sqrt(x*x+y*y+z*z);
            double a=weight[j]*inv, b=a*(inv*inv), h=3*b*(inv*inv);
            chi+=a;
            br-=b*x; bp-=b*y; bz-=b*z;
            rr+=h*x*x-b; rp+=h*x*y; rz+=h*x*z;
            pz+=h*y*z; zz+=h*z*z-b;
        }
        double *v=out+10*i;
        v[0]=chi; v[1]=br; v[2]=bp+G/R[i]; v[3]=bz;
        v[4]=rr; v[5]=rp-G/(R[i]*R[i]); v[6]=rz;
        v[7]=rz; v[8]=pz; v[9]=zz;
    }
}
