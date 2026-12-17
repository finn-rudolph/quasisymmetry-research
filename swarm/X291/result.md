# X291 ordinary curvature poles in statement 25

Provisional handoff. No mathematical GAP found. No frozen statement or file changed. Edits to ClockCurveExclusionLocal are confined to the two target proofs and imports. New Lean files use the prefix QS.Lib.ClockOrdinaryPole. References below omit that prefix.

## Status per target

* `ordinary_table` follows from the steep comparison and `fast_second`, `fast_third`. All three linear entries follow directly in Table from the packed linear comparison, `B=0` and absence of the first oscillator. No integral lift is used for them.
* `ordinary_partner` also needs `linear_first` and `divergent_false`. The two H cancellations are proved in Cancel. The linear partner has coefficients (20/583,0). The fast one has (−1/2,1) because the F in Lean is half the f of the paper. The signed oscillatory perturbation is only used in the correction lemmas.
* Corrections contains the four new named mathematical admissions above. The first and third are finite coefficient tests which need the ramified lift. The second is the M test on the fast tilt at the next order. The last uses the reduced B and A₄₂ rows described below. The provisional Pending module records any outstanding kernel check separately. The cluster passed the linear comparison in job 33370357 at ec40c7a, with only propext, Classical.choice and Quot.sound.

## Shortcuts and reusable parts

Order, Scale, Face, Chart, Leading, Bounds and Edge use P = Dk/k as the speed. At an ordinary pole, Df/f/P tends to ord(f)/ord(k). For regular f the quotient Df/P tends to zero. This uses the finite field and ramification results directly. The six small or bounded factors allow both the slope and the relative spin scale to vary. Q and C suffice to rule out all spin growing faster than both scales by a combination proportional to X(13a+5b). No conversion of coordinates or generated face table is needed.

In Profile and Linear use the weight-five part of M to strip the multiple of Π. The combination N + 4b M in packed normalizations then eliminates the first oscillator for every b up to one. The residual equation rules out the intermediate slopes at once. When b=1 it gives precisely the three roots of Linear.Options. The negative root with bounded spin is impossible under the logarithmic profile alone. The real part gives 50z² + 2z + 16/27 + 4B²/9 = 0 for z = −(Δ+1/2)/3. This removes one order-one reduced B test from the partner proof.

In Signed through Combo use X290's signed substitution q = p − jY. If k²/P ≪ q ≪ P the two factors from Q exclude the whole interval. On the scale k²/P use N − 4(b−2)M on the two leading equations. The stripped term in M/P⁴ is a constant times (x/P)³ k²/P. A nonzero residue forces b=2, exactly where the multiplier vanishes. The combination removes the first oscillator. Taking the determinant with Q and C gives
432 b³(3b+2)(5b+2)(7b+4)(11b²+28b+8).
This removes the large reduced B calculation of X152 M from the steep case. No new generated data is needed.

## Outstanding finite tests

With q = 1/k and δ = D/P, use X = xq, V = Pq, U = Yq. Then δq = −q. A normalized jet fᵢ = q^(i+1) D^i f has successor V((i+1)fᵢ + δfᵢ). At a first fractional order s the operator δ simply multiplies the variation by −s. The common lift adapts X242's MixedPolePolynomial, Gap and Lift to this coordinate. The coefficient identities use the actual jet_Q2_0, jet_C_0, jet_M_0, jet_N_0, packed at factors 3, 1, 12 and 360.

* Fast. Guard X₀=U₀=0, V₀=r, r²=−1/4. X151 I in affine.md and X152 M part 3 give the indicial roots and tests. First check N₁ gives V₁=0. Riccati at two gives r X₂=−X₁²−n². Use Q₂ and N₂ to get X₁²=−n²/2 and the equation in `fast_second`. Then X₂=2rn². The reality argument is in fast_real. With B and C₂₁ zero use M₃ to obtain `fast_third`.
* Linear bounded spin. Guard X₀=V₀=r, r²=5/583, U₀=0. First lift Q, C and Riccati, using Π=0. Test the order-one reduced B row of X152/ftilt.py, real part times n equal to −15447113781 B/35125. B=0 gives X₁=V₁=0. The comparison only needs these corrections.
* Divergent spin. Guard r²=−3711/57904, y²=29/16−4r², d₀=177/4, full logarithmic profile and at least one of the first two pairs. X152/firstplaces.md part 3 and ftilt.py are the sources. The reduced B and A₄₂ calculations have not been transferred here. First test the real part of n B₁ giving 151028180470909280 B/13670249825073. Solve M₀ for the first cosine and reduce through B₄, A₄₂ at three and M,N at three. The four final equations in Δ,W,1/n⁴ have basis [1]. A direct check from the pressure inputs is preferable before producing any intermediate tables. This family needs a separate review and coordination with ORCH.

For the orchestrator at restart or after compaction, follow AGENTS.md including swarm/ORCH/WORKING_MEM.md, repository rules, lean/README.md in full, the pressure guide and current user decisions.
