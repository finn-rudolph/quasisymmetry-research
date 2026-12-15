# X207 · Uniform high modes at zero pairing

**Proved** [`QS.zeroJoin_high_modes`](../../lean-pressure/QS/Proofs/ZeroJoinHigh.lean) at `c6b897a`. The statement is unchanged. For each sufficiently small fixed radius and either side, the cutoff is chosen before the tolerance. The width may depend on the tolerance. The estimate holds for every allowed bound, slab point, Cartesian index and nonzero integer mode with absolute value at least the cutoff.

There are no remaining proof obligations in this lane, no GAPs and no proposed changes to frozen statements. The changes in the pressure package are confined to `QS/Proofs/ZeroJoinHigh*.lean`. No fixed mode proof, witness or generator changed.

## Verification

The targeted build passed. Importing `QS.Proofs.ZeroJoinHigh` and `QS.Proofs.ZeroJoinHighGeometry`, I ran `#print axioms` for the target, `QS.Meridian.High.Join.tests` and `QS.Meridian.High.Uniform.cartesian`. All three report exactly `propext`, `Classical.choice` and `Quot.sound`. The target type also matches the original text through the end of the conclusion.

`LEAN_NUM_THREADS=1 SW_MEM_GB=4 SW_TIMEOUT=3600 swarm/sw lean-pressure X207 check.sh` passed on the final Lean sources. It checked 35,686 declarations and marked both `QS.ZeroPairingJoin.proof` and `QS.ZeroPairingJoin_witness.proof` proved. The 50 declarations using `sorry` elsewhere in the build are outside this lane.

## Route and reusable results

I used X197's meridional inputs and the eight variables of [X155's calculation](../X155/determinant.md), with a different argument for uniformity. In the links below the prefix is `QS.Meridian.High`.

1. [`Uniform.power`](../../lean-pressure/QS/Proofs/ZeroJoinHighUniform.lean) gives a stronger bound for the three scalar modes. Let $F$ be the slab amplitude. There is a cutoff $k$ such that the modes with $|n|\ge k$ and $n\ne 0$ have magnitude at most $F^{1+1/(k+1)}/|n|^2$ for all sufficiently small widths. Failure would give a sequence of bad frequencies tending to infinity and points approaching the join. Three angular derivatives force these frequencies to grow more slowly than every inverse power of the amplitude. The zero-amplitude case is separate.
2. Divide by $F$ and work with all mixed $T,X$ derivatives along the sequence. Take the ring with growth slower than every inverse power of $F$, modulo quantities bounded by some positive power. The exponents can depend on the derivative. The errors vanish in this quotient. [`Directions.nonflat`](../../lean-pressure/QS/Proofs/ZeroJoinHighCore.lean) lets us cancel a coefficient when even one of its derivatives has nonzero limit. This avoids a node estimate and the full angular polynomial.
3. In [`Rows.vanish`](../../lean-pressure/QS/Proofs/ZeroJoinHighReduction.lean), put $\lambda^2=i n$ and $h=1/\lambda$. Take the span of the scaled state over coefficients with converging jets, allowing cancellation by nonflat multipliers. The fast row and cyclicity improve stability under $hP$ to stability under $P$. The slow observation then places all eight generators in $h$ times the span. Eliminating one generator at a time gives zero, since adding $h$ times a bounded coefficient preserves nonflatness.
4. [`Point.first`](../../lean-pressure/QS/Proofs/ZeroJoinHighFirst.lean) uses M191's Krylov formula. Flatness would force pitch and shear to vanish in the domain of all mixed jets. In the notation of [X155's geometry](../X155/geometry.md), $2N\rho$ is then quadratic in $\rho^2$ with tangentially constant coefficients. The normal equation kills the leading coefficient as a full jet, so its flux derivative also vanishes. A second coefficient comparison would give zero curvature jet. This avoids the signed-area step.
5. [`Point.second`](../../lean-pressure/QS/Proofs/ZeroJoinHighSecond.lean) uses the tangential fraction field and just the first two orders of the slow observation. The shifted rows give $3(\dot G)^2-2G\ddot G=0$. A nonzero $\dot G$ would give a fraction $-2G/\dot G$ with derivative one. Analyticity in magnetic time, removability at denominator zeros and a nonzero return time exclude it. Both ratios would therefore be constant. At a maximum of strength, (24) forces $k=t=0$, hence all tangential derivatives of curvature vanish. This contradicts compactness and analytic propagation. This step uses strength variation from the primitive phase.

The proof establishes the required finite jets without a numerical bound on their orders. The stronger power gain is existential as well.
