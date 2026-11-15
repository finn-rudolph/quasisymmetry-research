# Independent audit of the rotational blow-up geometry

Auditor: X19 secular-rigidity subagent. Evidence: **written mathematical
audit**, using the already proved X15 tail manifold and accepted M18/X17
symbol-transfer identities. No new numerical computation was run.

Target: `blowup_geometry.md`, Theorem B1 and Lemmas B2--B3, together with
the root's exact-Q output `runs/directional_L10.json`, `_L11.json`,
`_L12.json` and the construction in `directional.py`.

Conclusion: B1--B3 are correct with the stated hypotheses. The stage-11
application proves actual higher-contact exclusion in open projective
cones around the seven certified rank-20 directions. It does not yet
cover the pure logarithmic or zero-base-strain directions, nor every
unsampled direction. The triple-kernel locus conclusion is established
at stages 10--12 by the recorded common-kernel ranks. The distinctions
between union rank, directional rank, and stacked rank are essential.

## 1. Division and higher-contact arcs

Choose the independent equation rows near the seed and let M be their
zero manifold. Its dimension is d+q, and every actual or formal E-zero
belongs to M. Coordinates (s,a) on M can be chosen with N={a=0} and
the a-coordinate basis at the seed equal to the chosen complementary
normal modes modulo TN. The relevant blow-up is first constructed
inside M; this suffices for E-zeros, regardless of the larger ambient
normal bundle of N in R^n.

On M, every derivative of the residual R vanishes at the seed. The
mixed second derivatives are H(w,TN) modulo im DE, and the pure normal
coefficient is H(w,w)/2 modulo that image. Second derivatives of the
coordinate map into the original ambient variables only add DE times
that map's derivatives, hence disappear in the quotient. Replacing a
normal representative w by w+t with t in TN does not affect the relevant
mixed quotient; H(TN,TN) lies in im DE by twice differentiating curves
in the exact zero manifold N.

In a projective chart a=r v(eta), division by r is analytic because
R(s,0)=0. The eta columns of its differential vanish at the seed since
the first normal derivative A(0) is zero. Thus the differential rank is
exactly k(w)+1 when the pure quadratic vector is outside A_w. An embedded
incidence family of dimension d+q-1-k(w) fills the local zero manifold
of any independent k(w)+1 divided equations, by the ordinary inverse
function theorem. Its containment in r=0 therefore excludes r!=0 zeros.
This is a genuine local zero-set argument, not a tangent-cone inference.

For a formal one-parameter arc, let r be a normal coordinate with a
nonzero leading coefficient. The ratios a_i/r have formal power series
and limit the claimed projective direction. The original equations give
rF=0, so F=0 in the formal integral domain. Because the selected divided
equations are part of an analytic coordinate system and their common
zero manifold lies in r=0, r belongs to their local analytic ideal.
Substitution gives r=0, contradiction. This verifies the assertion for
arbitrarily high finite contact order without convergence assumptions.
An arc with every normal coefficient zero already lies formally in N.

The finite-cover argument over real projective space is valid only if
every direction is covered. No such universal coverage follows from the
seven successful sampled directions alone.

## 2. The full-symmetry normalization in B2 is legitimate

The six-dimensional rotational exceptional family need not cover all
stage-1 data. B2 correctly avoids requiring that. For every linearized
mode e, its stage-1 data satisfy the single linearized condition

    B0.delta u0+u0.delta B0=0.

The full symmetric family maps submersively onto these five-dimensional
stage-1 solution data. Indeed a Killing variation can prescribe delta
u0 arbitrarily, and for a fixed Killing generator the two transverse
first derivatives of the invariant harmonic profile are arbitrary.
The remaining derivative is fixed by the displayed dot constraint.
The symmetric elliptic Cauchy-data construction realizes these choices
as full germs, smoothly and analytically in the base point.

Hence a symmetric tangent t can match e at level 1 even if t is not
tangent to the six-dimensional exceptional family. Subtracting t leaves
a full linearized solution e' with level 1 zero. Its witness strain at
every retained degree is unchanged, since t has an affine Killing
witness variation. Nothing later in B2 requires t to lie in the smaller
exceptional family; only J(s)t=0 and its zero strain are used. This
normalization therefore cannot lose the three independent extra modes.

## 3. Tail persistence is exact, including at nonzero tails

At fixed first jet, h has level L-1 and q_s(h),k have level L. Since
e'_1=0, their only retained polarization with e' is the pairing of h
and e'_2 at equation level L. All possible pairings with e'_3 or higher
have equation level at least L+1. The level-L corrections have no
retained interaction with e' at all.

The e'_2 direction is valid second-order linearized data at fixed first
jet. The stage-2 equations are linear in that second jet, so this is
also a legitimate direction for differentiating M18's transfer formula.
Because h lies in stream plus A, its differentiated transfer remains
in the same fixed P_(L-4)(x,y) space. The stream transfer surjects onto
that space at the symmetric seed. A level-(L-1) stream correction
therefore kills the genuine obstruction, after which the complete
symbol compatibility theorem supplies a level-L correction.

Those corrections do not interact with the background tails within
stage L: their first possible tail-tail pairing is level 2L-3>L.
Thus the corrected mode lies in the exact Jacobian kernel at the
finite-tail point z, rather than only to first order in h or k.

Corrections at levels L-1 and L, for L>=7, leave the strain one-jet
unchanged. The three original modes have independent strain one-jets;
all tangents to N_L have zero low-order strain. Their corrected classes
are therefore still independent modulo T_z N_L. The local kernels and
right inverses have constant ranks, so the corrections and this
three-dimensional subbundle can be chosen analytically.

Finally, the parameters are recovered successively from levels L-2,
L-1 and L. The six-dimensional base is already embedded at stage 3,
so this proves embeddedness and dimension L+16, not merely a parameter
count. Its projectivization has dimension L+18. Omitting the two B-part
tails is justified and necessary for this transfer argument.

## 4. Arithmetic interface and the triple-kernel locus

The root computes a rational basis T of TN by adding all strain rows
through degree one to J. This is valid at the seed: TN is contained in
that kernel, and its calculated dimension equals 3L+14; the three known
extra modes are detected independently by those strain rows.

Row reduction of the concatenated matrix

    [J, H(e1,T), H(e2,T), H(e3,T), six pure columns]

uses only row operations. Its rows with pivots beyond J are therefore
a common quotient representation modulo im J for every mixed block and
pure column. Stacking those three quotient mixed maps computes the
kernel of the derivative of the entire target-by-3 matrix A(s), rather
than merely its image union. The recorded dimensions are

| stage L | dim TN | common mixed kernel | stacked rank | dim D_L |
|---|---:|---:|---:|---:|
| 10 | 44 | 26 | 18 | 26 |
| 11 | 47 | 27 | 20 | 27 |
| 12 | 50 | 28 | 22 | 28 |

These equal 2L-2 and L+16 as required by B3. Near the seed the selected
independent J rows remain independent, so the excess kernel dimension
is at most three. Over N, retaining all three normal directions is
exactly A(s)=0. The family D_L lies in that zero set by B2. Selecting
2L-2 independent derivatives of A gives a smooth zero manifold of the
same dimension L+16, hence locally exactly D_L. This proves B3's stated
finite-stage classification.

At L11 the required projective-incidence dimension for a rank-20
direction is 47+2-20=29, equal to dim P(V_D). The six pure quadratic
columns are independent modulo the union of all mixed columns, so every
nonzero w has its pure vector outside its own directional mixed image.
B1 therefore applies at each certified rank-20 direction. At the pure
log direction the rank is 19 and the required dimension is 30; at the
zero-base-strain direction it is 18 and the required dimension is 31.
The available 29-dimensional incidence family does not meet those
hypotheses. B3 alone does not classify these one- or two-mode strata.
