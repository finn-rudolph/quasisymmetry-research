STATUS 00:28 | now: periodic rigidity when k^2 T has nonzero residues | since last: all but one projective velocity chart excluded for independent k,P,T, pointer for X153 | next: affine torsion and nonzero constant-norm residue
# X151 research log

Start 2026-12-12 22:52 EST. Use the earlier brief deadline, 03:51 EST on the 13th.
All computations use `SW_MEM_GB=2 swarm/sw run X151` on cores 12-15. No runs yet.
No inbox on initial check. The branch and status were inspected read-only before reading the lane rules.
I use only the swarm wrapper for repository operations going forward.

The object is the formal finite test in [BRIEF](BRIEF.md), not a convergent tube.
Read X28 H0-H6, X85 and X87 orbit matrices and X31 controls.
Here and below P=k'/k-nu sigma and T=tau-I2+nu/k^2 denote the quadrupole,
distinct from the unit tangent. An immediate target is S6 §7.2's T constant with P free.
I will also test which geometric moments add information beyond a short-period
screw-displacement bound. The strategy is to identify invariant structure before
committing to a computational elimination.

## 23:02 — Algebraicity theorem

[Theorem A](algebraicity.md) is a written proof with internally checked
[exact rational identities](algebraicity.txt). For real analytic moving
germs through level 5, a polynomial relation between curvature and torsion
forces the entire orbit algebraic. For smooth data the proof applies
on a moving subarc, which suffices for an exclusion. The common constants
remain unrestricted. This is new leverage on S6's prescribed T test
and also includes constant torsion. The cancellation uses
H=Q3+(2x/nu)(D C32-2P C32), where x=-nu sigma. In the P-infinity chart
a universal quartic has only one possible finite stationary zero, killed
by Q4. The other chart yields an Euler equation and an incompatible
coefficient at k=0. If only x remains transcendental, the Gram identity
for (P,T), E(P,T) kills the state. The H calculation depended on
the factor P in the subtraction. A trial without this factor did not
homogenize. Clean reproduction with `SW_MEM_GB=2 swarm/sw run X151
swarm/X151/algebraicity.py` passed twice (last test with an extra
exponent assertion). No runs or cluster requests outstanding.
Next examine possible poles of (P^2+T^2)/k^2 at every place for T constant,
then try variable T. The stronger aim is an exclusion or a geometric
obstruction that does not require an algebraic relation.

## 23:15 — Constant T_q is settled

[Theorem B](constant_T.md) proves the S6 special test even locally.
Through level 5 a real moving constant-T_q germ must be M23's P=T=0,
so X31 excludes it at level 6. No restrictions on P, pressure or symmetry.
At each place (P^2+T^2)/k^2 is regular, so constant. For a positive
constant the Riccati branch at infinity is unique, rational, and gives
P'=P^2/2+3T^2/8+nu^2/2. This suffices for a periodic obstruction.
Moreover [cone_cert.py](cone_cert.py) with [exact output](cone_cert.txt)
finds a new real level-4 point of this branch up to signs by a degree-21
univariate representation. It fails level 5 by a quadratic and gcd
identity. It has no spatial closure, indeed no periodic intrinsic state.
The direct comparison with M23/M141 across all six unrestricted symbolic
rows also passed. Exact and internally checked, not referred.
The first attempt at the M23 determinant used over 2 GB before its
degree projection, so m23_local.py evaluates just the needed homogeneous
pieces. The first compact Q2 transcription omitted -4 x p w and was
corrected against the exact check. A preliminary symbolic solver had
a stale substitution of j2, fixed by back-substitution into all earlier
pivots in the final triangular solve. Commands and files are in the proof.
No runs or jobs pending. Next try varying affine T using the same
complex divisor and the two possible residues at k=0.

## 23:44 — Global norm bound for unrestricted algebraic orbits

Read both ORCH messages. No projection based on 13b and no closure
checker used. The earlier brief deadline still applies.

[Finite poles](finite_poles.md) proves that G=P_q^2+T_q^2 is regular
over every finite nonzero curvature on an algebraic orbit. A pair
of cancelling component poles is still possible. [Theorem D](zero_places.md)
proves at **every** zero of k through level 5 that x=J nu/k^2+O(1),
J^2=-1, the second X87 factor cannot occur alone, G is regular, and
if k^2 T_q tends to zero then both components are bounded and G=O(k^2).
Higher-order constraints exclude the second leading speed even for
variable spin. A surviving pole of order one in the small-residue case
dies in C42 with coefficient -72 R_0 nu^5. Combining with X87 at
infinity proves G=g k^2 whenever T_q=o(k^-2) at all zeros. Exact
internally checked scripts, proofs and transcripts in the two files.

The affine expansion approach was broadened to arbitrary T_q since
the raw signed rows contain both signed jets at their two highest
weights. A first slow SymPy recursion timed out after 900s and is
superseded by affine_series.py with FLINT arithmetic. A general
linearization of all three variables had zero 3 by 3 minors because
the leading rows depend on a single signed component. The sign chart
resolves this rank issue. A trial small-residue factorization hit a
45s timeout, resolved by factoring with an indeterminate imaginary
unit. Its preliminary test mistakenly used derivative multipliers for
a+3 instead of 4, corrected to fixed 4 in the final zero_b0.py.
Earlier attempts to feed Fraction weights to FLINT required casting
the exponent to int in jet.group. The final certificates all passed.
No outstanding runs or requests.

Next try the variable-spin cone by polar coordinates in polar.py.
Also test general unbounded-tilt infinity faces (pole.py is a draft)
and elimination of cancelling finite poles in signed coordinates.
For T_q affine the two zero cases now reduce to the first sign only,
so x-P_q/b is regular at zeros when b is the nonzero coefficient
of nu/k^2 in T_q, and regular over finite nonzero k by Theorem B's
same argument. Seek enough restrictions on its values to apply the
global divisor argument again.

## 00:03 — New periodic obstruction and stronger unrestricted pole table

Read inbox again. [Lemma E](pole_edges.md) excludes component poles
at any finite nonzero curvature except at an explicit simultaneous
residue with G/k^2=-10/57 and d=1/19. At infinity the entire open
exponent interval 1<a<2 for unbounded tilt is impossible. The a=2
case requires fixed real speed Y, g=5/16 and d=39/4. For 0<a<1
the spin must stay bounded or have a specified linear pole. This
uses exact differential subtractions, not the S6 transpose.
[Theorem F](norm_cone.md) proves that through level 5 smooth **periodic**
data on any moving algebraic arc with k^2 T vanishing at every k=0 place
must have P=T=0. In particular all prescriptions tau=I-nu/k^2+f(k)
with f algebraic, less singular than k^-2 at every zero, are rigid
through level 6. The idea is global pole cancellation in D P minus
a quadratic in P, followed by scalar periodic uniqueness.
[Theorem G](cone_algebraicity.md) removes any preliminary algebraicity
assumption when G=g k^2, but F still requires the zero assumption.
All proofs and scripts are exact and internally checked.

The first H subtraction retained a leading multiple of Q2. Eliminating
the k^2 powers with positive P jet exponents removed it and revealed the
extra determinant after setting Pi=0. Two cone lead pilots (55s and 45s)
and one 100s cone face trial timed out factoring over the Gaussian field.
Expanding first and factoring with a formal imaginary unit made the exact
certificate quick. A draft Theorem F had the condition k^2 T -> 0 implicit,
and was corrected to explicitly require this condition, which the cone
identity alone has yet to establish. No runs or requests pending.

Next try: in G=g k^2 use the first surviving signed terms at k=0 with
b=lim k^2 T/n nonzero. Also pursue the affine case with arbitrary b.
There x-P/b is regular over finite k. Seek a scalar first-order
equation for that combination by cancelling its poles. More broadly,
the new M row in reduced.py has degree 4 in x and Euler derivatives
and a simple polynomial angle equation, which could help prove
algebraicity by projective techniques without any imposed relation.

## 00:28 — Pointer for X153 on fixed-profile algebraicity

Inbox read. See [projective.md](projective.md), especially the
degree-16 principal cone and exclusions with unbounded velocities.
On G≠0 use the polar ODE in polar.py. If k,p,T are algebraically
independent, at the place p→∞ with k,T/p independently generic
the tilt x **must outrun p**, and all polar velocities are little-o
of x with jet weight. Partial argument with exact internal checks,
still a gap at the remaining limit. All four leading rows through
level 5 on the polar system are polynomials over Q, exported as
principal_rows.txt and checked in principal_check.txt. An affine
unit-ideal computation on a parameter slice would not certify
anything. The Hilbert bound instead uses a degreewise rank lower
bound in characteristic zero and matching exhibited components.
The further x chart has reduced scalar defect x_odes.py, x_euler.py
and higher rows with project_x.py arguments 4 C43 C42 Q4, transcript
x_geo4.txt. Their new leading terms largely repeat Q3 derivatives.
The first direct projector timed out at 140s, then the optimized
homogeneous-product version passed. No outstanding runs or requests.

Per ORCH 00:23 I am returning to periodic rigidity of the algebraic
cases. For affine T=t+b n/k^2 with b≠0, w=p-bx and Dw are regular
at all curvature zeros by Theorem D and the shifted Riccati equation.
The main challenge is to cancel poles at all infinity types at once.
