Last updated 2026-11-27 15:28 by X51

# X51 result

**M93's finite \(g_0\) edge at 65521 is covered.** For raw nominal stage-11 points with \(hgs\ne0\), \(v(g)>0\), \(h,s\) units and bounded M60 core, D0 and D1 combine with 00066630, 00f9e6e1 and their residue hypotheses to give a pointwise exclusion. This is CLAIM grade at the lift prime. The dictionary and the new identities carrying the valuation steps are exact over Q and internally checked.

- **D0.** The five retained M60 variables are polynomial triangular coordinates on EC9, with a polynomial inverse over \(\mathbf Z[1/6][h,g,s]\). Four formulas read directly from the low line Taylor coefficients. The cubic real coefficient \(nr_3\) is rewritten using \(E_{5,001}/12\). The derivation and the complete disjoint partition of \(v(g)>0\) are in `theorem.md`, with `dictionary.py` and `dictionary.txt`.
- **D1.** The remaining single pole with \(\kappa_6\in\mathfrak m\) closes for both residues of \(g e_{5,1}\). A1 is a plane unit. A2 forces \(\overline{e_{5,1} P_5}=\bar W_2=0\), then projects into X48's three exact residue graphs. The two vertical graphs close. On F the integral tangent and order-two tests close the \(R\)-unit chart, the rank divisor off the tangent-zero locus, and the three pivot charts of the tangent-zero locus. The proof, finite assertions and commands are in `pole.md`. Singular slice controls cover the A1 system, A2 guards, the regular F case, both vertical graphs and the binary pencil projection.
- **D2.** The \(h,g\) corner with \(s\) a unit and bounded lows reduces to \(e_{3,0}=e_{3,2}=e_{3,3}=0\) in the residue. The exact quotient \(h\eta\), where \(\eta=e_{7,5}/s\), and the two \(g\)-chain coordinates give the rank and the residue units elsewhere, including the \(1/8,1/24,1/32\) scalar strata and their intersections with \(4e_{3,3}s=3e_{3,0}\). The units are CLAIM at 65521. `corner.md` lists every case and the further equations for the rank-13 locus.
- **D3.** `pricing.md` records the sample component decompositions for B, C2b, D and E in both cores. F's \(e_{3,1}\)-end is nonisolated in both. The first transverse columns do not raise rank at the sampled points, including a sample meeting all five M60 charts. The measurements are generator-level CLAIMs at 65521.

## Failed presentations and unfinished work

The ten-row order-two projection on F was nonunit on the plane. The larger projection closes it. For the rank divisor, a direct full-plane primary decomposition and a Singular evaluation of all matrix minors timed out. Finite residue-field evaluations with verified parametrizations suffice for the three guarded rank-divisor cases. The direct finite-direction binary pencil at \(K_\infty\) ended by SIGSEGV at 1.79 GB. The resultant and coefficient-minor projections close all its charts. The unrestricted C1 residue solve ended by SIGSEGV at 1.80 GB. The targeted C1 residue tests cover the full-rank strata and leave the rank-13 locus described above.

All local runs have ended. There are no pending cluster requests.

## What this says about the structure

Exact within the indicated models, singular low or high coefficients at the finite \(g_0\) edge enter the necessary rows through a few integral products. The pole parameter \(t=1/e_{5,1}\) turns X48's bounded tangent into an integral tangent divisible by the appropriate order at \(z=\infty\). Its vanishing reuses the two base factors \(D,A_1\) already encountered in X48. The common linear row on that locus survives the pole, and two pivots using the \(Z=g e_{5,1}\) column complete the cover. This explains why the pointwise closure can use exact residue tests without reconstructing the full characteristic-zero M60 core. The rank-13 \(h,g\) locus and the absence of first transverse rank at the sampled jet-infinity corners remain unexplained beyond the identities and measurements in `corner.md` and `pricing.md`.

## Next steps

1. **C1 rank-13 locus.** Keep the remaining affine high amplitude and append \(F_4,H\). Derive integral ratios involving \(h,g\), \(4ds-3a\) and the coefficient of that amplitude, including the case of cancellation in the \(F_4\) slope. Run one slice with \(s=7\) and a symbolic \(s\)-test of the resulting residue charts. Estimate 2–4 hours on four local cores for the derivation and initial tests.
2. **C2a.** Find first-pole charts for the \(h\)-pivots at levels 4–5 with bounded core. Use the divided high matrix from D2 and retain simultaneous poles. Estimate one local session before pricing the remaining finite systems.
3. **Corners of the remaining M93 items.** Follow the boundary sections in `pricing.md` with relative-order charts in the parent B4, B1 and B3 campaigns. The suggested first B4 probes use 16 cores and 64–192 GB for a few hours each. The full W11ALL lift also needs the unsettled edges and their characteristic-zero conditions.

