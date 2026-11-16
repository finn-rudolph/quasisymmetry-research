# Exact removal of the automatic cleared E1_z rows

This is an algebraic equivalence of finite invariant MHS jet systems,
not an existence or nonexistence result. Work over Q or a field of
characteristic greater than the target stage L, with B0=e_z, p0=0 and
F0=B0.B0=1. The involution is (x,y,z)->(x,-y,-z), with p even, Bx odd,
By and Bz even. Keep every coefficient column and both free profiles.

Use M19's definitions

    F=B.B, u=(C(p)B+grad p cross B)/F,
    E1=curl B+u+D(p)B, E2=div B, E3=B.grad p,
    Q=u.grad F,

and the polynomial cleared rows

    E*=F E1, Q*=F Q.

Stage L means E*,E2,Q* through degree L-2 and E3 through degree L-1.
The scalar profile primes below differentiate C,D with respect to p.

## The exact off-shell identity

M19's accepted identity I1 (`swarm/M19/theorem.md`, and the independent
implementation `Cart.q_identity_rhs` in `swarm/M19/cart.py`) is

    Q = -F div E1 - grad p.E1
        +(C+F D)E2 +(C'+D+C/F+F D')E3.                 (1)

It holds for arbitrary fields and profiles where F is invertible; force
balance and quasisymmetry are not assumed. Since

    div(F E1)=F div E1+grad F.E1,

substitution of (1), followed by multiplication by F and replacement
of E1,Q by E*/F,Q*/F, gives the exact polynomial identity

    F div E* = -Q* +(grad F-grad p).E*
               +(F C+F^2 D)E2
               +(F C'+F D+C+F^2 D')E3.              (2)

All signs and coefficients in (2) are fixed by these two displayed
equalities. It is not an appeal to an unspecified differential syzygy.
The coefficient of F inverse is harmless: because F0=1, every finite
Taylor coefficient of 1/F is a polynomial in the positive-degree
coefficients of F, recursively determined with no variable denominator.

## Finite-stage ideal equivalence

Let J_full be the ideal of all invariant coefficients of the stage-L
cleared rows. Let J_keep retain all those generators except coefficients
of E*_z whose monomial has positive z exponent. The omitted coefficients
of the parity-forbidden rows are identically zero before either ideal
is formed. Obviously J_keep is contained in J_full.

We prove the reverse inclusion by ascending total degree n of E*.
There is no omitted monomial at degree zero. Suppose every omitted
coefficient of E* of degree less than n is already in J_keep. Thus all
three components of E* vanish through degree n-1 modulo J_keep.
Here 1<=n<=L-2.

Divide (2) formally by F and take degree n-1. Its right side involves
Q* through degree n-1, E2 and E3 through degree n-1, and E* only through
degree n-1. Each of those coefficients is zero modulo J_keep, either
because it is retained or by the induction hypothesis. These degrees
are inside stage L; in particular the needed Q* rows have level at most
L-1. Hence

    [div E*]_(n-1)=0 modulo J_keep.                  (3)

All coefficients of E*_x and E*_y of degree n are retained, so their
derivatives vanish modulo J_keep. For every monomial x^a y^b z^c of
degree n-1, equation (3) therefore reads

    (c+1) [E*_z]_(a,b,c+1)=0 modulo J_keep.

The integer c+1 is a field unit under the stated characteristic bound.
It follows that every omitted degree-n coefficient also belongs to
J_keep. Induction proves J_full=J_keep. This proves equality of the
finite coefficient ideals, and consequently equality of their zero
schemes, not merely agreement on a sampled solution set.

Parity is consistent with the reconstruction: E*_z is even under the
involution, while its z derivative and the divergence are odd. For a
permitted omitted E*_z monomial, the corresponding divergence monomial
is therefore an allowed scalar odd row. Parity averaging introduces no
additional condition in characteristic other than two.

## Consequence for the symbol and exporter

The removed top rows have zero principal-symbol content beyond the
retained rows: at level L, (2) expresses their coefficients using the
other top E* components and lower-level residuals. The invariant kernel
is therefore unchanged. `syzygy_model.py` does not assume that fact in
its matrix assembly: it selects the retained rows from the complete
original rational top matrix A, keeps every column, and independently
row-reduces the augmented matrix [A_selected|I]. It checks equality of
the full and selected ranks at every computed level.

The resulting cokernel is exactly the genuine invariant Phi part. At
stage twelve the full symbol has 204 rows and rank 154. Removing the
30 automatic rows leaves 174 rows, rank 154, and 20 genuine compatibility
rows. The final stage still keeps the entire selected cokernel and is
therefore equivalent to existence of all final-level coefficients.
No profile coefficient, higher field coefficient, or pressure coefficient
is zeroed or restricted by this row selection.

For a fixed rational base, converting a rational symbol solve to F_p
also requires that its recorded scalar denominators are nonzero modulo p;
the characteristic bound alone does not replace that ordinary check.
The equation-ideal proof (2)-(3) itself needs no C0 inverse, no rank-two
guard, no nonzero-strain assumption and no profile restriction.

## Reproducible checks, distinct from the proof

The optional command is

    swarm/sw run X32 swarm/X32/syzygy_model.py --audit

It has been prepared for root's sequential schedule and is not claimed
to have run in this helper session. Its exact-Q generic stage-six chart
checks every original cleared equation, including parity-zero and omitted
rows, after each level from three through six. Its scalar modular tests
use arbitrary invariant jets, without imposing even the second-level
equations, and verify (2) coefficient by coefficient. They then discard
all positive-z coefficients of E*_z and reconstruct them by the displayed
triangular rule, confirming that each equals its original scalar value.
Two primes and two samples per prime are included. A separate exact
stage-twelve symbol assembly checks the numerical counts above.

The audit artifact is `runs/syzygy_audit.json` when successfully run.
The proof of ideal equality is the explicit induction above; a successful
finite audit is an implementation check, not a substitute for that proof.
