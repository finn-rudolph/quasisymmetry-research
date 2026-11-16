# Resonant and asymmetric scope after the mode-3/4 checks

## Lemma: radial shear removes resonant homogeneous beta data in complete families

Consider the quasisymmetric Boozer magnetic differential equation

    (partial_phi + iota(r) partial_theta) beta = F(r,theta),

with both angles2pi-periodic, iota(0)=nu!=0, and phi-independent
forcing. In the MHS recurrence this is exactly E5 of
`swarm/X28/pressure_terminal.md`, with
F=G_psi+iota I_psi+p_psi(G+iota I)/B^2. Assume complete formal power
series in r, whose coefficients are trigonometric polynomials in theta
and smooth periodic functions in phi, and fix the flux-function mean
of beta. If iota(r) is a nonconstant formal series, every such solution
is phi-independent. The same holds for a constant irrational iota.

Proof. Integrating over both angles shows that the theta mean of F
vanishes, since F is independent of phi. Because iota is a unit,

    beta_part = iota(r)^(-1) partial_theta^(-1) F

is a complete formal solution with zero theta mean. Add the specified
flux mean if necessary. The angular inverse acts only on nonzero
poloidal modes and preserves their radial homogeneity restrictions.
The difference h=beta-beta_part obeys the homogeneous equation. Taking
the (m,k) double Fourier coefficient gives the formal-series identity

    [k + m iota(r)] h_mk(r) = 0.

Coefficientwise Fourier integration is legitimate because each radial
coefficient is smooth periodic; no convergence of the formal series
is needed. For m=0,k!=0 the bracket is a nonzero constant. For m!=0,
nonconstant iota makes the bracket a nonzero element of C[[r]], even
when its constant term vanishes at an axis resonance. This ring is an
integral domain, so h_mk=0 for all(m,k)!=(0,0). The remaining flux mean
is gauge-fixed. For constant irrational iota every nontrivial bracket
is already nonzero. QED.

A complete analytic germ with nonconstant rotational-transform profile
therefore uses the particular beta branch at any rational axis value,
including resonances m*nu in Z for m<=3. Nonzero shear iota2 is one
sufficient condition, but any nonzero higher profile derivative also
suffices. The only transform profile supporting extra periodic
homogeneous beta data in complete formal or analytic germs is an
exactly constant rational profile. The vacuum/current-free condition
or a smooth finite-order truncation is not silently assumed here.

For a complete formal two-parameter family, replace C[[r]] by
C[[r,epsilon]]. The same argument applies if iota varies with either
parameter, because this ring is also an integral domain. This extends
the axis-amplitude moving-transform lemma in `scope_audit.md` to radial
profile variation.

This lemma does **not** remove resonant unknowns from a standalone
finite P5 system. For example, if k+m*nu=0 and the first change in iota
occurs at radial degree2q, a homogeneous coefficient beginning at r^j
is first constrained by its interaction with that change at degree
j+2q. The inconsistency can be invisible in a shorter truncation. Thus
X30's finite-order exclusion keeps its particular-branch hypothesis;
when it is applied as an obstruction to a complete germ, the lemma
supplies that hypothesis under the stated nonconstant-profile condition.
It proves no result about constant-rational-profile resonant branches.

For actual smooth fields on an annulus, the analogous statement holds
if the transform has no open rational plateau. Indeed the double
Fourier identity is pointwise in r. A nonzero continuous h_mk would
be nonzero on an open interval and force iota=-k/m there. Smooth
profiles may have such plateaus, so analyticity cannot be omitted from
the automatic nonconstant-profile corollary.

## The asymmetric base is a separate system

At a constant asymmetric circular base sigma0=s, the first normal
section in the Frenet frame has columns

    (eta, s/eta,0), (0,1/eta,0).

For eta!=0 this is nonsingular for every real s. Thus no local
regularity condition forces s=0. At first axis variation
kappa1=cos(n phi), tau1=z cos(n phi), the pressure Riccati equation is

    sigma1' +2nu*s*sigma1 = A cos(n phi),
    A = 2nu(eta^4-1-s^2)-2eta^2*z.

The unique oscillatory periodic solution (with any independent mean
gauge fixed when s=0) is

    sigma1 = A [2nu*s*cos(n phi)+n*sin(n phi)] /
             [n^2+4nu^2*s^2].

The denominator is strictly positive for real n>=1. This elementary
identity follows by differentiation and shows precisely what the
current stellarator-symmetric generator omits: a cosine sigma response
and the corresponding additional odd/even strength coefficients at
each radial order. The n=2,3,4 pure-torsion certificates do not include
these variables. A rescaling of nu or a change of toroidal frequency
does not supply them. No asymmetric exclusion is asserted here.
