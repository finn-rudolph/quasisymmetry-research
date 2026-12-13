STATUS 23:15 | now: varying T_q, starting with affine torsion in k^-2 | since last: constant T_q implies Killing locally at level 6, new real moving level-4 arc fails level 5 | next: unify both known classes and constant torsion via zero-place expansions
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
