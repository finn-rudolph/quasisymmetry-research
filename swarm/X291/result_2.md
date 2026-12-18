# X291 ordinary curvature poles in statement 25

PAUSED at the 04:41 EST ORCH instruction pending cluster diagnostics. No mathematical GAP found. No proposed change to any frozen statement. All changes to ClockCurveExclusionLocal are confined to the two requested proof bodies and imports. All new Lean files have prefix QS.Lib.ClockOrdinaryPole. The work preserves (N), the frozen sources, the data modules and the main JOBS register at integration. No new generated family, memory-specific partitions or file-size splits.

## Status per target

* `ordinary_table` has a complete source derivation, pending the cached targeted build and axiom read. `Comparison.table` uses the steep exclusion and the fast second- and third-order equations. `Table` gives all three linear possibilities from the leading comparison, the absent first pair and the given profile equalities.
* `ordinary_partner` also has a complete source derivation pending those checks. `Comparison.partner` proves a stronger statement. It uses `Full` and no early-mode assumption. In fact only one logarithmic profile equation is used. `Cancel` proves the fast cancellation with coefficients (−1/2,1) and the linear one with (20/583,0). Lean's F includes the factor 1/2 relative to the f in the paper.
* No `sorry` or custom axiom in the new sources at 775864c. The seven earlier diagnostics in Variation and Probe were addressed and the cluster reached State and the indicial applications. Other outstanding obligations in ClockCurveExclusionLocal belong to other lanes and are outside these two derivations. The axiom report must still confirm the dependency closures.

## Proof map and departures from X151 and X152

All references below omit `QS.Lib.ClockOrdinaryPole`. The two existing kernel comparisons are now used directly. The provisional Pending module is gone.

1. In Order through Edge use P = Dk/k and δ = D/P. The limit of δf/f is ord(f)/ord(k). For regular f the limit of δf is zero. This uses the finite field and ramification results. Estimating with the two potentially distinct scales of P and Y makes the leading analysis uniform. Q and C suffice to exclude spin growing faster than both scales by a combination proportional to X(13a+5b).
2. In Profile through Linear strip the weight-five part of M using Π. The combination N + 4b M in packed normalizations eliminates the first oscillator and rules out the intermediate slopes. At b=1 it gives precisely the three roots of Linear.Options. Under the logarithmic profile, the negative bounded-spin root would require 50z² + 2z + 16/27 + 4B²/9 = 0 for real z = −(Δ+1/2)/3. This avoids the first-order reduced B comparison on that branch.
3. In Signed through Combo use X290's signed substitution q = p − jY. If k²/P ≪ q ≪ P the two factors from Q exclude the whole interval. On the k²/P scale use N − 4(b−2)M on the two leading equations. A nonzero residue of the stripped term forces b=2, exactly where the multiplier vanishes. The determinant with Q and C is 432 b³(3b+2)(5b+2)(7b+4)(11b²+28b+8). This avoids the larger reduced-row calculation for steep poles.
4. In Gap through State use q=1/k, X=xq, V=Pq, U=Yq and δq=−q. A normalized jet fᵢ=q^(i+1)D^i f has successor V((i+1)fᵢ+δfᵢ). At a fractional exponent t the leading variation of δ is multiplication by −t. The simultaneous lift adapts X242's MixedPolePolynomial, Gap and Lift. The oscillators have no first fractional correction by their evolution equations. The lift and the evaluation of the packed input rows are reusable for arbitrary depth and nonzero initial spin.
5. For fast poles, IndicialRoots and IntegerRows use N₁ to get V₁=0, then Q₂ and N₂ to get X₁²=−n²/2 and (12Δ+7−d₀)n=12X₁B. Reality gives B=0 and d₀=12Δ+7. Riccati gives X₂=2rn². The next comparison is M₃ with the odd profile entries zero. For positive linear poles, in the same normalization, N₁+8rM₁−4X₁M₀ removes both occurrences of the first oscillator. Subtract the Π contribution and use Q₁. The remaining factor is −24 X₁ r² (331576 r⁴+29216 r²−197). At r²=5/583 this forces X₁=0 and then B=V₁=0. This needs no reduced B equation or amplitude assumption.

## New divergent calculation for review

In DivergentCode and DivergentRoots take r²=−3711/57904 and s²=119795/57904, where V₀=X₀=r, U₀=s and d₀=177/4. If a,b are the variations of X,V at exponent t, the Riccati equation gives b=(1+t)a. The two remaining indicial equations have determinant proportional to

```
r t (t+2) (t+3) (143492 t³ − 2805516 t² + 16999595 t − 32205205).
```

The cubic has no rational root. After homogenization, its only zero modulo 29 is (0,0), impossible for a reduced numerator and denominator. Thus the joint lift gives integral jets through order six. The coordinate q differs by a constant factor from the z of X152 ordinary.py.

DivergentJets, Data and Profile feed the actual coefficients of Q₂, C, M and N into DivergentPlan. Only the original packed inputs and the stripped Π term are needed. Take the real part of the logarithmic profile to express 108 C₀ as 116 Δ² + 68 Δ + 23 − 116 B². Solve M₀ for the first cosine. At each positive order solve Riccati for V, Q for X, C for U and the oscillator equations for the four phase coefficients. The pivot for X can still involve the same-order spin on its right side. The substitution rules are applied in that order.

The real part of N₁+8rM₁ is a nonzero constant times n B. After B=0 the other component determines c₁₂ in terms of b₂₀, and M₁ determines b₂₀. Solve M₂ for I₄ and M₃ for the second cosine. The only other projection is N₃ after these substitutions. Projection checks the support of both polynomials in a decomposition A+rB before using conjugation, so there is no assumption of real oscillator residues. Compare X152 firstplaces.md part 3 and ftilt.py, which use the extra A₄₂ and reduced B rows.

Write E=Δ, W=n I₂, H=1/n⁴ and L=b(0)/n³ for the first sine. N₂ expresses W²H through E. The imaginary component of N₃ gives a relation linear in W after that substitution. Eliminate L from M₅ and M₆ by cross multiplication with M₄. At order six also multiply by W² to remove the bare H. Reduce W²H in each result. The order-five equation is now linear in W, the order-six equation quadratic. Eliminate W by the N₃ relation. The resulting polynomials in E have expected degrees 8 and 11. The last step in DivergentPlan is a pseudo-remainder descent to a nonzero constant. No division by W or a polynomial pivot. Eliminate proves each operation preserves vanishing. DivergentSound and DivergentCheck are the soundness argument and direct kernel calculation. This route needs fresh review.

For the orchestrator at restart or after compaction, follow AGENTS.md including swarm/ORCH/WORKING_MEM.md, repository rules, lean/README.md in full, the pressure guide and current user decisions.

## Targeted verification and handoff

The following cluster jobs belong to ORCH. There is no running local command in this lane. No local Lean during the X229 audit, package audit, clean build or comparator. No new generated material retained. The local scheduler declined an optional Python replay of the packed inputs with status 75 on low available memory. It did not start. Do not treat this as evidence. The scratch exploration using X152 ordinary.Lift motivated the elimination order. The formal direct calculation is the intended check.

* At ec40c7a job 33370357 passed LinearCheck and at c5a4959 job 33392397 passed ComboCheck, both with only propext, Classical.choice and Quot.sound. Both matching modules were installed. SignedCheck had passed locally in the previous turn.
* At f97370e job 33393920 reported seven errors in Variation and Probe. Fixed in e9f2289. The first attempt on that pin, 33395651, had an unset path before starting Lean. ORCH resubmitted as 33396372 and reported State passed. Three ring failures in IndicialRoots at lines 54, 61 and 103 came from norm_num splitting a product. Restored the products at 4570e53.
* ORCH submitted 33397525 on 4570e53 in lean-pressure with the command below. This pin precedes the final divergent source application. The earlier IndicialCheck and current integer verdicts should be taken from the stripped job logs as ORCH provides them.

```sh
lake build QS.Lib.ClockOrdinaryPoleIntegerRows QS.Lib.ClockOrdinaryPoleIntegerCheck QS.Lib.ClockOrdinaryPoleIndicialRoots QS.Lib.ClockOrdinaryPoleDivergentRoots QS.Lib.ClockOrdinaryPoleEliminate QS.Proofs.ClockCurveExclusionLocal
```

The next pin 775864c includes the unchanged direct check of aff4399, the final data and both applications. Use that pin if prerequisite results permit. If Eliminate and DivergentCode pass first, the large calculation alone can run with `lake build QS.Lib.ClockOrdinaryPoleDivergentCheck`. With matching cached dependencies in lean-pressure the final commands are

```sh
lake build QS.Lib.ClockOrdinaryPoleDivergent QS.Lib.ClockOrdinaryPoleDivergentCheck QS.Proofs.ClockCurveExclusionLocal
printf '%s\n' 'import QS.Proofs.ClockCurveExclusionLocal' '#print axioms QS.ClockCurve.Curve.ordinary_table' '#print axioms QS.ClockCurve.Curve.ordinary_partner' | lake env lean -j1 --stdin
```

At the next resumption read the latest INBOX and the stripped diagnostics. The direct calculation is the first test of this route. If a checked equality reduces to false, inspect the first affected row and pivot. If a new nontrivial obligation persists, isolate it as a named theorem. The required guards are in DivergentJets.Inputs. The immediate consumer is Divergent.exclude via Divergent.incompatible, then divergent_false in Corrections. Original inputs remain untouched.

Explicit named git commits via the approved Git interface precede each `swarm/sw sync X291`. The sync helper cannot write the shared index lock in this worktree sandbox and then reports nothing new to commit. A separate approval request for the helper was automatically rejected in the previous turn with “approval request failed”. The named commits themselves succeeded.
