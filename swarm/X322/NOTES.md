STATUS 17:19 | now: DONE | since last: 1e9e566 fixed theorem and E2b checked with only standard axioms, affected roots build | next: independent review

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

**16:53.** INBOX read. No GAP. FlatFrontierFixed builds at 5fa1827.
#print axioms confirmed just the three standard axioms for derive_system,
Shell.samples_rank, recovery, weighted_sigma, common_bound, chart_X_norm,
and sorryAx as expected for FrontierRows.exists_model (X321), body, fixedModes.
No new obligation. This is a working checkpoint. Next try to remove the
dependency on the unproved R model entirely for fixed frequencies. X321 is
working on E1 before R and plans to supply R by 19:31.

Independent fixed route. Write M=∂m, X=∂ψ, c=−ℓ/a (a=scaleT), Q=pivot
and f=−c Q. The projections of (4) give Xy−c M d from y,d,u,h, and
Xd−f σ from y,d,u. On active large slopes set a larger budget
W=b_r²(K/ψ+b_r |σ|), where K is the original budget and ψ b_r² ≥ 1.
Thus it covers K/ψ² (Xu and Xh by differentiated periodic transport),
M^j σ through j=3 and M^j Xσ through j=2 by the exact phase. Extend
Error to all derivatives, bound H u and pressure remainders with all
jets on active levels. The target is Z=X²σ+c² M²σ with Z,MZ,M²Z=O(W):
M X²y=X² M y. From Py, X² M y=Q X²σ modulo M^≤2 bounded. From Xy and
Xd, X²y=c f Mσ modulo M^≤3 bounded. To obtain M^≤3 Xy, use X Py with
M^≤2. Recover M^≤4 d from M^≤3 Xy. M^≤3 Xu and Xh follow from X Pu,
X Ph. Use classes closed under all smooth coefficients (Linear and
Accepts, extended under each derivative). M²σ=t σ with t from the
exact phase, order b_r². Thus M² Z=t Z modulo O(W), using M²X²σ=X²M²σ.
The three O.4 samples applied to t Z have limiting row equal to the old
one times a nonzero factor. After dividing by μ⁴ and using O.3 this
gives b_r²|σ| ≤ C (K/ψ+b_r|σ|), so absorb when b_r is large. This
would replace the use of R without duplicating any high-frequency proof.

**17:15.** INBOX read. No GAP. Finished the direct proof above. The
fixed row and O.4 no longer depend on FrontierRows.exists_model, even
transitively. At 3066df4 both body and fixedModes and all 19 selected
helpers passed #print axioms with propext, Classical.choice, Quot.sound
only. Merged X321 through 741c754 to include the new Shell.pressure_ne
and extracted principal symbol. The new FlatFrontierFixedSlope imports
the principal symbol directly. X321's shared O.3, the triangular transfer,
remains in use, including the phase unit and constant modulus. The old
FixedSix has been removed. No X321 target uses it. No change to
BodyEstimate or any frozen file. In FlatFrontier.lean only the status
of E2b in the overview has changed. Check this line on the X321 merge.

The proof map is at the head of FlatFrontierFixed.lean. Relevant
commits dbfcc7d (constraint), 4cc8b32 (active remainder jets), 5aad0c4
(differentiated constraint) and 3066df4 (normalization and absorption).
The allowance is b³(K/b+|σ|) where this time K already includes ψ⁻¹.
End checks on a6fbe35 are in progress. The old time limit is 20:43,
but no named obligation remains in this lane.

**17:19.** INBOX read. End checks complete after a final simplification
of the derivative closure in FixedSystem. Lean at 1e9e566. All four
affected roots built. The fixed theorem, fixedModes and flat_fixedModes
have just the standard axioms. See result.md for the method, axiom
audit and inherited obligations. No GAP or new named obligation.
