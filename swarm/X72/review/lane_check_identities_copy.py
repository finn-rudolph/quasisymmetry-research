"""Run exact algebra checks for result.md using Singular over the rationals."""

import subprocess


CHECKS = r"""
ring vacuum=0,(t,c,s,z),dp;
// t=1/R, c=cos(phi), s=sin(phi).
proc dr(poly f) { return(-t^2*diff(f,t)); }
proc dphi(poly f) { return(-s*diff(f,c)+c*diff(f,s)); }
poly H0=t^2;
poly H1=-2*z*t*s;
poly K1=z*c*dr(H0)+t^2*dphi(H1);
poly K2=t^2*dphi(K1);
ideal circle=std(c^2+s^2-1);
K1+4*z*t^3*c;
K2-4*z*t^5*s;
poly detThree=dr(H0)*(dphi(K1)*diff(K2,z)-diff(K1,z)*dphi(K2));
reduce(detThree+32*z*t^11,circle);

ring tube=0,(r,c,major,cur,curp,pol,polp),dp;
poly radius=major+r*c;
// r R^3 times -I I'/R^2 - (A/(rR)) d_r(rA/R).
poly force=-r*radius*cur*curp-pol*((pol+r*polp)*radius-r*pol*c);
force+r*radius*(cur*curp+pol*polp)+pol^2*major;

ring modes=0,(a,b,d,e,ii,w),dp;
ideal imag=std(ii^2+1);
// Multiply |B|^2 by w^2 to clear the negative Fourier powers.
poly shifted=(a+(d+ii*e)*w-b*w^2)*(a*w^2+(d-ii*e)*w-b)+a*b*(w^2+1)^2;
poly mean=(a+b)^2+d^2+e^2;
poly re=(a-b)*d;
poly im=(a+b)*e;
reduce(shifted-(mean*w^2+(re+ii*im)*w^3+(re-ii*im)*w),imag);
re^2+im^2-((a+b)^2*mean-(a+b)^4-4*a*b*d^2);

ring powers=0,(b,bp,p,pp,vp,lin,linp,beta),dp;
// First derivatives with respect to radius are independent formal symbols.
poly meanBeta=2*b^2*beta;
poly meanR=2*b*bp*beta^2+vp;
poly powerBeta=2*b^2*p*beta+lin;
poly powerR=(2*b*bp*p+b^2*pp)*beta^2+linp*beta;
poly jac=meanBeta*powerR-meanR*powerBeta;
// Third derivative in beta extracts 3! times the cubic coefficient.
diff(diff(diff(jac,beta),beta),beta)-12*b^4*pp;

ring dipole=0,(rho,c2,c0bar),dp;
poly den=1+rho^2;
poly num=1-rho^2;
// Compare L_1 times den^3 from its two expressions.
((den^2+num*den-4*rho^2)*c2*rho^2+(-den^2+num*den+4*rho^2)*c0bar)
  -num*(den-num)*(c2+c0bar);

ring leaf=0,(q,qx,t1,v,k,l,aa,ax,ay),dp;
// The angle derivatives of H for the spacings used in section 4.
poly strength=q^2*t1^2+v^2;
poly hx=ax*strength+2*aa*q*qx*t1^2;
poly hy=ay*strength;
poly actual=k*q*(v*hx-q*t1*hy)-l*(q*t1*hx+v*hy);
poly stationary=strength*(q*(k*v-l*t1)*ax-(k*q^2*t1+l*v)*ay);
actual-stationary-2*aa*q^2*t1^2*(k*v-l*t1)*qx;

ring harmonic=0,(ar,az,n),dp;
// Apply the operator identity (22) to monomials R^ar z^az.
// The axial second derivative shifts the radial exponent by two.
poly g=ar+n^2;
(ar^2-2*ar+n^2)*g-2*(n^4-n^2)-(ar+n^2-2)*(ar^2-n^2);
az*(az-1)*g-(ar+2+n^2-2)*az*(az-1);
quit;
"""


def main():
    result = subprocess.run(
        ["Singular", "-q"], input=CHECKS, text=True, capture_output=True, check=True
    )
    lines = result.stdout.splitlines()
    if result.stderr or lines != ["0"] * 11:
        raise SystemExit(f"Unexpected Singular output\n{result.stdout}{result.stderr}")
    print("Eleven polynomial identities verified over the rationals.")


if __name__ == "__main__":
    main()

