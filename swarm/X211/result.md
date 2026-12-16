# X211 · Companion 25

**Proved except for 24 named lemmas.** At one real Taylor center, [the reduction in QS.ClockCurveExclusion](../../lean-pressure/QS/Proofs/ClockCurveExclusion.lean) deduces the frozen transcendence statement from 24, the increment clause of 19 and the obligations below. These 24 lemmas have whole proofs `:= sorry`. None occur in the new library files. The theorem is still open. I found no mathematical GAP and propose no frozen changes.

The final Lean commit is `c91114c`. I worked in worktree X211, leaving the vacuum project, frozen modules, generators and witnesses unchanged. The shared sync helper cannot lock this worktree's index from the sandbox. I committed the named files with the approved Git interface before calling `swarm/sw sync X211` and checked the worktree separately.

`SW_MEM_GB=4 SW_TIMEOUT=1500 swarm/sw lean-pressure X211 check.sh` passed at 08:18 EST on December 15. The incremental build passed all 10,914 jobs, the forbidden-construct scan returned zero hits and the axiom audit checked 36,353 declarations. The check permits named unfinished proofs during development. I compared its dependency list for 25 with the list below. They agree exactly. The audit marks both `QS.ActiveClockField.proof` and `QS.PressureRows.proof` proved. No large build or cluster request is pending.

## Method and places to resume

The reduction handles the two curvature cases of H, the first full-speed coefficients of all four scaled rows, the 3/2 cancellation, the comparison on the curve and the branch obstruction in P. See [the branch argument](#p-after-the-two-value-test) for the shorter proof. The main remaining work concerns ordinary and logarithmic place estimates, later fractional coefficients, and finite eliminations.

All names below refer to the new `ClockCurveExclusion*` modules in `lean-pressure/QS/Lib` unless a proof file is indicated. I used [the source map for companion 25](../../lean-pressure/statements/ClockCurveExclusion.md). None of these reductions require an analytic arc, moving the Taylor center, a sign convention on the first nonzero oscillator, or a restriction on the support of the quartic pairs.

### One center and both ends

* `Curve`, `Modes`, `Domain`, `Fourth` and the proof entry point use 24 at level six. I use the signed phase z with Dz = in z. The field E is the relative algebraic closure of ℂ(z) in the ambient Laurent series field. I only use 19 for the reconstruction increments in the zero argument. There is no dependence on 26 or 29.
* `Place`, `Power`, `Exact`, `Euler` and `Descent` reuse the valuation extension, order, residue, and differential estimates from MomentField and ActiveClockField. It is enough to test every rational-valued order on the ambient series field trivial on ℂ. A nonconstant element would have a pole by extending its own degree valuation. Thus an everywhere regular element is constant. Conjugation of coefficients exchanges the ends. A common principal part in z at every pole and its conjugate at every zero give the Laurent descent, including reality of the constant. The restriction of an ambient order to the curve can be trivial. No normal form or branch count enters this step.
* The local notation is K = k², x = −nσ, P = Dk/k, p = P+x, Y = T+n/K, A = Kx/n, G = p²+Y², F = f/2. I use the Laurent variable r z in full speed with r = −nκ/t, where κ is the leading k/z and t the leading Y/k. The two choices of square root for t require no change of phase.

### Logarithmic poles

* The H argument ends at `EndPlace.k_pole` in Proofs/Local. `Unit` treats unit curvature. At a zero the pilot estimates, `Leading`, `Scale` and `Shift*` force the regular signed shift x−jn/K and absence of the first pair. `Zero` and `Frame*` then use the triangular frame and the increments to prove both components of every allowed mode regular, impossible for the active pair. This includes the quartic inputs.
* The intermediate shift calculation differs from H §2. Write s = x−jn/K, j² = −1, (a,b) and (c,d) for the first two oscillator pairs. The subtraction in `ShiftPack` uses Q and C from the original packed rows and multiplier m = −22js+6b02/n+6I₂+3pp/n−11Ks²/n. The leading Q term is 2jn(a−2s³)/K. At weight four in s, C−mQ−16j DQ+12d gives j(56s⁴P−228s³Ds−28sPa+22nsb). Substitution of a ∼ 2s³ and nb ∼ −6s²Ds leaves −360js³Ds. The resulting order of d conflicts with the phase orders. The precise bounds are in `ShiftWeight` through `ShiftEnd`.
* `Jet*`, `Window`, `Leading*`, `Lift*` and `Fraction*` give the weighted coefficient tests. The same evaluation proof handles the first integral term and a fractional variation. It checks bounds on each monomial, interprets values and derivatives in the Laurent field and verifies the reduced polynomials by kernel computation. The leading profile uses Q and M. All four first coefficients Q,C,M,N are checked against the packed inputs, including the growing and opposite phases. This gives the amplitude coupling and the last profile identity of X152 J (1). No new input data or generated lists are needed.
* `MinorCode` and `MinorRoot` give a simplification of the indicial test. For an exponent s in (0,2), s ≠ 1, the Q,C and Q,M determinants alone suffice. They give
  `12g²+(16s²−40s+30)g+s²−s = 0` and
  `(64s²−320s+184)g²+(−32s²−72s+44)g−6s²+14s−32 = 0`.
  Eliminating g with s ≠ 4 gives
  `(s−2)(2s−3)²(5s−3)(4s²−8s+7) = 0`.
  The only possibilities are (3/5,−1) and (3/2,−1/4). The phase derivative ties the third variation z/k to P. In particular one never needs N for this pair of determinants.
* In `Below`, the smaller order of P−in and Y/k−t supplies the scale e below one. Both may vary. `ResidualTop` uses the least order of the three normalized errors in P, Y/k and z/k above one. The residue operation yields all coefficients relative to e.
* At order 3/2, M and the phase derivative give the vanishing coefficient of G+K. `SecondHalf` proves the bound after this coefficient. Use the exact Taylor eigenfunction η of frequency −3n/2 from ParticularAlgClock. Its square is z⁻³, so it is in E. Subtract a multiple of η from each error and repeat the test at the least order of the new errors. The same window works by allowing an arbitrary multiple of η in addition to 1/k only for orders strictly above that of η. This excludes any next fractional power before two. The Laurent conclusion for G+K does not need the 5/2 calculation.
* The remaining 5/2 test is shared. At d₀ = 25/12 and L = 7/6 its two equations specialize to the X151 pair 144W−59 = 432W+623 = 0. In the exceptional branches the Laurent identity and the first equation give 37d₀ = 119. Both deductions are in Lean.

### Comparisons on the curve

* The global reductions run through Proofs/Local, Mixed, Branch, Spin, Angular and Filters. `Cases` and `Profiles` compare the logarithmic alternatives with each other and with the ordinary table. `Chart`, `Full`, `Missing`, `Principal`, `Harmonic`, `Terms` and `Exceptional` implement the common parts, including the two mixed quadratics and the free constant of P (5).
* In Q with d₀ = 33/16, M already bounds Kx at ordinary zeros. At ordinary units F must be regular, so A² = 2KF−K²−1 bounds A there too. This makes A Laurent by `LaurentA`. It saves the separability argument on that branch.
* `TiltPole`, `Conic`, `Sinusoid` and `Spectrum` give the bounded-spin reductions and the exact sinusoid. In the divergent case `Affine`, `Refine*`, `Spin*`, `Double`, `Orbit*` give J1 and the orbit from J2 and J3 under the stated local estimates. The double root and the weak ordinary zeros need care. `WeakEnd`, `WeakRate`, `NullSpeed`, `MixedBound` and `MixedRate` use the affine expression for Kxp+nY and the norm identity at the weak zeros. This avoids carrying an extra bilinear test into J. The details of that reduction are in NOTES at 05:54.
* `Low*` and `Slow*` prove the final slow-spin test from the orbit and the specified b20 relation, by eliminating the odd square-root term and using the cubic. `Wave*`, `Forcing`, `Guards` and `Absent` give the two angular charts with their forced amplitudes. `Pull*`, `Rational`, `Param`, `Angular` and `Circle` pull back the formal identities to ℂ(X). One real elimination serves O, K and the full-speed case with no early pair. The remaining projections are isolated in Proofs/Elimination.
* A shorter argument in `Order` handles the remainder needed for J2 at full speed. Put q = k(x+in), X = k(q+2it). Given bounded errors in the two principal parts of K and G, the identities in `HalfTop` give k(nk+trz+tL) and k(Y−tk−t²(2−L)/n) regular. Differentiating the first bound gives k(k(P−in)−itL) regular. Now Riccati in `next_rate` gives k DX regular. Exact order of the derivative of a small function gives k(X−res X) regular. This yields the O(1/k) remainder in F directly. J1 then fixes the constant of K from the one in F. Only the comparison of the F residues themselves is left in `NoEarly.order_two`.

## Remaining proof obligations by file

The names below are in `QS.ClockCurve.Curve` except for the two `Rational` projections. Each theorem statement specifies its input assumptions. The remaining proofs involve local order comparisons and finite polynomial identities whose full verification exceeded this lane. All the local estimates concern algebraic formal series. The equations available via `Curve.rows` include Riccati and all ten reconstructed rows, including the quartic inputs.

### [ClockCurveExclusionLocal](../../lean-pressure/QS/Proofs/ClockCurveExclusionLocal.lean)

* `EndPlace.bounded_parameters` needs B1 and I §4 of X152, especially the exclusion at speed 3/4. Starting from the two signs from Riccati, force the growing sign and one of the speeds 1/2 and 1, with the stated profiles and oscillator support. The quartic harmonic tests are essential. The targets are `Half`, `Matched` in Cases, with profile pairs (Δ,C₀) = (0,1/12) and (−1/2,1/6) respectively. The regularity of F,G and the leading ratio p/x then follow from the proved bounded-tilt estimate.
* `EndPlace.divergent_rates` needs the divergent-spin balances in C and I §§1–3, including the slow-spin exclusion. The required full-speed conclusion is just the signed limit, matching orders of k and z and the nonzero leading term of Y/k. The other alternative is `Slow` with profile (3/2,7/2), first and quadratic pairs absent and both cubic pairs absent.
* `EndPlace.three_fifths` needs the 6/5 calculation of X151 J and X152 J §2. With g = −1 and first exponent 3/5, normalize the variation there to (6,5). Rule out all intervening noninteger orders, include the quadratic term at 6/5 and solve Q,C to obtain 2U−5V = 255 and U = −585/4. Substitution in M should give 224. No first-order forced change can be dropped without checking the weights.
* `finite_zero` needs X151 D at ordinary curvature zeros, transferred as in X152 J §1 when pair (1,1) is absent. In `Ordinary`, `ZeroOrd` asks for x−jn/K and Kp regular, with either (p−jY)/K regular or p,Y,G/K regular. The alternatives separate the strong and weak estimates needed for derivative control. A bound on G alone would leave the weak case open.
* `finite_unit` needs X151 C and E at ordinary finite nonzeros, with the J §1 estimates on forced additions. A possible ramified pole of x, p or Y has to be excluded.
* `first_zero` needs X152 M part 1, retaining the first phase in the zero charts, including the bounds on Kx and Kp and the 33/16 profile restriction when F has a pole.
* `first_unit` needs M part 2, retaining the first phase through the finite-place reduced tests and giving the profile 3 if F has a pole. Keep p,Y regular for d₀ = 26/3. The bounds on Kp at zeros and p,Y at units supply the derivative comparison in P.
* `ordinary_table` needs J §1 at a curvature pole with first pair absent and B and c21 zero, including the three linear rows of X151 J. See `Profiles.OrdinaryTable` for all four equations in Δ,C₀,d₀. The profile incompatibilities after the table are formalized.
* `ordinary_partner` needs L §1 and M part 3 with either of the early pairs present. In addition to the restrictions on the fast and linear profiles, two leading orders must cancel in G+K/2−F or G−20K/583 respectively, with F half the f of X152.

### [ClockCurveExclusionMixed](../../lean-pressure/QS/Proofs/ClockCurveExclusionMixed.lean)

These are the final mixed-pole lifts of L §3 and N. They take the Laurent identity with the common principal parts, the indicated quadratic on g, and an ordinary curvature pole. The detailed endpoint computations in `mixed.md` and `ordinaryfirst.md` still need the higher jets of the coupled ordinary and logarithmic expansions. The reduction to the two quadratics in `Profiles` and the global Laurent comparison precede them. Use the source notation W = nI₂, I = nI₄, D = L, F = n⁴, R = X₂, C = c12 here. The subscript on a row below denotes order after scaling.

* `fast_mixed` needs the fast ordinary solve and the log coefficients through order five with pair (1,1) absent. In `mixed.py` fix C and Z using the ordinary C equations and eliminate I,R,F via M₂,Q₃,M₃. The remaining M₄,M₅ and H₄,H₅ of (3) must give the unit ideal with the fast quadratic.
* `linear_mixed` needs the corresponding linear chart, with both signs of the second sine. Solve for F and the phase factor E from N₂ and agreement of the two I values. Check the unit ideal for M₃,M₄,H₄ with the linear quadratic for each sign.
* `fast_first` needs the fast lift with the first phase and N's two final quadratics. After parametrizing the Q₃ line, the M₃ pivot can vanish. The lifted M,H,Z minors of `matfast.py` must leave only 1560D²−6320D−18323 or 63844605D²+3801289070D+6428719931, including the norm of that pivot. Check both original systems as in `hfast.py`.
* `linear_first` needs N's linear lift with the first phase for both possible pole counts. After fixing F,R and clearing the E pivot in Q₃, the minors of M₃,M₄,H₄,Z₄,K₄ modulo the ordinary cubic must leave only 1193191D²−97221295D−127407800. Exclude the pivot root by the first pair and the conjugate by `hlinear.py`.

### [ClockCurveExclusionBranch](../../lean-pressure/QS/Proofs/ClockCurveExclusionBranch.lean)

* `Full.resonant_poly` needs the common constant term in the order-two comparison of P, giving the quadratic in L at g=−1 and vanishing second pair. In the scaled chart the combination is −15i N₂+2M₂+127Q₂−56C₂. The two-value deduction and the constant in P (5) are separate proved steps.
* `Expansion.half_rows` needs Q's order-5/2 lift in the log chart of `hfree.py`. It also serves X151 J without early forcing. After suppressing the 3/2 term as in `SecondHalf`, pass the integer order two and exclude any intervening fraction below 5/2. With U₃ = 1, V₃ = 4, use Riccati, Q,C for X₅ = −8, U₅ = 24W/5+5L−32d₀/5+317/30 and V₅ = 24W/5+12L−12d₀/5−164/15. M,N should give 12W+10L−7d₀−2 = 108W+6L+33d₀+80 = 0. When G+K is Laurent its 5/2 coefficient V₅/8−U₅/2+1−L/2 must vanish. Lean derives the contradictions with the exceptional and unforced profiles from those equations.
* `Common.rational_A` needs Q's order-two comparison for X₂ and the descent to rationality in the finite nonzero case d₀=3.
* `Common.multiple` needs Q's count of the multiple zeros and the residue calculation at d₀=33/16, with the first oscillator retained.
* `Common.residue` needs Q's one-pair and two-pair calculations at d₀=3, above K=4I₂².

### [ClockCurveExclusionSpin](../../lean-pressure/QS/Proofs/ClockCurveExclusionSpin.lean)

* `NoEarly.order_two` needs the common real order-two coefficient in X151 J after J1. In the source coordinates with P = 2−L use ΔV = (P−1)ΔX/2 and ΔU = PΔX/2 from J1. The Q,C differences are proportional to (4P−9)ΔX and (54Pg+5P−88g−7)ΔX. In the signed chart the desired residue of n²F−topF is 2g(L−1)−gX₂. Reality requires the corresponding comparison with conjugated coefficients. The error beyond the constant and the corresponding K residue follow separately in `Order`.
* `Slow.estimates` needs X151 J's first and second lifts for r=−2/3 and the corresponding noninteger exclusion. Its outputs are the b20 relation and the two `SpinTop` estimates. The orbit construction and the final slow cubic contradiction after these estimates are proved.

### [ClockCurveExclusionFilters](../../lean-pressure/QS/Proofs/ClockCurveExclusionFilters.lean) and [ClockCurveExclusionElimination](../../lean-pressure/QS/Proofs/ClockCurveExclusionElimination.lean)

* `Half.filter` needs A §§4–5 for 1/2 in the sinusoidal solution. Keep the (3,1) phases and the forced (4,2) input. Use H, D₃, C₄₃[2,1], C₅₂[4,0] as in A §4.1, eliminating x = n² and u = I₂/n as in §5. The two degree-30 eliminants must have monic gcd A²+9/4 for the mean A.
* `Matched.filter` needs A §§4–5 for 1 with (2,2), (3,1), (4,2) allowed, concluding A²+1. Use F, C₄₃[2,1], Q₅[−4,0], Q₅[0,0] of A §4.2 for the degrees 144 and 236. Removing u here requires proving I₂ ≠ 0 first. Both filters require the actual last harmonic rows. In particular the P5 witness rules out discarding those rows.
* `Rational.complex_elimination` needs the finite projection in O, `angular.py`. Extract the Q and C harmonics through 2 and 5 using H≠0. Eliminate c12 and n I₄ at the means at 5 and 4 with pivots 4 and −1. Verify that the fourteen equations left generate the unit ideal in g+t,gt,D,R,H. This is stated entirely over the rational function field.
* `Rational.real_elimination` needs O's real projection from `pull.py` and `real.py`. The pulled rows have degrees 2,5,8. The exceptional pivot Z=0 and the six minors on its complement both matter. For the row ordering of `regular.md` the determinants use rows 0481, 0485, 0123, 4567, (8,9,10,11), 0145. Use pairs (0,1),(0,5),(2,3),(3,4) in this list and verify the final resultant gcd up to a unit, m⁵⁹(4m+1)⁶¹. This test also serves K and the full-speed unforced orbit.

## Suggested division of work

1. Separate the logarithmic balances of C and I from the two final harmonic filters of A. Both need the actual forced rows. H and the reduction of the bounded case to the sinusoid are already available.
2. Treat ordinary zeros, units, and poles as distinct tasks. Share the zero and unit calculations with M early, keeping the first oscillator as a parameter wherever possible. Keep the two ordinary pole charts separate in the subsequent mixed calculations.
3. For the next fractional lift I would start with 6/5. A possible approach is to replace η by the Taylor wave q at −3n/5, so q⁵ = z⁻³. Subtract the first multiples of q. Up to orders strictly below 6/5 the products of two such terms can still be discarded. The proof of `Fraction.Has.mul` will need the bound on q² divided by the test term in place of the current bound on kη. At 6/5 keep the constant, q and q² coefficients and hide the 1/k term. The q² coefficient of a product now includes the product of the q coefficients. For Y/k, the iteration D+P has exactly this extra term in the last coefficient. In this chart Dq is an exact multiple of q. This extension of `JetCore` remains to be verified.
4. The two rational projections in O have independent interfaces in Proofs/Elimination. These could proceed without further work on orders, even while the mixed and exceptional tests are outstanding. The four mixed projections need additional local coefficients and a treatment of branch degree. The argument for P below handles the branch obstruction after the two-value test. Q may allow a related simplification.

## Branch calculations

### P after the two-value test

`Full.no_double` uses `Rates`, `TwoLines` and `Ramification` to avoid proving all-order uniqueness and counting embeddings. The only order-two input from P is the two-value test in `resonant_poly`. The identity (5) was proved in `Full.clean_free` but is no longer needed in the branch argument.

Work at g = −1 with the first pair present and the second absent. Write V for **scaled** V = n²(K−F+iA), and star for coefficient conjugation on the Taylor field, so z* = 1/z. K, F, A and both V and V* are regular at all ordinary places by `Full.clean_free` and `Clean.A_ord`. The following argument also needs DK and DA regular there.

* From M part 1 retain Kp regular at ordinary zeros of K and from M part 2 retain p,Y regular at ordinary units in this profile. Thus DK = 2Kp−2nA is regular. At ordinary units use DA = 2(Ap+Y)+2n(K−F). At an ordinary zero, A²+1 = K(2F−K) has order at least that of K. Apply `derivative_comparison` to obtain regular D(A²+1), hence regular DA since A is a unit. This compares orders in a single finite differential field containing the two elements and z, using the exact order of DK from MomentField.
* Put W = (V−2g)/z. At zero W is regular by the O(1/z) estimate on V*−2g at infinity from `TopTwo.partner`, transported by star. At infinity the two possible L values fix two pairs (r,L) by `Coeff.first_common`. In either case

  W = a z + b + O(1/z),   a = 2g r²,   b = 4g(L−1)r.

  This error bound follows from `FullAt.integral` at g = −1, the regular error for F and V = 2n²(K−F)−V*. If both a values agree, W−a z is regular everywhere, hence b is common. The amplitude fixes r(4/3−L) since D₀ = 10/3. Together with b this fixes r and L. We may assume both possibilities occur and a₁ ≠ a₂.
* The product (W−a₁z−b₁)(W−a₂z−b₂) is regular everywhere. At infinity one factor is O(1/z) and the other is O(z). Thus `regular_const` gives a constant H. It is nonzero, since otherwise W would equal one fixed affine expression. Completing the square yields

  W = q(z) + c R,   R² = P(z) = (z+e)² + H/c²,

  with q the average affine expression, c = (a₁−a₂)/2 and e = (b₁−b₂)/(2c). P has two distinct roots α,β. Set T = z R*. Then T² = (1−conj(α)z)(1−conj(β)z). The radical terms in V and V* are c z R and conj(c) T/z² respectively.
* At any nonzero root α use `zero_place` on z−α. This gives an ordinary place with z tending to α. Since 2R DR = P′(z) i n z has unit right side there, DV has a pole. DA is regular, so DV* also has a pole. Hence T must vanish there. If β = 0 this already implies |α| = 1. If both roots are nonzero, the roots are invariant as a set under reciprocal conjugation, so |αβ| = 1 and T² = conj(αβ)R². Comparing squared leading terms of DV and DV* now gives |α|⁶ = 1. In Lean, use R DV and R DV* with the same nonzero limit, and compare to R* DV* by the displayed square relation.
* At this ordinary place DK and DA are regular while DV has a pole, so DF has a pole. Differentiating 2KF = K²+A²+1 forces K to vanish. Thus A² tends to −1. But both radical terms vanish and the remaining Laurent terms of V,V* take conjugate values at α on the unit circle. Therefore A = (V−V*)/(2in²) has a real limiting value. This is impossible. No extension of the reality involution to a chosen branch is needed.

### Q at d₀ = 3

This alternative is **unformalized**. For `Common.rational_A`, try clearing the pole with K−K₀ where K₀ = 4I₂². Retain the limit K → K₀ at a pole of x from M part 2. K and G are already Laurent by `LaurentKG`.

* At ordinary zeros A is regular by M part 1. At an ordinary unit where x has a pole, P = DK/(2K) is regular and G = p²+Y² is regular, so Y = O(x). Riccati gives Dx/x² tending to one. Hence if differentiation loses θ in order then ord x = −θ. Since DK is regular and K−K₀ has positive order, the exact power rule gives ord(K−K₀) ≥ θ. Thus (K−K₀)A is regular everywhere ordinary.
* Still perform Q's X₂ test with K,G fixed, to give a common constant in A at infinity. The X₂ coefficients in Q,C are 2g(1−8g−d₀)/3 and g²(7−38g−6d₀)/4. They cannot vanish together here. Write A = A₀ + E where A₀ is the common polynomial through this constant and E = o(1). Then p = P+nA/K = O(1/z), and Y has fixed leading term −grz/n. From Y² = G−p², take Y₀ = a z+b+c/z by matching z²,z,1 in G and choosing this leading sign. Division by Y+Y₀ gives Y−Y₀ = O(1/z²).
* By `Dx` and `DK`,

  DE = B + (2P+n(A+A₀)/K) E + 2(Y−Y₀),

  B = 2P A₀ + n A₀²/K + n(K−1/K) + 2Y₀ − D A₀.

  The multiplier of E is 2p−nE/K = O(1/z). Since DE is small, B is small. B is rational in z and common, so B = b₁/z + O(1/z²). This implies DE = O(1/z), hence E = O(1/z) by `derivative_exact`. Substituting once more gives DE = b₁/z + O(1/z²), so E = −b₁/(in z) + O(1/z²) by the same lemma.
* Consequently (K−K₀)A has common principal part at infinity. It is real under star. `Phase.laurent` now gives rationality, and division by K−K₀ is legal since DK ≠ 0. This would reduce Q to finite jets as well. The final one-pair and two-pair contradictions are still needed.
