# Exceptional angular axisymmetric profiles: a new family and an invariant classification

Evidence: **LEMMA, hand proofs; the new mode also has exact symbolic
verification in `profiles_resonance.py` / `runs/profiles_resonance.json`.**
All statements are local on R>0 with a chosen branch of phi. No
nonlinear nonsymmetric solution or toroidal field is constructed.

Write rho=sqrt(R^2+z^2), t=asinh(z/R), c=tanh t=z/rho,
m=rho^2 sech^2 t=R^2. In these coordinates the Euclidean metric is

    g=d rho^2 + m(dt^2+d phi^2).

For nonzero real C and k consider the symmetric harmonic potential

    chi=C[phi+k t], K=C^(-1)partial_phi.              (1)

Since V(B)={v:div v=0, S_v B=0} is unchanged by a nonzero constant
scaling of B, its calculation can set C=1.

## 1. A new rotational exception, absent from X17's family

**Theorem A.** If k^2=1/11, the vector field

    v^rho=(4/5)rho^3 c(1-c^2),
    v^t=rho^2(1-c^2)=R^2,
    v^phi=(k/5)(4rho^2-11R^2)                        (2)

belongs to V(grad(phi+k t)) and is not Killing. Its contraction is

    h0=grad(phi+k t).v=(2k/5)(2z^2-R^2).              (3)

For general C in (1), the pair

    f=-C^2 phi h0, v

solves the full linearization of the normalized vacuum witness
system at (chi,K). The base background is on U at all R>0,z!=0.

**Proof.** For a phi-invariant field v=P partial_rho+Q partial_t+
V partial_phi, put A=2P/rho-2cQ. Directly differentiating the displayed
metric shows that div v=0 and S_v grad(phi+k t)=0 are exactly

    P_rho+2P/rho+Q_t-2cQ=0,
    k(P_t/m+Q_rho)+V_rho=0,
    k(A+2Q_t)+V_t=0,
    k V_t+A=0.                                     (4)

Substituting (2) makes the first three expressions zero identically
in k. The fourth is

    (2/5)c rho^2(1-c^2)(11k^2-1),

so it is zero exactly at the stated ratios (on a nonempty open
set). Equation (3) follows from h0=kQ+V. It is harmonic, since
Delta(2z^2-R^2)=4-4=0. Both phi and h0 are harmonic and their
gradients are orthogonal. Hence f is harmonic and Kf=-C h0=-B.v.
Together with (4), these are the full linearized equations (X15's
linearization identity).

The field v is not Killing: its strain component S_rhorho=P_rho is
(12/5)rho^2 c(1-c^2), which is nonzero on z!=0. Finally,

    F=C^2(1+k^2)/R^2,
    G=2C^3 k(1+k^2)z/(R^4 rho),
    W=det(grad F,grad G,B)
      =4C^6 k(1+k^2)^2/(R^6 rho^3).                 (5)

Thus G and W are nonzero on R>0,z!=0. QED.

Euclidean changes of center and axis plus the scale C give another
six-dimensional family of rotational exceptional germs, now with
one explicit non-Killing invariant mode. It cannot belong to X17's
six-dimensional k^2=1 family: the invariant |B|^2|K|^2 is 12/11
here and 2 there. On U the normalized symmetry witness K is unique,
since it is dual to dchi in the frame (dF,dG,dchi), so this invariant
cannot be changed by choosing a different witness. Potential scaling,
spatial similarities and Euclidean transformations preserve it.
Consequently the answer to "is X17's six-parameter family all of
axisymmetric Exc?" is **no**.

This mode has nonzero base strain and therefore lies outside the
tangent of X15's exact tail family N_L. In particular every rank
criterion (R_L) fails at this analytic background, for every L>=6.
This is an all-order exception, not a finite-tail observation.

## 2. Complete invariant classification within the angular family

**Theorem B.** For the real angular backgrounds (1) on U, the
rotation-invariant members of V(B) are as follows:

- k^2=1: the two axial Killing fields plus the three explicit
  non-Killing modes of X17 (with sign reflection when k=-1);
- k^2=1/11: the two axial Killing fields plus the mode (2);
- every other nonzero real k: only the two axial Killing fields.

The result holds for analytic and formal germs. It concerns the
rotation-INVARIANT sector; it does not rule out non-invariant modes
at general k.

**Proof.** The case k^2=1 is X17's exact invariant calculation in
`rotation_spectrum.md`, with the coordinate reflection t->-t
covering k=-1. Assume k^2!=1 and set

    a=k^2/(1-k^2), d=(1+k^2)/(1-k^2), b=2k/(1-k^2).

Equations (4) reduce reversibly to

    P/rho=cQ+a Q_t,
    P_rho=-d Q_t,
    V=-bQ+V0(rho),
    P_t/m-d Q_rho+V0'(rho)/k=0.                     (6)

We first justify a complete dilation-mode calculation. The transverse
tracefree Hessian hypothesis in X17's finite-type theorem holds here:
in the spherical orthonormal frame, a basis of B-perpendicular is

    e_rho, (e_theta+k e_phi)/sqrt(1+k^2).

The restriction of Hess(phi+k t) to this plane is

    diag(0, -k cos(theta)/(rho^2 sin(theta)^2)).

It has nonzero tracefree part precisely when k z!=0. Together with
(5), X17 `spectral_limits.md`, Theorem 4, makes V(B) finite-dimensional
and makes every formal member convergent. The dilation field
D=rho partial_rho acts by Lie derivative on V(B): dilation rescales
the metric and the homogeneous background B by constant factors,
which preserve the zero equations. It also preserves phi invariance.
Thus the invariant space is a finite sum of generalized dilation
eigenspaces. In the coordinate components these have powers of rho
times finite polynomials in log rho. No global radial condition is
being imposed.

For an eigenvalue lambda, write

    P=rho^(lambda+1)p(t), Q=rho^lambda q(t),
    V=rho^lambda v(t).

The first two equations in (6) give

    p=cq+a q',  (lambda+1)p=-d q'.                  (7)

If q=0, then p=0, v is constant, and the last equation allows only
lambda=0: this is axial rotation. If lambda=-1, then q is constant,
p=cq and v=0: this is axial translation. For all other possible
nonzero eigenfields,

    q=A cosh(t)^(-beta),
    beta=(lambda+1)(1-k^2)/(1+k^2(lambda+2)),
    p=e c q, e=d beta/(lambda+1),
    v=-bq+v0.                                      (8)

The denominator in beta cannot vanish: if it did, (7) would force
(lambda+1)cq=0, and since lambda!=-1 the solution would vanish.
Here beta and e are nonzero. Setting w=cosh^2 t, the last equation
of (6) becomes

    k A[(e(1+beta)-d lambda)-e beta w]w^(-beta/2)
       +lambda v0=0.                              (9)

The functions w vary on an open interval because z!=0. The bracketed
expression can be constant only if beta=2 and

    e(1+beta)-d lambda=0.

Indeed its derivative with respect to w has a constant and a linear
coefficient; beta!=0 and e beta!=0 force exactly these two conditions.
They imply lambda(lambda+1)=6, so lambda is 2 or -3. Substituting
beta=2 gives k^2=1/11 when lambda=2; lambda=-3 would require k^2=1,
which has been excluded. The lambda=2 field is exactly (2), up to
scale and the normalization of its components. This classifies every
ordinary dilation eigenvector, including complex eigenvalues.

For completeness we exclude generalized eigenvectors, since the
finite-type theorem by itself does not make dilation semisimple.
It suffices to exclude a Jordan chain of length two at each allowed
eigenvalue. Write such a chain in the form

    P=rho^(lambda+1)(p_e log rho+p_0),
    Q=rho^lambda(q_e log rho+q_0),
    V=rho^lambda(v_e log rho+v_0),                  (10)

where (p_e,q_e,v_e) is the nonzero eigenvector just classified.

At lambda=-1 normalize the axial translation by q_e=1,p_e=c,v_e=0.
The constant terms of the first two equations in (6) force

    q_0=A-(1/d)log cosh t,
    p_0=c[A-(log cosh t+a)/d], v_0=-bq_0+v00.

The last equation would require

    (1+d)A+1-a/d-(1+1/d)log cosh t-(1/d)sinh^2 t

to be constant in t. Its derivative cannot vanish on an interval:
the sinh^2 term has nonzero coefficient, and the derivatives of
log cosh t and sinh^2 t are independent there. So no chain exists.

At lambda=0 normalize the axial rotation by p_e=q_e=0,v_e=1.
The constant terms give (8) at lambda=0 for q_0, with
beta_0=(1-k^2)/(1+2k^2), and the last equation would require

    k A e_0(1+beta_0-beta_0 w)w^(-beta_0/2)+1=0.

If A=0 this is impossible; if A!=0, differentiating forces
beta_0=2, which would require k^2=-1/5. This is impossible for real k.

Finally take lambda=2,k^2=1/11. Normalize the eigenmode by A=1
in (8). The first two equations in (6) uniquely determine the
constant part of any putative chain, modulo the eigenmode, by
differentiating (8) with respect to lambda at lambda=2. This follows
either from the inhomogeneous first-order equation for q_0, or by
differentiating (7). The value v00 remains free. Write the
left bracketed function in (9) as R(lambda,w). At lambda=2,

    beta=2, e=4/5, R(2,w)=-8/5,
    beta'(2)=8/15.

Therefore partial_lambda R(2,w) is a linear combination of
1, w^(-1), and log w, with nonzero log coefficient
-(beta'(2)/2)R(2,w)=32/75. Addition of the original eigenvector or
adjustment of v00 changes only the constant term in the final
equation. The three functions 1,w^(-1),log w are independent on
an interval, so the nonzero log term prevents a chain. Hence all
allowed dilation eigenvalues are semisimple. The finite spectral
reduction now proves the complete list. QED.

## 3. Limits and next useful classification step

Theorem A proves that the known six-dimensional exceptional family
is not exhaustive. Theorem B completely handles invariant modes
within the two-amplitude angular profile, but not arbitrary harmonic
H(R,z), nor non-invariant modes at its general ratios. The exceptional
k^2=1/11 family is separated in the ratio k from X17's k^2=1 family;
it does not by itself supply the mode-preserving nearby profile
incidence needed for the nonlinear blow-up argument at k=1.

## 4. Two bounded follow-ups that did not supply a nearby family

These are restricted negative tests, not exclusions of the profiles.

1. For chi=phi+k t+b log R, tried the generalized dilation-log ansatz
   v^rho=rho p(c), v^t=q(c), v^phi=alpha log rho+V(c).
   When b!=0, the first strain equation integrates to

       p=A(k-bc)^2-D, alpha=2bD,
       (1-c^2)q=beta-3Ak^2c+3Akb c^2-Ab^2c^3+3Dc.

   The remaining compatibility is a polynomial identity. Its
   c^4 and c^5 coefficients are -Ab^2k^2 and Ab^3k; thus near
   k=1 with b!=0 they force A=0. The remaining coefficients then
   force D=beta=0. This particular generalized-log ansatz supplies
   no continuation. `profiles_log_family.py` independently constructs
   the six-by-three coefficient matrix and its minors over Q[b,k].
   It does not exclude a mode with a shifted dilation eigenvalue.

2. In prolate/oblate spheroidal coordinates
   R^2=(r^2-delta)(1-c^2), z=rc, the profile H=atanh c is harmonic
   and reduces to the original background at delta=0. Tried a
   reconstructed invariant mode with prescribed harmonic contraction
   h=2log R. The scalar reconstruction identities determine v uniquely
   on U. `profiles_spheroid.py` computes this rational reconstruction;
   its divergence and strain residuals are generically nonzero for
   delta!=0 (`runs/profiles_spheroid.txt`). Thus this specified h does
   not continue the log mode. The larger spheroidal V(B) problem was
   not solved. Root's exact directional-kernel extraction subsequently
   showed the missing tangent direction changes the Killing generator,
   so this purely axisymmetric follow-up was not pursued further.

All these short runs have ended. The exact resonance proof and the
angular-family invariant classification are independently audited in
`axis_profiles_audit.md`.
