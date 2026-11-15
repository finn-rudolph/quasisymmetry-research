# Independent hand audit of the angular-profile classification

Audited by the X19 secular-rigidity subagent. Evidence: **written exact
algebraic verification**, no numerical ranks or external sources.
Target: `axis_profiles.md`, Theorems A and B as read on this round.

Conclusion: both proofs are correct with their stated scope. Theorem A
constructs an additional all-order exceptional axisymmetric family at
k^2=1/11. Theorem B classifies only rotation-invariant V(B) within the
angular profiles chi=C(phi+k asinh(z/R)); it does not classify all
axisymmetric harmonic profiles or all non-invariant modes.

## 1. First-order equations and the new mode

With g=diag(1,m,m), m=rho^2 sech^2 t, B=(0,k/m,1/m), and an invariant
v=(P,Q,V), direct coordinate Lie differentiation gives

    (L_v g)_(rho,t)=P_t+m Q_rho,
    (L_v g)_(rho,phi)=m V_rho,
    (L_v g)_(t,t)=m(A+2Q_t),
    (L_v g)_(t,phi)=m V_t,
    (L_v g)_(phi,phi)=m A,
    A=2P/rho-2 tanh(t) Q.

Thus the four equations (4) of the target file are exact. Inserting its
new field (2) cancels the divergence and first two strain contractions;
the last contraction is precisely

    (2/5)c rho^2(1-c^2)(11k^2-1).

The contraction is h=kQ+V=(2k/5)(2z^2-R^2), and is harmonic. Scaling
chi by C makes B.v=C h and K=(1/C)partial_phi, so the claimed
f=-C^2 phi h satisfies Kf=-C h. The C^6 power in W follows independently
from the C^2, C^3 and C factors in grad F, grad G and B. The nonzero
S_rhorho on z!=0 verifies a genuine mode, rather than a finite tail.

## 2. Ordinary dilation eigenvectors

Writing a=k^2/(1-k^2), d=(1+k^2)/(1-k^2), b=2k/(1-k^2), eliminating
the two angular strain equations gives exactly

    P/rho=cQ+aQ_t, P_rho=-dQ_t,
    V=-bQ+V0(rho), P_t/m-dQ_rho+V0'/k=0.

For P=rho^(lambda+1)p, Q=rho^lambda q, V=rho^lambda v, the first
two equations reduce to

    (lambda+1)cq+[(lambda+1)a+d]q'=0.

The coefficient of q' is [1+k^2(lambda+2)]/(1-k^2). If it vanishes,
lambda!=-1 forces cq=0 and hence the mode vanishes on the open patch.
For lambda!=-1 otherwise,

    q=A cosh^(-beta)t,
    beta=(lambda+1)(1-k^2)/(1+k^2(lambda+2)),
    p=e c q, e=d beta/(lambda+1).

The last equation is (9) in the target file. Its nonconstant part is

    R(w)=[A0-e beta w]w^(-beta/2),
    A0=e(1+beta)-d lambda, w=cosh^2 t.

Its derivative has coefficients -beta A0/2 and
(-e beta)(1-beta/2). Since beta,e are nonzero, constancy forces
beta=2 and A0=0. The latter gives lambda(lambda+1)=6. The beta relation
then gives k^2=(lambda-1)/(3lambda+5), hence (lambda,k^2)=(2,1/11)
or (-3,1). The excluded k^2=1 case is treated separately by X17.
The special lambda=-1 solution has q constant, p=cq and V=0, which
is axial translation. The q=0 solution is axial rotation at lambda=0.
These checks also exclude other complex eigenvalues.

## 3. The Jordan exclusions have no missing radial integration term

The potentially delicate point is V0(rho) in a generalized eigenvector.
At lambda=-1 it must contain

    V0=rho^(-1)(b log rho+v00),

because v_e=0 while q_e=1. Keeping this term, the constant part of the
last reduced equation is exactly the target's expression

    (1+d)A+1-a/d-(1+1/d)log cosh t-(1/d)sinh^2 t-v00/k.

The sinh^2 coefficient is nonzero for real k^2!=1, so it cannot vanish
identically. Thus the translation Jordan-chain exclusion is valid.

At lambda=0 the normalized axial-rotation chain has V0=log rho+constant,
producing the +1 in the target's scalar equation. Its necessary beta=2
would give k^2=-1/5, impossible over the real backgrounds considered.

At lambda=2,k^2=1/11, direct simplification yields

    beta(lambda)=10(lambda+1)/(lambda+13),
    e(lambda)=12/(lambda+13), beta'(2)=8/15.

Thus R(2,w)=-8/5 and partial_lambda R has log(w) coefficient 32/75.
The only freely adjustable radial constant or homogeneous eigenvector
changes a constant term in the last equation. A nonzero log(w) term
cannot be canceled by 1 and w^(-1). This excludes a length-two chain;
any longer Jordan block would contain such a chain.

Finally, the finite-type hypothesis is correctly checked: the Hessian
on the displayed B-perpendicular plane is diag(0,-k cos(theta)/
(rho^2 sin^2(theta))), with nonzero tracefree part on k z!=0. Dilation
preserves both V(B) and the invariant subspace. Finite dimensionality
therefore does justify the eigenvector-plus-Jordan classification rather
than merely suggesting a separated ansatz. No missing radial modes or
unjustified Fourier completeness assumption was found.
