# X133 · RegularWallMoving

**RegularWallMoving.proof is proved.** Both assigned gaps are closed in proof commit `0e2aaf4`. No mathematical GAP was found and the frozen statement needs no change.

## Moving amplitude

`moving_amplitude_eliminants` proves the requested positive-valuation polynomial relation. Its proof needs neither of the hypotheses on the distances from amplitudes 1 and 4, nor the nonvanishing assumption on the profile. When the amplitude residue is transcendental, those distances and the polynomial pivots are units. When it is algebraic, a complex constant representative gives a linear witness.

The normalized letters are `b=B`, `l=L/x`, `s=P/x` and `y=hF/x²`. The W11 and W30 equations determine the normalized velocities. Substitution into W31, including the second jets, gives the two factors F and G. On F, three weighted differentiations annihilate the quadratic profile. On G, the derivative of the four-variable factor is evaluated on its graph. In each case two more tangency equations give the triple to eliminate.

Integer Bézout multipliers eliminate y on F and s on G. This differs from X83's elimination of l. The F projection removes the factor `96(b−1)^4(l−2)^3`. The identity `E b=(b−4)(l−2)` and the nonzero residue derivative justify removing l−2. The G common factor depends only on b. The two remaining polynomials in l have coprime reductions at b=2 modulo 101, with the first polynomial retaining its degree. X111's specialization lemma therefore excludes a common root at transcendental b. This step works when l is algebraic over b.

The induced derivative of the amplitude residue must consequently vanish. X117's constant-amplitude theorem then forces b=4 directly. [Valuation argument](../../lean/QS/Proofs/RegularWallMoving.lean) · [F branch](../../lean/QS/Proofs/MovingWallF.lean) · [G branch](../../lean/QS/Proofs/MovingWallG.lean) · [Specialization](../../lean/QS/Lib/PolynomialChartSpecialization.lean)

## Exceptional wall

The permitted replacement `WallNormal.wall_normal_rows` derives False from the exceptional profile, residue amplitude 4, the two slope relations and the spin pole. It uses the regular point's original raw equations. Once the profile and residue slopes are known, the only nonvanishing constant this step needs is dl. The proof no longer needs a square root of hF, a separate eight-row hypothesis, or the old valuation cutoff.

Let I be generated in the valuation ring by B−4, L−4x/3, P−2x/3 and 1/z. Regularity makes each derivative an integral multiple of the element being differentiated, so the derivative acts on the quotient by I². In that quotient the products of any two normals vanish. Lean recovers five conormal equations from X124's checked C3, W11, W30, W31 and H03 expansions, then differentiates all but W31. The resulting nine columns are the three jet perturbations, the first and second derivatives of the two slope perturbations, and the two forcing terms β/(3z) and lGG·β/(3z).

The generated polynomial matrix and its scaled adjugate multiply to a scalar matrix. The scalar has degree nine in x/3 with leading coefficient 6140344320 for every hF. Transcendence of the centre residue makes it a unit. Thus the four generators lie in I². All four belong to the maximal ideal, and Nakayama's lemma gives I=0, contradicting 1/z ≠ 0. [Raw rows](../../lean/QS/Proofs/WallNormalRaw.lean) · [Conormal matrix](../../lean/QS/Proofs/WallNormalSystem.lean) · [Contradiction](../../lean/QS/Proofs/WallNormalContradiction.lean)

## Verification and reuse

The full `swarm/sw lean X133 lean/check.sh` passed on the proof commit. It checked 200 frozen-file hashes, found zero forbidden constructs, built the project and audited 19,489 declarations. Its statement table reports `QS.RegularWallMoving.proof   frozen   proved`. The theorem's complete axiom list is `propext`, `Classical.choice`, and `Quot.sound`.

The cluster kernel-checked both large G identities at `d99bc49` in 64 seconds with a job peak of 5.9 GB. Its compiled module was verified up to date in the lane worktree. The degree checks, both specialization arguments and the conormal proof built locally. [Cluster confirmation](INBOX.md)

The two generators record their source hashes, and all six outputs have replay commands and hashes in the Lean register. The integer-literal lint found 382 excess low-64-bit collisions among 18,363 distinct large coefficient magnitudes in the G projection, with up to 86 trailing zero bits. All other tables had zero excess collisions. The G check covers those coefficients in full. [Amplitude generator](../../lean/gen/moving_wall.py) · [Conormal generator and lint](../../lean/gen/moving_wall_normal.py) · [Register](../../lean/STATEMENTS.md)

Two reusable checks came out of the lane. One proves integer polynomial identities by successively evaluating beyond coefficient bounds. The other checks polynomial identities in any commutative ring with specified pairwise-zero coordinate products. [Integer identities](../../lean/QS/Lib/IntegerPolynomialIdentity.lean) · [Square-zero identities](../../lean/QS/Lib/SquareZeroPolynomial.lean)
