# M292 brief notes · structure of the meeting angles on Γ₀, Γ₁, Γ₃

**The user's decision (20 Dec):** closure is to be decided by structure, not by a bounded computation. The brief
asks for ideas and definitions. The angle data serve only as a test.

- **Closest earlier work:**
  - M23 §8: two meeting points on Γ₀, no closure found.
  - M185 (brief writer and review, 13 Dec): no launch. Meetings on Γ₀, Γ₁ are certified, their zeros are locally
    finite, numerically there are infinitely many, and the angles show no algebraic pattern.
  - M278 (20 Dec): Γ₃ found, with meetings that are discrete and numerically infinite.
  - X312 jacobi.md: a three-term Fourier recurrence for the tangent projection, used to certify z ≠ 0 at boxes.
  - None of these looked at structure. M185 only tested algebraic pitch and small denominators numerically, and that
    was rejected.
- **What is new:**
  - The structural framing. Closure is a property of a three-parameter family of space curves; the QS rows enter
    only through the algebraic curves Γ_j.
  - Two exact observations by the brief writer, with short proofs by hand, checked numerically to 10⁻³⁰
    ([brief/bishop.txt](brief/bishop.txt)):
    - the first-order cross-section has constant elongation e^ρ, with A = cosh ρ;
    - the Bishop curvature is the two-frequency sum e^{iαl}(cosh(ρ/2) e^{−iωl} + sinh(ρ/2) e^{iωl}).

    Together they turn θ into a monodromy angle of a 2×2 system with trigonometric coefficients. Neither is in the
    graph. They have not been checked by an independent party.
- **First test:**
  - Bishop identity: [brief/bishop.py](brief/bishop.py) at two parameter points, error 9·10⁻³¹.
  - Angle data: [brief/angles.py](brief/angles.py) → [brief/angles.txt](brief/angles.txt) reads M278's Γ₃ meetings.
    - On α, θ/π moves toward 1/2.
    - On β, the folded angle sweeps [0.009, 0.41].
    - With M185's scans: Γ₁ also moves toward 1/2 at large A, and has nearly parallel lines toward A → 1.

    These are the patterns an idea should explain, in particular the apparent limit π/2 (q = 2) at the large-A ends.
- **Likely failure point:** closure is two conditions on a curve. One of them, the meeting z = 0, is already
  transcendental, so a meeting point need not be algebraic. Galois-orbit arguments then do not apply directly, and a
  full negative answer may be a transcendence statement of a known hard type. The most plausible decisive partial
  results are q = 1 (M = ±I in SU(2), codimension three) and the q = 2 limit at large A, where an asymptotic or
  coexistence argument may work.
- **The Lean consequence does not follow:**
  1. Lean proves a theorem about fields. For fields, transport forces a constant-transform plateau (X162 §2), so Γ₃
     cannot occur. (K) concerns jets only, and `365e972e` is already the field statement. Lean would need only
     `b99627ae` on Γ₀ and Γ₁.
  2. The heavy parts of the old modules 23, 25 and 26 are removable without closure. X313 keeps P5 versions (25E,
     25C, 26C, 26′) and confines level six to 23F and 23H on two conics, via 19π. That cut disconnects 101 modules
     (gross 60,564 s), and M279 is prototyping it.
  3. X313's closed-axis ending already uses closure in place of B and regular L. It keeps one level-six input, the
     full-speed order-four pole, and was judged costlier for Lean than the local ending. A negative `b99627ae` would
     save at most that one input, and would give up the local theorem 29′. Local rigidity needs level six anyway, by
     29's second witness.
- **Recommendation:** launch as a structural lane, as the user decided. It does not serve the round's Lean aim; its
  value is the jet theorem and an understanding of the closure web.
  - Changes against the problem as given:
    - the target is ideas and definitions with grades, not a decision by computation;
    - the brief states the reduction to a geometric family and the two observations as a starting point;
    - the citation of the X162 ring is fixed: `swarm/M278/review/conic_x162.py` is in git, although the M278 review
      calls it uncommitted.
  - The companions (K) and the jet form of `365e972e` are briefed as M293 and M294.
