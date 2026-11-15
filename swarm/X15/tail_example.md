# An exact rational finite-tail branch, obstructed at the next stage

Evidence: **LEMMA with exact-Q computation and independent polynomial
verification**. This is a family of finite jets, not a vacuum field.
All coefficients and the reproducing program are in `tail_example.py`
and `runs/tail_example.json`; the execution record is
`runs/tail_example.txt`.

At the origin take the exact symmetric vacuum solution

    chi0 = z-x^2/2+y^2-z^2/2+xy+xz-yz,
    u0   = (1,0,1).

Its Hessian is

    H = [[-1,1,1],[1,2,-1],[1,-1,-1]].

The trace of H and H u0 are zero, so chi0 is harmonic, u0 is a
translation Killing field, and u0.grad chi0=1. Here

    B0=e_z, G0=-2, W0=det(grad F,grad G,B)=-24.

In particular the base point lies in U.

Let zeta=x+i y and psi=Re(zeta^9). At level 9 insert

    delta chi9=0,
    delta u8=(psi_y,-psi_x,0).

This is a symbol-kernel element, and its first transfer vanishes because
Delta psi=0. The exact rational level-10 symbol matrix has rank 171
and nullity 15. Solve its consistent inhomogeneous equation by rational
row reduction, setting every nonpivot correction coordinate to zero.
The resulting homogeneous correction `(delta chi10,delta u9)` is
recorded without rounding in `runs/tail_example.json` as `chi1` and
the degree-9 part of `u1`. Define

    chi_t = chi0+t*delta chi10,
    u_t   = u0+t*(delta u8+delta u9).

**Proposition.** For every real t this pair solves every stage-10
equation exactly. Its G0 and W0 remain -2 and -24. If t!=0, its retained
u-jet is non-Killing, but S_u(0)=0. Its magnetic chi10 jet also has no
nonzero Euclidean Killing symmetry. For every t!=0 it has no stage-11
extension, regardless of the values or sizes of the new coefficients.

**Proof.** Every equation is a polynomial of degree at most two in t.
The program checks that each amplitude coefficient vanishes in every
stage-10 row, using the exact rational assembly from X12. Independently,
it reconstructs the full Cartesian chi and u polynomials and checks
harmonicity, divergence through degree 8, bracket through degree 8,
and dot product through degree 9 by sparse polynomial differentiation
and multiplication. The two equation evaluations are also compared
entry by entry through stage 11. These are integer/rational identities,
not small-residual tests.

The perturbation starts at degree 8 in u and degree 10 in chi, so the
three-jet and hence G0,W0 are unchanged. Its homogeneous u8 component
is nonzero for t!=0. Every Euclidean Killing vector field is affine,
so this retained jet is not Killing; its base-point strain nevertheless
remains zero.

For the magnetic statement, write a possible Killing field as
K=v+Omega x, with Omega skew. The degree-zero and degree-one equations
in [K,B_t]=0 are unaffected by the degree-9 magnetic perturbation and
give

    Hv-Omega e_z=0,   H Omega-Omega H=0.

The eigenvalues of H are 0,+sqrt(6),-sqrt(6), all distinct. A skew matrix
commuting with such a symmetric matrix is zero. Thus Omega=0, and
Hv=0 forces v to be a multiple of K0=(1,0,1). But the saved exact
coefficients give

    [y^8 z](K0.grad chi1)
      = [x y^8 z]chi1 + 2[y^8 z^2]chi1
      = -36+2*(27/2) = -9.

Consequently K0.grad chi_t is not constant for t!=0, and
[K0,grad chi_t]=grad(K0.grad chi_t) is nonzero. No nonzero magnetic
Killing symmetry survives, even for the exact harmonic polynomial
B_t. This polynomial only satisfies the quasisymmetry witness equations
to the finite stated orders.

For B0=e_z, the complete new-stage compatibility map is

    Phi7 = [Delta(d_z e_dot+e_br,z)]_7
         = [Delta(u.grad |grad chi|^2)]_7,

where e_dot=u.B-1 and e_br=[u,B]. Direct exact calculation gives

    Phi7 = t*(14112 Re(zeta^7)-9792 Im(zeta^7)
                 +z*(20160 Re(zeta^6)-4032 Im(zeta^6))).

The program checks equality of the two displayed definitions independently.
In particular the coefficient of y^6 z is -20160 t. New level-11
unknowns are annihilated by this compatibility operator, as in
M18 Lemma 1 and X12's all-level compatibility proof. This nonzero
coefficient therefore excludes every stage-11 extension for t!=0.
QED.

This explicitly demonstrates why literal non-Killing finite jets must
be distinguished from low-order nonsymmetry or nonsymmetric germs.
The curve approaches the symmetric locus as t tends to zero and is
entirely on U, yet its nonsymmetric term is confined to the top degrees
and is obstructed one stage later. The magnetic asymmetry occurs at
high degree; no nonzero base strain, genuine quasisymmetric solution
germ, or nested tori follows.

Reproduce from the repository root:

    swarm/sw run X15 swarm/X15/tail_example.py

The certificate takes approximately two seconds and uses only exact
rational arithmetic for all asserted identities and the extension solve.
