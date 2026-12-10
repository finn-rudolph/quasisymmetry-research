# X119 — quadrupole-free arcs

| Frozen statement | Result | Lean proof |
|---|---|---|
| `QZeroOfHierarchy` | Proved from its four stated hypotheses. | [QZeroOfHierarchy.lean](../../lean/QS/Proofs/QZeroOfHierarchy.lean) |
| `QZeroJets` | Proved. | [QZeroJets.lean](../../lean/QS/Proofs/QZeroJets.lean) |
| `QZero_witness` | Proved by an explicit smooth helical vacuum field. | [QZero_witness.lean](../../lean/QS/Proofs/QZero_witness.lean) |

## Hierarchy and jets

The field-to-jet composition follows M156. On an open interval where the quadrupole vanishes, every iterated derivative vanishes at each point. The profile partial derivatives are real. The imaginary determinant entry of `profileConstants` can be replaced by zero when constructing the real constants because `jetVal` never reads that entry.

For the jet theorem, write $h=h_F$ and $d=K\bar g-\bar K g$. The level-two ODE and $d\ne0$ give constants $A,B$ with $g=AK+B\bar K$, $\bar A=-A$, and $h=A^2+B\bar B$. The ratio $z=\bar K/K$ has derivative $d/K^2\ne0$, so its image on a nonempty open interval is infinite. These facts follow by differentiating Wronskians. [QZeroOscillator.lean](../../lean/QS/Proofs/QZeroOscillator.lean)

Put $C=\bar B$ and suppose $B\ne0$, so $C\ne0$. Substitution gives three polynomials in $z$ that vanish on its image. For the mixed degrees of W11 use $d=K^2(C-2Az-Bz^2)$. Each polynomial is identically zero. Six coefficients suffice. [Checked row identities and coefficient comparison](../../lean/QS/Proofs/QZeroPencil.lean)

- Degrees 1 and 3 of C3 give $A(\omega_F-4)=0$.
- If $\omega_G\ne0$, degrees 0 and 6 of H03 give $4A\omega_G+4\omega_F-17=0$ and $4A\omega_G-4\omega_F+17=0$. If $\omega_G=0$, degree 1 gives $4\omega_F-17=0$ directly.
- Thus $\omega_F=17/4$ and $A=0$. Degree 2 of W11 now gives $2BCh=0$, contradicting $h=BC\ne0$.

Consequently $B=0$, $g/K=A$, and $(K\bar K)'=0$. This replaces X73’s conic case split and Bézout argument. The proof uses only C3, H03 and W11, and differentiability supplied by the ODE. It uses reality of $h_F$ and conjugacy of the field variables. The coefficient obstruction allows complex values for the other profile constants.

The [generator](../../lean/gen/qzero_pencil.py) reads the frozen integer rows. Its output is checked in Lean as three symbolic polynomial identities using `Expr.value_zero_of_check`. Regenerate with `SW_CORES=4-7 swarm/sw run X119 lean/gen/qzero_pencil.py`. The generated file has SHA-256 `f6d0087634c6160254e05b6654f4ccd126fc9c4ceb0f43a4d2130301382056e6`. Its largest integer literal in the coefficient tables, including indices, has absolute value 380. [Generated coefficients](../../lean/QS/Data/QZeroPencil.lean)

## Helical witness

Take $p=3/5$, $q=4/5$, and cylindrical coordinates on the half-space $x>0$. The potential and screw generator are

$$
  \chi=p\theta+qz+pq(q\theta-pz)\log r,\qquad
  u=p(-y,x,0)+q(0,0,1).
$$

The harmonic functions $q\theta-pz$ and $\log r$ have orthogonal gradients. The proof verifies the Cartesian derivatives of $B=\nabla\chi$ and all pair equations directly. [Field and vacuum equations](../../lean/QS/Proofs/QZeroHelicalField.lean)

Along $\sigma(s)=(\cos(ps),\sin(ps),qs)$, $B=u=T=\sigma'$. With $n$ the outward radial unit vector, $DB=-p^2(T\otimes n+n\otimes T)$ along the axis arc. Its restriction as a bilinear form to the normal plane is zero, so the quadrupole vanishes in every Bishop frame. At $s=0$, $W=4p^5q\ne0$. The pointwise flow-box theorem gives a profile, and openness yields a nonempty subarc inside its domain. This constructs the requested special case of M126 Lemma 6.1(iii) using elementary functions. [Axis derivative and pair](../../lean/QS/Proofs/QZeroHelicalAxis.lean) · [Profile and witness](../../lean/QS/Proofs/QZero_witness.lean)

## Scope

No gap found in the assigned source arguments. No changes proposed to the frozen statements. The earlier English witness notes describe its then-open status. The general helical existence theorem with prescribed higher multipoles is outside this lane and was not pursued.

## Verification

The repository check ran as `swarm/sw lean X119 lean/check.sh` and returned `PASS` on proof commit `1c7a0a7`. It checked 200 frozen hashes, found zero forbidden-construct hits, built the project, and audited 9,572 declarations. All three assigned proofs have only `propext`, `Classical.choice` and `Quot.sound`. The assembled `QS.QZero.proof` still inherits exactly `QS.Hierarchy.ResidualSeries.cubic_rows` and `QS.Hierarchy.ResidualSeries.quartic_rows` from the separate hierarchy lane. This is an internal kernel check.
