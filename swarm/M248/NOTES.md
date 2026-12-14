STATUS 18:10 | now: writing result.md | since last: QS.PreferredPlane_meridian PROVED (QS/Proofs/PlaneMeridian*.lean); check.sh PASS, QS.PreferredHelicity.proof proved (3 standard axioms) | next: result, review notes

## Route (departs from the referee's grid argument)

Work in ℂ. `HasLogOn A f` := ∃ g continuous on A with exp ∘ g = f on A.
Lc := image of L, K as usual; L̃ := exp⁻¹(Lc) ⊂ ℂ (log plane), z₀ ∈ L̃.
S := {n : ℤ | JoinedIn L̃ z₀ (z₀ + 2πi n)}, an additive subgroup. Goal: 1 ∈ S
(then exp of the joining path is a loop in L of winding exactly +1).

1. S = 0: then exp is injective on the path component C of z₀, onto Lc
   (Lc path connected), with continuous inverse (local path connectivity of L
   + local branches of log). So z has a continuous log on Lc ⊇ frontier K.
   EE (Tietze + lifting on ℂ): impossible when K compact, 0 ∈ int K.
2. n ∈ S, n ≥ 2: path γ̃ in L̃ from z₀ to z₀+2πin; A := exp(γ̃/n) is a loop
   image with no log of z on A (it winds once); ζ = e^{2πi/n}.
   TWO-LOOPS: A ∩ ζA ≠ ∅ (two disjoint essential compact connected sets with
   the same maximal modulus cannot exist). An intersection point gives
   1 + n m ∈ S, so 1 ∈ S.

TWO-LOOPS proof: P = {p : HasLogOn A (· - p)} is locally constant on ℂ \ A;
U = component of 0 in ℂ \ A lies in {|z| < max_A |z|}; so ζA misses U and A
misses U' (= component of 0 in ℂ \ ζA); U = U' is clopen, so U = ℂ, absurd.

Local path connectivity of L: implicit function theorem
(`HasStrictFDerivAt.implicitToOpenPartialHomeomorph`).
