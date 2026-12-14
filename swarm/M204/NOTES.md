STATUS 05:56 | now: refining nonconstant case into deep no-mixed-arc lemma + elementary steps | since last: witness proved; constant-P case fully proved; check.sh PASS | next: elementary other-direction steps in Lean

# M204 notes · periodic moment rigidity (companion 10)

## Plan
- Witness `QS/Proofs/PeriodicMomentRigidity_witness.lean`: proved (constant data, both moments constant).
- Main theorem: split on `p₁ = p₂ = p₃ = 0`.
  - Constant P (X156 rigidity §5 last part): fully in Lean. Route:
    1. `S'' = -α`, `S` and `S'` periodic ⇒ `S' ≡ 0` (an affine periodic function is constant).
    2. Global algebraic identities from the energy (no division by r):
       `Q := 2Ey - S`, `r(x' + w/4) = yQ`, `r y' = -xQ`.
    3. `F := wQ` has Wronskian `rF' = r'F` when `S' = 0`.
    4. Fix `s₁` with `r s₁ > 0`, `c := F s₁ / r s₁`, `ψ := F - c r`, `φ := x' + w/4 - c y/w`,
       `χ := y' + c x/w`; `rφ = yψ/w`, `rχ = -xψ/w`. The set `K` where `φ, χ` vanish near s is clopen:
       at a stop (r = 0) `x' = -w/4 ≠ 0`, the zero is isolated and `ψ''` continuity glues the constants
       (`r'' = w²/8 ≠ 0` at the stop). This replaces X156's "endpoints cannot accumulate".
    5. `φ ≡ 0` ⇒ `(x - c m/2)' = -w/4 < 0`, strictly decreasing yet periodic: contradiction.
       (No integral needed.)
  - Nonconstant P: X156 §§2–5 local rigidity (differential algebra, Puiseux, compact curve): named lemma.
