Last updated 2026-11-22 21:52 by X41 (Codex), independent assistant

# Independent restricted T-chart finite-projection audit

The repaired restricted-chart statement in `scaled_offset_T_pencil_proof.md`
has passed independent exact replay. It gives a finite parameter projection
for the displayed scalar kernel chart on

    z*r*(r+8)*(r+16)*(r-2)*(r-8)*q*Lambda*Qc != 0,
    q=2*r-3*z+6,

with nonzero scalar offset. It does not prove that all original rank-drop
points satisfy T=0, that the chosen direction covers every kernel, or that the
full resonance projection is finite. The excluded curves and other kernel
charts remain separate cases.

## Independently checked arithmetic

- `check_T_chart.py` ties the cubic to the previously audited C-free original
  determinant factor K, restricts all fourteen original necessary module rows
  to T=0 using only the stated parameter units, checks the polynomial cross
  product and every kernel pairing, and checks the compact beta change and
  the q=0 parameter cubic. The actual normalization is
  `H^7*K|T = -8388608*P` before the compact beta change; this nonzero rational
  scalar is retained. No reverse kernel coverage is inferred.
- `check_T_source.py` independently checks the affine weight and offset
  substitutions for original rows 0,4,7, every compact delta coefficient,
  all clearing and removed units, all Lambda-only pseudo-reductions, both
  direction-proportionality identities, all L/J/V and old/alternative U
  resultants, their factorizations/gcds, and raw scalar divisibility by r^2.
  The final run took 9.44 seconds and 65 MB. One earlier generated checker used
  Singular's reserved name `QQ`; that attempt was rejected and its error log
  is retained separately.
- `check_T_qvaluation.py` computes the source Taylor substitutions with
  independent `Fraction` arithmetic, then replays pseudo-division and the
  three-by-three multiplication determinants in Singular modulo t^3 or t^4,
  where t=q. The exact global raw-resultant divisibilities are q^18 and q^16.
  Both checks pass, taking 5.72 and 10.14 seconds, below 58 MB.
- `check_T_pencils.py` independently constructs the twenty-by-twenty matrices
  and verifies every assignment-dual inequality giving the global degree
  bounds. At r=6, direct Singular polynomial determinants verify degrees
  470 and 473; all quotient divisions and gcd1 pass in 171.44 seconds,
  below 84 MB. At z=1, degrees are bounded by 628 and 631. Exact integer
  determinant evaluations at 629 and 632 distinct integers verify the full
  polynomial identities, followed by quotient divisions and gcd1. This
  second check took 41.73 seconds and 27 MB. The finite evaluation count
  exceeds the independently checked degree bounds; it is exact polynomial
  identity verification, not sample-based evidence.

Manifests `runs/check_T_chart.json`, `check_T_source.json`,
`check_T_qvaluation_row4.json`, `check_T_qvaluation_row7.json`,
`check_T_pencils_r6.json`, and `check_T_pencils_z1.json` retain source hashes,
inputs, logs, and outcomes. All arithmetic is over Q. No GB is computed.

## Divisibility and coprimality argument

The eight P rows eliminate the eight high-beta columns with determinant
factor Lambda^8. The remaining matrix is the restriction of scalars of the
four-by-four delta Sylvester matrix. Common pseudo-reduction multipliers are
Lambda^3 for F and Lambda^5 for each cubic G. Hence the determinant is, up to
the fixed nonzero rational row scalings,

    D_i = +/- Lambda^50 Norm(S_i),
    S_i = Q^3*G_i(-L/Q).

The beta degrees of L,Q are 3,5. The four termwise beta bounds of S4 are
17,17,16,16; for S7 they are 17,17,17,16. Thus both raw scalars have beta degree
at most 17. Using the resultant with nominal degree 17 gives
`D_i = +/- Lambda^33 Res(P,S_i)` and establishes the global Lambda factor.

The r^2 scalar identities give r^6 in each cubic norm. The q-adic proofs
use only powers of Lambda, which is a q-adic unit over Q(r), so they establish
global polynomial divisibilities by q^18 and q^16. The checked J divisions
give the factor `Res(P,J)=constant*Qc*Rc`. The old and alternative directions
are proportional in the cubic algebra. At each prime factor of Qc, their
U-coordinate norm data make the alternative coordinate a unit and give the
proportionality scalar norm exactly the Qc valuation. Since each S_i is
homogeneous of degree six in the direction, its norm contains Qc^6. This
argument works in a finite free algebra even at a non-etale fibre.

The checked gcds show that Qc,Rc are coprime to each other and to the relevant
parameter factors. These facts justify the actual global polynomial quotients

    E4 = D4/(r^6*q^18*Lambda^33*Qc^6*Rc),
    E7 = D7/(r^6*q^16*Lambda^33*Qc^6*Rc).

Their z-degree bounds 168,173 are attained at r=6, where their gcd is 1.
A common global factor of positive z-degree would retain that degree on
this slice: otherwise the attained degree of either product would drop.
Thus no such factor exists. A common factor depending only on r would survive
unchanged at z=1, contradicting the second exact gcd1. Consequently E4,E7
are coprime and have finite common plane support over an algebraic closure.

## Correction to the Rc boundary argument

The initial note incorrectly asserted that `gcd(NormL,NormJ)=Qc` excludes a
common root outside Qc. It excludes a common curve after dividing Qc; isolated
intersections can remain. The author corrected this after the audit identified
the gap.

For an actual root with J nonzero, the polynomial identity `S_i=J*S_i'`
and resultant multiplicativity show E4=E7=0 on the stated chart, including
parameters on Rc where another cubic root makes J vanish. If J vanishes at
the actual root, then Q=0 and F=0 forces L=0. Such parameters lie in

    Rc=0,  NormL/Qc=0.

Those two polynomials are coprime by the checked exact norm gcd. Their common
plane set is finite but is not asserted empty. The valid finite container is
the union of this intersection and `E4=E7=0`. With that correction, I find no
remaining gap in the stated restricted-chart finiteness proof. Formal referee
grading remains separate from this independent replay.
