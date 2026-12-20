STATUS 16:40 | now: row 6 near vertical slopes | since last: O.4 and fixed rows proved, slopeG_lt and slopeG_gap at f20df35 for X321 | next: solve and assemble body

# X322 · fixed nonzero modes

The cutoff is 20:43 workstation time. Use rules/lean/PROOF_LANE.md and
lean-pressure/README.md. X322 worktree, cores 4-5, 4 GB. Only cached targeted
builds via swarm/sw lean-pressure X322. Read INBOX.md on status changes.

**No GAP in M321's statement.** The five amplitude fields are y,d,Pd,P²d,σ_a
in the reference frame and its unnormalized rotation direction. The finite
sum and the five simultaneous bounds agree up to a factor five. Moving the
chart azimuth multiplies the coefficient by a unit phase independent of flux.
G.4 and C.4 bound both the mode and its transverse derivative of the source
difference by the allowed error (evaluated at τ = ξ). This accounts for
the change of σ. No other change to (25) is needed.

Merged X321 through f5caeeb in 3d2c2a5. M319 and X321 separately added
FlatFrontierMeridian.lean. Preserved M319 and moved X321's module to
FlatFrontierVelocity.lean, changing its import in FlatFrontierAnglePeriod.lean.
Coordinate the name on the next merge. Build log in lean-pressure/scratch/start.log.

Route under test. Solve the periodic Pu and Ph equations for fixed n by
the shear bound on the monodromy (J2 and S.5), with loss ξ⁻¹ even at
resonance. Then (26) gives Xσ on active components. For the unbounded
slopes, the first derivative of the source is already controlled. Compare
two points with a strict increase of normalized phaseG. Take the smaller
as base, since the transfer adds a nonnegative square. This can avoid
the reflected-arc part of O.4 and the three coefficient jet identities.

**16:20.** INBOX read. Merged the new rule at b5ac638. One hour for a
resistant step, return to any named obligations, reserve the final 20 min
for end checks. Merged X321 through 85188b4 including G, S.1–7 and O.3.
The Meridian/Velocity name issue is resolved. No GAP. Checked through
9d0bb91 (cached builds of FlatFrontierFixedNormal, ...Tangent and their
ancestors). Active/Strength through Derive are being tested. The queue
currently takes 1–2 min per command.

The periodic inverse works. See FixedCircuit, FixedPitch, FixedAdvance.
Use the coefficient at the J2 aligned pitch to show the derivative of
the advance ∫ a ω is nonzero, a = d.scaleT. When the integrating factor
lands at 1 it crosses simply, giving an O(ξ⁻¹) inverse for Pu and Ph at
**every** level for fixed nonzero n. In particular neither the pointwise
Pu pivot nor a jet argument distinguishing alignment of bounded slopes
is necessary. With K = Y₀ + E, u,h = O(K/ξ). The X derivative of Py
together with dm(Xy) gives Xσ = O(K/ξ), using S.7 to bound X(H u)
on the active levels and the zero source jet elsewhere. Apply the same
periodic inverse to the differentiated Pu to get Xu = O(K/ξ²). This
bounds all of the scaled six-vector by O(K/ξ²). The abstract proof is
FixedSystem, estimates of all amplitudes from the two meridional
derivatives of σ by System.finish. The physical projections are
FixedStrain/StrainRows, FixedProjection, FixedTerms, FixedNormal,
FixedTangent. FixedPressure gives Ph. FixedInactive covers isolated
inactive levels too. C's global quadratic estimate suffices for all
remainders here.

Large slope plan. The earlier simple two-point idea misses the cross
term with Xσ on dephasing. Use three points from O.4 at the two vertical
limiting directions. On b² ≤ 1/ξ, b²|σ| ≤ K/ξ anyway. On b² > 1/ξ,
O.1 row 6 divided by μ⁸ gives the three source jets at the base bounded
by O(b⁻⁸ K/ξ²). Thus b²|σ| = O(K/ξ), without row zero or elimination.
The angular derivatives follow from S.4. X321 has a continuous model
for the coefficients at 6c62f19. Use it after merging. O.4: take arclength
at the join, derive (22c) by differentiating a TS, obtain ℓ k from
differentiating Nρ=U/b along T off the turns, then extend. The fact
(Tρ)² = c(x)/(xΦ−A²) and J1's simple turns give an autonomous second
order equation, hence reflection. Alternatively the determinant alone
follows by ruling out G+j²=Cj+D at the minimum of G (x maximal). A
maximum of (j−C/2)² forces j′=0 there and then j″=0 since j′ is a smooth
function of x, impossible since G″≠0. Prove j nonconstant via (22c).

**16:40.** INBOX read. No GAP. Merged X321 through 6969768. Derive and
all of O.4 checked with no new obligations. For X321, commit f20df35
has (22a,b) and the uniform gap, FlatFrontierFixedGap.lean, namespace
QS.FlatFixed.Shell. For any u,v with squareR d u < squareR d v, use
s.slopeG_lt hv hG hk hθ hp h (any p ≠ 0) and s.slopeG_gap hv hG hk hθ h
(uniform for all unit p). Obtain s : Shell d from shell_exists hv hJ hC
hjet hG. The pointwise formula for slopeC and all first jets are there too.
Unlike X321's E2a the fixed argument has no control of a third source jet,
so uses all three samples.

O.4 at 6378892. FixedAxis traces the gradient. Shell applies J1 and Shape
gets ℓ k by differentiating b Nρ = K − P x/2 on S₀. Reflect uses simple
turns to differentiate the first integral for x, ODE uniqueness for the
arclength reflection, and a maximum to compare the periodic primitive
at the turns. Rate uses the first flux jet and level map for Φ₁ and
differentiates xΦ = xb² + A². Primitive and Polynomial derive (22c),
Turns rules out vanishing on a whole arc by interpolation of that quadratic.
Rank proves the exact determinant and both end_rank and aligned_rank.
Matrix now uses the shift in X321 FlatFrontierDephase.lean, simplifying
the extension of the phase differences to the closed semicircle.
