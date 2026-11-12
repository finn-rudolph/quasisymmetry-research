"""Independent algebra for 2026 families found during the literature search.
Sources: arXiv:2611.07672 eqs. (3)-(8),(32); arXiv:2610.29921 eq. (13).
The conclusions are restricted obstructions, not a general nonexistence proof.
"""
import json
import sympy as s

# Arbitrary-N closed-line family: range of |B|^2 on each field line.
A,D,F,E,co,si,H=s.symbols('A D F E co si H',real=True)
actual=((A-D)*co+F)**2+(-(A+D)*si+E)**2+4*A*D*co**2
expected=(A+D)**2+F**2+E**2+2*F*(A-D)*co-2*E*(A+D)*si
assert s.expand(actual-expected-(A+D)**2*(co**2+si**2-1))==0
amp2over4=F**2*(A-D)**2+E**2*(A+D)**2
reduced=s.expand(amp2over4.subs(E**2,H-(A+D)**2-F**2))
assert s.simplify(reduced-(H*(A+D)**2-(A+D)**4-4*A*D*F**2))==0

# Lopez cubic: exact Laurent calculation of speed of every labelled line.
# t represents exp(i phi), q=sqrt(lambda)>0; no numerical root selection used.
q,t,b=s.symbols('q t b',nonzero=True,real=True)
u=q*(t+1/t)/2;v=q*(t-1/t)/(2*s.I);la=q*q
Ar=s.Matrix([1-u*u+v*v,-2*u*v,2*u])
Ci=s.Matrix([-2*u*v,1+u*u-v*v,2*v])
n=s.Matrix([2*u,2*v,la-1])/(1+la)
Hre=2*(u*u-v*v)-2*(3*u*u*v-v**3)
Him=4*u*v+2*(u**3-3*u*v*v)
kappa=4*la*u*(1-v)/(1+la)**2
X=(Hre*Ar+Him*Ci)/(1+la)**2+(b-kappa)*n
# Extract Laurent coefficients from rational numerator/denominator, rather
# than expr.coeff(t,j): expanded denominators can hide negative powers.
def laurent(expr):
    num,den=s.cancel(expr).as_numer_denom()
    dp=s.Poly(den,t)
    assert len(dp.terms())==1
    ((shift,),scale),=dp.terms()
    return {power-shift:s.factor(val/scale) for (power,),val in s.Poly(num,t).terms()}
coeffs=[laurent(component) for component in X]
dcoeffs=[{j:s.I*j*val for j,val in component.items() if j} for component in coeffs]
c4=s.factor(sum(val*component.get(4-j,0) for component in dcoeffs for j,val in component.items()))
want=4*q**8*(q**4+3*q**2+3)/(1+q*q)**6
assert s.simplify(c4-want)==0
# Independent real coordinate map + fourth-order finite difference + FFT.
import numpy as np
ph=2*np.pi*np.arange(4096)/4096
ql=np.sqrt(.15);bl=.02
def map_real(phi):
    zz=ql*np.exp(1j*phi); uu=zz.real; vv=zz.imag; ll=ql*ql
    NN=np.stack([1-zz*zz,1j*(1+zz*zz),2*zz])
    HH=2*zz*zz+2j*zz**3
    nn=np.stack([2*uu,2*vv,np.full_like(uu,ll-1)])/(1+ll)
    kap=4*ll*uu*(1-vv)/(1+ll)**2
    return (HH.real*NN.real+HH.imag*NN.imag)/(1+ll)**2+(bl-kap)*nn
step=1e-4
d=(-map_real(ph+2*step)+8*map_real(ph+step)-8*map_real(ph-step)+map_real(ph-2*step))/(12*step)
coef=np.fft.fft(np.sum(d*d,axis=0))[4]/len(ph)
target=float(want.subs(q,ql))
assert abs(coef-target)<1e-10
# Compare the whole derivative as well as its fourth strength coefficient.
d_exact=np.array([sum(complex(val.subs({q:ql,b:bl}))*np.exp(1j*j*ph) for j,val in comp.items()) for comp in dcoeffs])
assert np.max(np.abs(d_exact.imag))<1e-12
assert np.max(np.abs(d-d_exact))<1e-10
print(json.dumps({'arbitrary_N_range_identity':'passed',
 'range_amplitude_squared_over_4':'H*T - T**2 - 4*A*D*F**2, T=(A+D)**2',
 'lopez_speed_squared_exp_4iphi_coefficient':str(c4),
 'lopez_fft_coefficient_at_lambda_0p15':float(coef.real),
 'lopez_exact_coefficient_at_lambda_0p15':target,
 'lopez_derivative_max_error':float(np.max(np.abs(d-d_exact)))},indent=2))
