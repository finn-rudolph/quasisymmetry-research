# Log-mode continuation in screw pitch: first order and a restricted second-order obstruction

Evidence: **LEMMA, analytic identities and exact rational elimination.**
The second-order obstruction below assumes homogeneity and explicitly
allows both homogeneous harmonic contraction corrections. It is NOT a
proof excluding arbitrary screw-exception branches or logarithmic radial
corrections. Root's finite-stage calculations are separate evidence.

## 1. Exact invariant stream formulation

Let p denote screw pitch and use coordinates (R,s,phi), s=z-p phi.
The metric and harmonic potential are

    g=dR^2+ds^2+2p ds dphi+(R^2+p^2)dphi^2,
    chi=phi+H(R,s), K=partial_phi,
    H_RR+H_R/R+(1+p^2/R^2)H_ss=0.                  (1)

Here K in physical coordinates is partial_phi+p partial_z. The volume
form is R dR ds dphi. Define the meridional magnetic stream eta by

    eta_s=-R H_R,
    eta_R=((R^2+p^2)H_s-p)/R.                     (2)

Then the meridional part of B=grad chi is (-eta_s/R,eta_R/R), and

    F=eta_s^2/R^2+(eta_R^2+1)/(R^2+p^2).            (3)

An invariant divergence-free variation v has meridional stream psi:

    P=v^R=-psi_s/R, Q=v^s=psi_R/R.

If its prescribed contraction is q=B.v, set

    v^phi=q-H_R P-H_s Q.                           (4)

Writing {psi,eta}=(psi_R eta_s-psi_s eta_R)/R, the meridional
components of [v,B] are the Hamiltonian vector field with stream
{psi,eta}. Also, after those components equal grad q, the remaining
phi-component of [v,B]-grad q is exactly v(F)-2B(q), because
its contraction with dchi equals that expression and chi_phi=1.
Consequently (2)-(4), the meridional bracket condition, and

    v(F)=2B(q)                                    (5)

are necessary and sufficient for div v=0,S_v B=0. This follows from
grad(B.v)=[v,B]+2S_v B. These identities do not use an approximation.

## 2. An explicit first-order continuation of the logarithmic mode

Put rho=sqrt(R^2+s^2), c=s/rho. At p=0 choose

    H0=asinh(s/R),
    eta0=rho, psi0=-R^2 rho,
    q0=2log(R/R0)-3,
    v0^phi=2log(R/R0).

Take H=H0+O(p^2), so the first-order potential in original Cartesian
coordinates is -phi/rho. Equations (2) give

    eta=rho-p log(R/R0)+O(p^2).

The following choice gives a first-order solution of every equation:

    psi=-R^2 rho+p R^2/2+O(p^2), q=q0+O(p^2).      (6)

Indeed {psi0,eta0}=-2s, and
{R^2/2,rho}+{-R^2rho,-log R}=s/rho-s/rho=0.
Thus the meridional bracket remains grad q0=(2/R,0).
Moreover F0=2/R^2 and F1=-2/(rho R^2), and direct differentiation gives
v0(F1)=0; the first meridional correction is (0,1), which annihilates
F0. Hence (5) also holds at first order. Formula (4) gives

    v=(R s/rho, -(3R^2+2s^2)/rho, 2log(R/R0))
          +p(0,1,-1/rho)+O(p^2)                  (7)

in the contravariant (R,s,phi) frame. In physical orthonormal cylindrical
components, its first variation at fixed Cartesian point is

    v1=-phi partial_z v0
           +(0,-R/rho,1+2log(R/R0)).               (8)

Thus the pure logarithmic exceptional mode does continue to first order
under screw pitch, with contraction unchanged at that order. This proves
existence of the relevant mixed linear correction; it does not integrate
it to an actual family.

## 3. No homogeneous second-order continuation of (6)

Assume the canonical first-order choice (6), and make the natural
homogeneous second-order ansatz

    eta=rho-p logR+p^2 E(c)/rho+O(p^3),
    psi=-R^2rho+p R^2/2+p^2 rho J(c)+O(p^3),
    q=q0+p^2 Y(c)/rho^2+O(p^3).                    (9)

This permits every homogeneous axisymmetric harmonic contraction
correction at that degree. Denote S=1-c^2. Harmonicity of chi from
(1)-(2) gives

    S E''+2E=-1-2/S.                              (10)

Harmonicity of q gives the Legendre equation

    S Y''-2cY'+2Y=0,
    Y=alpha c+beta(c atanh c-1).                   (11)

The meridional stream of grad(Y/rho^2) is -S Y'/rho. Expanding the
bracket condition and (5) to order p^2 then gives, respectively,

    J'=-3S E'+2cE+S Y',
    2cJ=S^2(E'-Y').                               (12)

Every equation here is a coefficient identity; no numerical fitting is
used. Eliminating J with (10)-(11) gives the first-order equation

    (3c^2-1)S E'-2c(1+c^2)E
          +2cS Y+S^2Y'=c(3-c^2).                  (13)

Differentiate (13), use (10), and solve the resulting two linear equations
for E and E'. Away from isolated roots of their determinant, differentiating
the forced E and comparing with the forced E' yields the numerator

    (3c^2-1) [ beta atanh(c) P(c)+alpha P(c)
                +beta Q(c)-2c^9+42c^7-102c^5+46c^3 ],          (14)

where

    P=c^10-17c^8+22c^6-6c^4+9c^2-9,
    Q=-c^9+14c^7-24c^5+2c^3+9c.

The exact calculation is independently reproducible with
`profiles_screw_second.py`; its result is in
`runs/profiles_screw_second.txt`. An identity on any open interval
would force beta=0: atanh(c) is not rational in c. For example, the
derivative of a rational function has zero simple-pole residues,
whereas d(atanh c)/dc=1/(1-c^2) does not. With beta=0, the even and
odd parts of the remaining polynomial identity force alpha=0 and then
force a nonzero polynomial to vanish, a contradiction. Isolated zeroes
of the elimination determinant cannot rescue an identity on an interval.

Thus (9) has no second-order extension, even with the two arbitrary
harmonic contraction corrections in (11). In the further restricted
case Y=0, elimination forces

    E=-(7c^4-30c^2+11)/(4(c^4-8c^2+3)),

whose derivative fails the required E' identity; the shorter independent
check is `profiles_screw_fixed_h.py`.

## 4. Exact limitation

The excluded class fixes the first-order representative (6) and assumes
pure radial homogeneity at second order. A general local analytic
solution around rho>0 may have log rho terms or other radial dependence.
The background's finite-type theorem for V(B) does not itself prove
semisimplicity for the enlarged system varying both H and v. Therefore
one must not infer a general second-order obstruction to screw pitch
from (14). In particular, no statement here contradicts extension of
a finite spatial jet by nonhomogeneous higher coefficients. The relevant
unrestricted second-order linear compatibility calculation remains for
the parent lane.
