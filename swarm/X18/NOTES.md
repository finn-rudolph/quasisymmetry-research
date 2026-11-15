# X18 memory

Status: active; initial protocol/source audit and exact rank implementation.

Read in order README, SEARCH_INSTRUCTIONS, MISSION; then X15 result/theorem,
geometry/rank sources, M19 result/theorem/cart machinery, X7/X10/X5 results,
and the relevant referee sections. All writes stay in X18; root alone syncs.
Python runs only through `swarm/sw run X18`, no network/packages.

## Structural issue being resolved

The mission's phrase "symmetric = u Killing" needs a normalization caveat
for the full M19 one-system. A symmetric equilibrium with Killing generator K,
B cross K = grad psi and p=P(psi) has u=P'(psi)K, C=P'I,
D=I_psi (I=K.B). Thus nonconstant P' gives nonzero strain without magnetic
asymmetry, even on U. X7/X10 use *strong* QS for the literal-Killing claim.
The rank-family argument must include these ordinary symmetric profiles,
or explicitly restrict to strong QS. This is an analytical finding under
independent derivation; the complete proof is being written.

M19's stream-transfer formula is proved, but its FULL transfer rank at
zero strain is only a sampled CLAIM, unlike the vacuum theorem. We will not
silently promote it to a general lemma.

## Work split

- root: independent exact linearization of M19 Cartesian equations, modular
  minors at rational pressure seeds, theorem and final audit.
- symmetry subagent: symmetric-family parametrization/dimension, including
  pressure reparametrization.
- tails subagent: exact finite-tail family and constant-rank prerequisites.
- seeds subagent: rational axisymmetric and helical MHS seeds on U.

An initial axisymmetric rational seed is available with C=1,D=0 and
u=(-y,x,0), B=(x-y/R^2,y+x/R^2,R^2/2-2z),
p=-R^4/8+z R^2, centered at (1,0,0), with constant pressure shifted away.
This is provisional until every equation and U guard is checked exactly.

Next: implement exact Jacobian and certify seed ranks, then match the
kernel dimensions against the actual symmetric-plus-tail family. Finite
jets will not be called fields, and no outcome is yet established.
