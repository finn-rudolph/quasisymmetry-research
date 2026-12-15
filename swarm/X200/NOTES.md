STATUS 02:18 | now: finished, check passed | since last: linear list, P1, affine reality and L1 constraints verified | next: see result.md for 13 named lemmas, first n_projection

Worktree X200, pressure project only, companion 21. The witness, vacuum
package and frozen files are outside the assignment. No gap seen in
X151 C–E, H–L or P. Companion 22 uses 21 so cannot be imported here.
X199's pilot replacements are in another worktree. This lane concentrates
on the local and global arguments on the field of the lower germs.

Use MomentField (M212/M218/M221) on the real restriction of the field,
adjoining i. Extend minus log of an arbitrary frozen valuation to the
ambient Laurent field. Conversely restrict a pole order of a nonconstant
germ and rescale by a uniformizer to get a valuation of the required type.
The first draft modules are not yet tested. Run only one Lean invocation
at once. Scratch checks run through swarm/sw lean-pressure X200.

0bb8441. ParticularPlace{Limits,Order,Curve,Compact,Power} give residue,
compactness, algebraic differentiation and Euler ratio at any frozen
place. Germ and Motion transfer the actual hypotheses. Bounded, Profile,
Select control bounded poles given the speed test. Null settles G = 0
by a first integral. Formula, Inputs and Q check the C1 Q₂ factorization
against the P5 recurrence for arbitrary profiles. See Inputs for the
selective port from pressure X199. All built. IO back to normal.
GIT_INDEX_FILE set to a copy under /tmp for sw sync because the sandbox
mounts the real index read-only, after ordinary named-file git commits.

5d11be2. The frozen theorem builds with 6 zero tests in Proofs/ParticularPlaceZero,
6 finite tests in Local, 2 unrefined pole tests in Pole. The weighted
Q₂ includes arbitrary t²w normalization and determinant control. Zero
residues include the exact Q₂ factor and short cofactor elimination.
The finite argument covers dominant derivative, quadratic resonance,
rational indicial exclusion and signed tests. Selectively ported the
unrestricted C calculation from pressure X199 5ebae95. The C modules
rebuild against the local frozen data. Eval, Model transfer any Cert
polynomial to the actual germ field. No new data files. Still no GAP.

CubicU,V,W,Pu,Pv,Q give the full corrections to M205, reusing its
single-coefficient M209 checker after the full-column version hit 4 GB.
QThree, M connect these to the actual data. No pilot specialization.
Weight, Face, Substitute allow two weights, using the original kernel
checker after a verified substitution. Jet, Chart give the full scaled
derivative rule over any finite extension. CFinite and CResonant prove
all C tests for a pole of G with x a pole. CZeroValue proves both C,M
factors at weak zeros. Build of QS.Proofs.ParticularPlaces now has 10
named tests (5 zero, 3 finite, 2 infinity). No mathematical gap found.

82d1702. Signed substitution on actual raw and reduced rows. Open scaling
intervals and boundary charts, including vanishing amplitudes. Finite
unit-curvature analysis now needs only Q4 and N, two coefficients.
D §1 proved. The two raw rows Q2 and C32 suffice in the open intervals
by rational roots of a cubic. D §1 uses Q3 only at d=6. Seven named
open steps in the current frozen proof. No mathematical gap found.
All builds in this worktree via SW_MEM_GB=4 swarm/sw lean-pressure X200.

0353882. No GAP. Fast.exclude is a new argument from the fast expansion
X151 I up to (I1), independent of Dp at finite places, b≠0 or continuation.
Put N=n², z=K(x²/N+1/2)+1/K−N, W=p−bx, U=Kx with Y=t+bn/K. The four
global constants are z²−2NK, U−(2bN−z)W, 4W²+K−2(1−b)z, 4G+K−2z.
Riccati gives enough terms of x at every fast pole. U² is a quartic in z
which is not a square, so the second constant vanishes. Coefficient
comparison gives a contradiction. This may be useful for other proofs.

Global assembly is now by Cases at infinity. Shifts, Compare, Types
handle mixtures except the three half-speed comparisons from X151 P
and the two finite-spin comparisons of K. TiltGlobal gets (L1) and
the separate b=2 case. Spin gives J1. Named remaining open statements
are in Proofs Zero, Local, Options, Tilts, Pole. Builds through
QS.Proofs.ParticularPlaces pass.

60982c4 and 11ee967. No GAP. A first package check passed at 0353882.
Lake builds of QS.Proofs.ParticularPlaces pass. Still 14 named obligations.
NIdentity is a single precise missing projection of the X151 C43 row.
Its 360N retains the leading correction 432 n b03 k⁴ (3x²−n²)
−144 j₂ x k⁴ (x²/n+n). All other corrections have finite degree ≤4
and degree ≤3 at bounded tilt and speed, even allowing linear spin.
I checked this in scratch against X151 pole7, not by Lean from P5.
This one lemma would close both remaining finite-curvature entries,
the bounded speed test and the spin ratios. NFinite replaces the Q4
step of X151 C by the nonzero −138240 leading 360N coefficient.

SpinEdge handles Y ≫ k, SpinReady finishes all ratios, SpinReal and
Proofs Spin give the shifts from one higher coefficient test of J.
SpeedAbove proves the fast branch list of H without the N projection.
The reciprocal norm in Q bounds G directly by k² when speed is
superlinear. Then a single signed C face gives a contradiction.
Fast, Spin and N under Proofs are the new locations of their missing
coefficients. Rebuild times vary due to page faults on shared host.

dd7355f. Weak.lean proves both initial zero estimates for v x ≤ v(k⁻²).
The hard branch is L≫k⁻². Use signed s=x−Jn/k² and the new three-scale
charts of Drop*. The reciprocal norm in Q first gives G=O(1). C kills
its constant, Q excludes 0<ord G/ord k<2, Q and C reject G=O(k²).
5ac4076, 85babe9. Large*.lean handles x≫max(1,k⁻²). Normalize by x
first at either end. The simultaneous Q,C check forces
(x exponent)·lim(L/x)=1 even if that limit could initially vanish.
Then normalize by L. High.spin_bound gives Y=O(max(k,x)), and
High.pole_norm uses Q with 1/G to get G=O(k²) at infinity without
indicial subdivision. The same test at zero for a pole of G gives
ord G=2 ord x+2 ord k. High* signed charts and the end determinant
are in build. Pressure from concurrent builds slowed checks substantially
at 00:30—00:50 but no increase to the lane's cap is necessary.

7fd90ac and 13d0de6. Growth at zero and all tilt bounds through the
quadratic test are proved, modulo the N projection in the quadratic
case. The common Q,C determinant works at both ends. PairFinal reduces
D §3 to zero_one_sided for q = O(k²), and D §2 is zero_slow. The
current 13 open statements include one N bridge and these two zero
cases. b6c6d18 and 09e5091 give High.exact_linear by combining M and
N at weights (4,2) and (7,4) in the chart L⁻¹,L/k. This works also if
Y/k → 0 without a preliminary split by its order. The resulting quartic
has positive coefficients. Linear* and Half* under test. No GAP.
Received ORCH's slot note and am using flock on pressure-slot-3.lock
for each build and check. Pressure has fallen but each large kernel
comparison can still take 1–3 minutes.

Final Lean commit 8f84157. Full pressure check PASS, including the axiom
audit, 02:17 EST. No GAP. The list of 13 open lemmas in result.md was
compared against the audit output. No changes to the frozen theorem,
witness, other companions or vacuum project.

ef124b3 gives the pole list through the leading linear tilt tests from
the N projection. ThreeRows supplies all three d,H,W comparisons at
half speed. 1373497, e379d27 give the L1 constraints and the b = 2
curve. In the L1 branch, bf = (b − 5)f = 0 by norm and Riccati, then
e²c = n² at a curvature zero. Reality is applied to affine constants
and the Taylor series at the center to get y = 5/583. The exact
normalization of e and the open eliminations are in result.md.

The shared-slot wrapper worked. The full check queued before running
and completed within the deadline. Two style warnings on one line
of SpeedValue are noted in the report. Everything is on branch X200
in this worktree.
