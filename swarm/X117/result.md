# X117 · Regular places, R20 K4b

All four frozen theorems remain conditional. The lane reduced X113's 18 distinct local admissions to 12. Five inherited steps now have proofs from their row inputs. The three inherited slope cases now follow from a single elimination with two outstanding raw-row transfers. The moving-wall proof also uses the separate frozen `EightRowsAreFour.proof`, which the axiom audit reports as proved.

| Frozen statement | Outstanding local lemmas | What was checked here |
| --- | --- | --- |
| `RegularSlope` | 2 | The supercritical C₃ transfer and the full differential elimination, including the endpoint and the zero speed pivot |
| `RegularBoundedCentre` | 6 | X113's velocity and valuation deductions carry over |
| `RegularSubwall` | 2 | The three first-order row identities, their strict valuation bounds, and the use of only the four chart rows |
| `RegularWallMoving` | 4, including the two shared polar transfers | The constant-amplitude case, both equations at amplitude one, and the slope and profile at amplitude four |

## RegularSlope

The bounds on x and tz have complete proofs. For the varying-centre bound on tz², the two outstanding lemmas are `slope_trace_face` and `slope_mixed_face`. They assert the explicit W₁₁ and W₃₀ residue equations respectively, on the entire chart ν(tz²) < 0 and with the βtz term retained. They need evaluation of the frozen field and mixed rows over the valuation ring, with a remainder of positive valuation. The generator recovers the expressions from X78, but a leading-weight computation alone does not establish either transfer. The corresponding `slope_radial_face` is checked from the frozen velocity equation by scaling the two quadrupoles to residues +1 and −1. [SupercriticalFaces.lean](../../lean/QS/Proofs/SupercriticalFaces.lean)

This replaces `interior_mixed_face`, `singular_pivot_face` and `endpoint_mixed_resultants`. Write X for the centre residue, y = h/X², b = res(βtz)/X², l = L/X and p = P/X. Two times C₃ plus W₁₁ gives 13p = 5 − y − 5b. Substitution in C₃ and W₃₀ gives the two rate derivatives. Differentiation gives a constraint linear in l. Its first two derivatives yield polynomials of degrees five and seven in b after eliminating l. Lean checks both polynomial implications even where the coefficient of l vanishes. At y = 0 the polynomials are coprime, and the degree-five polynomial retains its degree. For h ≠ 0, transcendence of X implies transcendence of y, so X111's specialization lemma gives the contradiction. The same coprimality deals directly with h = 0. No W₃₁ input is required. [SupercriticalElimination.lean](../../lean/QS/Proofs/SupercriticalElimination.lean)

## RegularBoundedCentre

These six inherited lemmas remain open. The missing calculations concern ideals in the valuation ring and must also apply at ramified places. The slope face calculation above does not supply these congruences. [Bounded-centre proof](../../lean/QS/Proofs/RegularBoundedCentre.lean)

| Named lemma | Missing step |
| --- | --- |
| `bounded_leading_profile` | Treat varying S = c+d in the leading mixed cubic and recover the profile from the radial rows, including h = 0. |
| `bounded_mixed_cubic` | Transfer the factored mixed cubic to the quotient by t. |
| `bounded_trace` | Transfer the trace equation for P = D(c−d) to the quotient by t on the determined profile. |
| `bounded_transverse` | Identify the first radial and mixed coefficients after dividing each combination by t. |
| `flat_radial_order` | Verify the error ideal after the three successive flat radial and trace substitutions. |
| `flat_mixed_order` | Show that the mixed row is −32β³t³ modulo t⁴ when c−d and its derivative belong to t² times the valuation ring. |

## RegularSubwall

For B = tz², n = L−2x and μ = min(νn,νB), take the quotient of the valuation ring by the ideal of elements of valuation strictly greater than μ. Products B², Bn, B·Dn, n² and B times the residue trace error vanish there. The C₃, H₃₀ and H₄₀ identities in that quotient give the three rows of X113's matrix on (n,Dn,B). Its determinant −128x³ has valuation zero. This proves the inherited `subwall_linear_forms` from the even remainder estimate and closes the implication from both remainder estimates to the frozen conclusion. [Row identities](../../lean/QS/Proofs/SubwallLinearization.lean) · [Valuation proof](../../lean/QS/Proofs/RegularSubwall.lean)

The two shared admissions specify exactly the outstanding row-to-face computations. The subwall uses the four chart rows built into `RegularChartPoint` and has no dependency on `EightRowsAreFour.proof`. [Polar transfers](../../lean/QS/Proofs/RegularPolarFaces.lean)

| Named lemma | Missing step |
| --- | --- |
| `even_polar_remainder` | Prove the integral remainder for C₃, W₃₁, H₃₀ and H₄₀ is divisible by B/z. This precision is used in the strict cutoff quotient. |
| `other_polar_remainder` | Prove divisibility by 1/z after removing the common spin factor of W₁₁ and W₃₀. At unit B the same statement covers the other wall rows given all eight row equations. |

## RegularWallMoving

With differentially constant amplitude b ≠ 0,4, W₁₁ and W₃₀ give explicit expressions for y = h/X² and u = DL/X² in terms of b and l = L/X. Here X ≠ 0, DX ≠ 0 and h ≠ 0 imply Dy ≠ 0. Differentiating the expression for y shows Dl ≠ 0 and gives (l−2) times a quadratic in l. Its coefficients are differential constants. Differentiating twice forces all three coefficients to vanish, contradicting their coprimality. This replaces `constant_amplitude_gcd`, works over enlarged fields of constants, and also excludes b = 1. The separate X113 route at b = 1 is now checked as well. Its `unit_amplitude_faces` follows from W₁₁, W₃₀ and W₃₁ and supplies the two equations required by the existing Bézout identity. [Constant amplitude](../../lean/QS/Proofs/ConstantWallAmplitude.lean) · [Unit amplitude](../../lean/QS/Proofs/ExceptionalWallFaces.lean)

At b = 4 put n = 3L−4X. W₁₁ gives 6Dn = n(2X−n), and C₃ expresses n²−20nX as a quadratic in X with constant coefficients. Three differentiations remove those coefficients and give n times a quartic. If n ≠ 0, that quartic and its derivative have a common root. Specialization at X = 0 preserves degree and gives coprime polynomials for h ≠ 0, contradicting transcendence of X. This proves `four_amplitude_slope`. On n = 0, coefficient comparison in the three radial rows C₃, H₃₀ and H₄₀ suffices for `four_amplitude_profile` at arbitrary nonzero h. [Slope at four](../../lean/QS/Proofs/ExceptionalWallSlope.lean) · [Profile at four](../../lean/QS/Proofs/ExceptionalWallProfile.lean)

Beyond the two shared transfers above, two wall-specific admissions remain. [Moving-wall proof](../../lean/QS/Proofs/RegularWallMoving.lean)

| Named lemma | Missing step |
| --- | --- |
| `moving_amplitude_eliminants` | On the two open factors for varying b, derive a nonzero polynomial in b from the differential equations and check the cleared denominators. X83's eliminations over ℚ(b) have not been transferred to Lean. |
| `wall_normal_rows` | Identify the nine scaled first-order rows at amplitude four with the determinant matrix, including the forcing column. Prove their errors have valuation strictly above the cutoff. |

## Verification and handoff

The full `swarm/sw lean X117 lean/check.sh` passed on proof commit `3d07795`, including the frozen hashes, project build and axiom audit of 9,697 declarations. Its four frozen-statement dependency lists match the table above.

Proof commits are `ef446a0` and `3d07795`. The slope generator replayed successfully with the assigned cores. It checks source SHA-256 `200fa19e366b9c7f9053661effbc2bb3e2b959fa994250eea0ca6065b42135a7` and bounds every nonzero integer coefficient when emitting each polynomial. The generated table has SHA-256 `71e104b1c019153ece13bde6170cb66fc5235b9cc6cfe37a95fa860ce326f3f0`. [Generator](../../lean/gen/supercritical_slope.py) · [Registered data](../../lean/QS/Data/SupercriticalSlope.lean)

The stopping condition was context usage. No mathematical GAP was identified and no frozen statement change is proposed. The proofs and generator have been checked internally. An idea left unpursued for the two supercritical transfers is to use A = tz and r = 1/(tz²). Then 1/z = Ar and t = A²r, with A integral and r of strictly positive valuation, including the endpoint. The exact logarithmic equations DA = A(P−L) and Dr = r(L−2P) preserve the ideal (r). A frozen-row calculation in these coordinates could certify the required remainders.
