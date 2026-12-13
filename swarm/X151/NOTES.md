STATUS 23:02 | now: constant T via a divisor of P^2+T^2 | since last: Theorem A reduces any algebraic torsion-curvature relation to algebraic orbits at level 5 | next: exploit zeros of k and real signs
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
