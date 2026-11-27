Last updated 2026-11-27 02:11 by X45

# X45 result — the g₀ edge at 65521

For a nominal stage-11 characteristic-zero counterexample at a place over 65521, assume g∈m, the M40 low jet (levels 3–5) is integral, and h,s are units. Then **κ,W₂∈m**, where κ=15W_x at g=0 and W₂ is the quadratic coefficient of W along the symmetry line. This is a one-prime CLAIM deduced from the exact valuation proof and the finite-field unit results in strata.md. The ordinary h=g=0 corner is also excluded on its explicit rank and slope locus. Low-jet poles, the higher-order zero, and the exceptional parameter corners leave the full W11ALL lift open.

## D1. Valuation theorem

theorem.md proves the original bounded-stratum lemma and gives the finite-order passage from nominal potential equations to a stage-10 witness. The free-zero representative is obtained within the stage-9 affine family and the five necessary functions descend to it. All 40 Cartesian rows were reduced from exact Q arithmetic and agree with native M40 at 65521. The 12 stage-10 rows have denominator LCM 5760, are jointly affine in high coordinates, and give the exact five shear identities. The g-coefficient of the normalized fifth equation uses Ω evaluated at g=0. audit.txt, compare10.txt, rank.txt and rank_intrinsic.txt record the independent comparisons and the exact augmented minor. The proof and new identities are internally checked and await referee review.

With κ a unit the proof first gives v(g²e7_1)=0 and v(P₅)≥v(g) using the existing Z₀ CLAIM at 65521 (98b7cf3a). The former v(ge7_1)≥0 stratum is excluded by Z₀. The P₅-unit exclusion follows independently by comparing the valuations of the two terms in the affine fifth equation. For all unit h,s, including κ∈m, the 14-row minor gives integral divided coordinates U,V and a 12-coordinate integral complement. The fifth equation adds the necessary condition res(U)res(P₅)=0.

## D2. Stratum status

| Stratum | Result at 65521 |
|---|---|
| R1, κ∈m, W₂ a unit, bounded lows, h,s units | **Closed (CLAIM).** The κ=0 residue splits into U=0 and P₅=0. The former is the DOUBLE unit. For the latter, the affine minors and a fourth-jet pivot project to an algebra of length 138. Imposing the remaining equations kills it, and the pivot-zero patch separately gives a unit. |
| R1, κ,W₂∈m | **Out of reach by reduction alone.** Both projected wall systems contain the explicit family e3_3=0, e4_4=h³s. Full native stage 10 has a positive-dimensional unguarded fibre at (3,7). A strict closure or one higher conormal obstruction is needed, with κ/g and the next W coefficient among the data. |
| R2, κ,h,s units and bounded lows | **Closed (CLAIM).** WALLPK excludes the forced P₅=0 residue on the projected stage-9 and four-function system. The normalized fifth equation determines the additional first-order residue P₅/g. |
| R3, only e5_1 poles, κ,h,s units | **Reduced to a finite test.** The EC9 g=0 equations plus P₅=0 with hsκ inverted suffice. On this chart P₅ is affine in e3_1 with κ as a unit pivot. The sample at (3,7) is a unit, and the global native test is unfinished. |
| R3, core poles or κ∈m with a low pole | **Out of reach in the tested charts.** The unit bound for U/e5_1 is lost at κ∈m. A pole in any of the five EC9 entries requires a leading-coordinate chart and relative orders. No branch census was obtained. |
| R4, h,g∈m, s a unit | **Ordinary open closed (CLAIM).** There is a second high direction with e7_5=s. Adjoining the divided g-column multiplies the 12-minor by 60. An F₄ slope supplies the remaining pivot. The residual unit on the ordinary open was computed by inverting s, κ, 24e3_3−1 and 32e3_3−1. Rank, slope and κ exceptions need separate charts, as do poles in the low jet. |
| R5, s∈m or parameter poles | **Named and priced.** The intersection with the s₀ edge needs the alternative e7_0 section, its native rank calculation and relative orders of g,s. Parameter infinity needs a chart rescaling the parameters and low jets together. These are outside the bounded-low method used here. |

The cluster logs were checked for the expected hashes, complete [1] outputs, characteristic 65521 and solver settings.

| Unit | Input SHA-256 | Engine and resources |
|---|---|---|
| WALLPK g16, 30668865 | 9c1d5fdab0a86cf22318c922b8f58d4e07faf935016eb98a61523395089e8768 | msolve master-spr 0.11.0+dev, -g 1 -l 44, 52.68 s, 4.2 GB |
| DOUBLE KU2ndW2 g16, 30669864 | 247de1fd167514f4d86f1d88edbb02aaa013ce34e1b7d12cece055cb68896067 | msolve master-v3 0.11.0+dev, -g 1 -l 44, 4.65 s, 0.27 GB |
| R1 KP ordinary after finite projection, and L₄=0 | 7b14634c36f78fa632c50726a5f3690bda43187f6d3107cfe745c88615ed2f37, 96e70ee8c7a217a12e214596cb05618de307dd205ef703e8f9e1cfdca4ad4025 | msolve master 0.11.0+dev, -g 2 -l 2, at most 0.3 s and 0.09 GB |
| R4 ordinary open | 411c96f0408dd8fe766599dddf5940a0932aa1348c3f7464dfdb6112d224af02 | msolve master 0.11.0+dev, -g 2 -l 2, 11.5 s, 0.90 GB |

The strict contractions of the EC9 and I83 charts at (3,7) both hit 58 GB. No finite-fibre length was returned. The remaining FIBRE jobs and the redundant WALLPK, DOUBLE and HCORNER variants were cancelled. The three-jet affine projection of R2 crashed in msolve and the native two-parameter single-pole test timed out. One-step divisibility of the native e5_1 numerator by P₅ fails in EC9 even at 65521. All local runs ended, and no cluster job is pending.

## D3. Transfer to the h₀ edge

For h₀∈m, g₀,s₀ units and integral independent qexp coordinates, specialising the raw W11ALL rows yields the native h₀ plane at 65521. transfer.txt checks 85 matching rows and one duplicate after stripping g₀ powers and scalar units. The known native h₀-plane unit d8c90967 applies, so ordinary reduction replaces the characteristic-zero (T2) step on this integral stratum. Jets with raw poles and double parameter corners still need separate arguments.

## What this says about the structure

The stage-9 rank change at κ=0 is resolved by the same 14-column divided minor as the simple-zero case. The cases left on that bounded wall are dictated by higher-order vanishing of W and the presence of a whole finite-field family, rather than by a loss of the divided rank. At a lone e5_1 pole with κ a unit, the residues of ge6_2/e5_1 and g²e7_1/e5_1 are −κ/30 and κ²/900. Both I83 scaled high coordinates still have the e5_1 pole. One extra g power bounds both. After projection to EC9 the three leading pole equations repeat P₅=0, suggesting that further independent obstructions must come from the constant or next-order part of the equations. This last inference concerns the single-pole chart.

## Next steps

1. For the global simple-zero single-pole test, remove the redundant slopes and eliminate e3_1 using the κ-unit pivot. Use the remaining five EC9 equations after substitution to check the finite-field projection. If nonempty, recover the gz terms in the bounded obstructions. Generation is seconds. The full native test was unfinished locally, so price the projected system before asking for more than one modest exact cluster solve.
2. For the higher-order zero, start the transverse calculation along e3_3=0, e4_4=h³s. Compare the strict residue of κ/g and the first new W coefficient with the next witness obstruction. The family makes a larger computation of the same unguarded ideal uninformative.
3. For the exceptional h-corner use the two rank-factor charts, the vanishing-F₄-slope chart and the κ chart. The next structural unit would need to control the valuations of hη and the remaining shear amplitude. For the s corner begin with the alternate native section.
4. If prioritisation still needs a branch count, calculate valuations in the generic finite algebra at one fixed (h,s), for example via multiplication operators and Newton polygons, before expanding to other pairs. The two strict contractions at 58 GB price the failed method only. Core-pole exclusion itself needs leading-coordinate charts regardless of the sample count.
