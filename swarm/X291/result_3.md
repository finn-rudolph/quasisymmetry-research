# X291 ordinary curvature poles in statement 25

## Correction to result_2.md

My projective test modulo 29 was false. I tested the affine line and overlooked the point (1,0). Since 143492 = 29 · 4948, every pair (a,0) vanishes modulo 29. I rechecked the full grids and switched to **31**. The kernel now verifies all 961 pairs and the passage to reduced numerator and denominator in `Series.cubic`. I also cleared the odd power of r in N₂ before extracting its constant pivot. Both corrections are local to this proof. No GAP found in the cited natural-language sources. No frozen statement change proposed. The earlier reports are preserved as history.

## Status per target

* `ordinary_table` uses the steep exclusion and the fast second- and third-order equations. The three linear entries follow from the leading comparison, the absent first pair and the given profile equalities. Its derivation does not use either divergent test.
* `ordinary_partner` uses those calculations, the bounded linear comparison and the divergent exclusion. Only one logarithmic profile equation from `Full` is used. In particular neither early-mode assumption is needed. The fast cancellation has coefficients (−1/2,1) and the linear one (20/583,0). Lean's F includes the factor 1/2 relative to the f in the paper.
* No `sorry` or custom axiom was added to any new source. Unassigned local statements with existing obligations are outside the two derivations. Edits to ClockCurveExclusionLocal are confined to the two requested proof bodies and imports. All new Lean files have prefix QS.Lib.ClockOrdinaryPole. No new generated family, memory-specific partitions or file-size splits. (N), the frozen sources, the data modules, the shared signed input and the integration JOBS register are unchanged.

PAUSED pending ORCH job 33403263. The two direct equalities `Divergent.frac_verified` and `Divergent.verified` are written as `by decide +kernel`. Their kernel verdicts, the unconditional build of ClockCurveExclusionLocal and the final two root axiom queries remain outstanding. There are no local runs in progress. Resume with the fresh INBOX diagnostics or the supplied cache as applicable.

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

The cubic has no rational root. After homogenization, its only zero modulo 31 is (0,0), impossible for a reduced numerator and denominator. Thus the joint lift gives integral jets through order six. The coordinate q differs by a constant factor from the z of X152 ordinary.py.

DivergentJets, DivergentData and DivergentProfile feed the actual coefficients of Q₂, C, M and N into DivergentPlan. Only the original packed inputs and the stripped Π term are needed. Take the real part of the logarithmic profile to express 108 C₀ as 116 Δ² + 68 Δ + 23 − 116 B². Solve M₀ for the first cosine. At each positive order solve Riccati for V, Q for X, C for U and the oscillator equations for the four phase coefficients. The pivot for X can still involve the same-order spin on its right side. The substitution rules are applied in that order.

The real part of N₁+8rM₁ is a nonzero constant times n B. After B=0 the other component determines c₁₂ in terms of b₂₀, and M₁ determines b₂₀. Solve M₂ for I₄ and M₃ for the second cosine. The only other projection is N₃ after these substitutions. Projection checks the support of both polynomials in a decomposition A+rB before using conjugation, so there is no assumption of real oscillator residues. Compare X152 firstplaces.md part 3 and ftilt.py, which use the extra A₄₂ and reduced B rows.

Write E=Δ, W=n I₂, H=1/n⁴ and L=b(0)/n³ for the first sine. Use r N₂ to express W²H through E. The multiplier r clears an odd power r⁵ introduced by q=1/k. The imaginary component of N₃ gives a relation linear in W after that substitution. Eliminate L from M₅ and M₆ by cross multiplication with M₄. At order six also multiply by W² to remove the bare H. Reduce W²H in each result. The order-five equation is now linear in W, the order-six equation quadratic. Eliminate W by the N₃ relation. The resulting polynomials in E have expected degrees 8 and 11. The last step in DivergentPlan is a pseudo-remainder descent to a nonzero constant. No division by W or a polynomial pivot. Eliminate proves each operation preserves vanishing. DivergentSound and DivergentCheck are the soundness argument and direct kernel calculation. This route needs fresh review.

For the orchestrator at restart or after compaction, follow AGENTS.md including swarm/ORCH/WORKING_MEM.md, repository rules, lean/README.md in full, the pressure guide and current user decisions.

## Targeted checks

Earlier cluster jobs 33370357 at ec40c7a and 33392397 at c5a4959 passed LinearCheck and ComboCheck respectively with only propext, Classical.choice and Quot.sound. Both are directly reused. Job 33397525 at 4570e53 was stopped after four failures. It built IntegerCheck and IndicialRoots, and ORCH installed the matching artifacts. All 24 reported diagnostics are addressed. The tested pin 0f788ea covers the direct check and its dependencies. The latest proof pin 246fd2a adds only the explicit use of Complex.ext in DivergentProfile, downstream of the direct check.

Local commands use the prefix below from the worktree root. The command paths in each Lake command are relative to lean-pressure.

```sh
LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock swarm/sw lean-pressure X291 lake ...
```

The corrected Cubic, Eliminate, IntegerData and DivergentCode built locally. The cached incremental checks for IntegerRows, DivergentPlan, DivergentRoots, DivergentSound, DivergentData and Divergent have also passed. With the two direct check results supplied as explicit hypotheses for the partner, a temporary local test of the application proofs passed. The axiom prints for the table derivation, conditional partner, Divergent.exclude and Series.cubic showed only propext, Classical.choice and Quot.sound. This test is preliminary. No package check, clean build or comparator was run.

ORCH owns cluster job 33403263. The exact commands at 0f788ea in lean-pressure are

```sh
lake build QS.Lib.ClockOrdinaryPoleDivergentCheck
printf '%s\n' 'import QS.Lib.ClockOrdinaryPoleDivergentCheck' '#print axioms QS.ClockCurve.Curve.OrdinaryPole.Series.Divergent.frac_verified' '#print axioms QS.ClockCurve.Curve.OrdinaryPole.Series.Divergent.verified' | lake env lean -j1 --stdin
```

The final commands with matching cache at 246fd2a are

```sh
LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock swarm/sw lean-pressure X291 lake build QS.Proofs.ClockCurveExclusionLocal
printf '%s\n' 'import QS.Proofs.ClockCurveExclusionLocal' '#print axioms QS.ClockCurve.Curve.ordinary_table' '#print axioms QS.ClockCurve.Curve.ordinary_partner' | LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock swarm/sw lean-pressure X291 lake env lean -j1 --stdin
```

Named git commits via the approved Git interface precede each `swarm/sw sync X291`. The sync helper cannot write the shared index lock in this worktree sandbox and then reports nothing new to commit. A separate approval request for the helper was automatically rejected in an earlier turn with “approval request failed”. The named commits succeeded.
