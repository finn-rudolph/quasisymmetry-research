# X116 brief notes (brief writer, Claude Opus 5.5, 10 Dec 2026)

**Closest earlier work.**
- **M176** (`b400eeac_place.md` §4; `REVIEW.md` §1 item 5). It stated cell (ii) for germs and read the transfer from
  curves as formal. The referee graded the transfer accepted in outline and named four missing points: the
  uniformizer, the Frenet section, the dilation, and the row dictionary.
- **M137** (`a_proof.md`, family B) and **M158** (`result.md`, the fan). Both classify curve places, both ACCEPTED.
- **M158's referee** built an independent two-chart fan from the statement's own files (`swarm/M158/review/`, charts
  M4 and A, with a cross-chart step).
- **X111** made `NoTransversalTX` depend on the frozen `GermCellII` (`lean/QS/Proofs/NoTransversalTX.lean`).

**What is new.** Two things:
- The target is the frozen `QS.GermCellII`. It covers all germs over any algebraically closed K ⊇ ℂ and every x₀:
  x₀ ∈ ℂ, x → 0 and x ≡ 0 are all included. It is not only the transcendental case that `NoTransversalTX` applies.
- The output must be a proof that a Lean lane can formalize: exact certificates, and a cover that can be checked
  without the enumerator.

**First test** (cores 4-7, about 1.5 min of computation in all; rerun with `swarm/X116/brief/first_test.sh`, transcript `brief/first_test.txt`, outputs `brief/runs/`). I ran the
M158 referee's enumerator and decisions (`run_fan.py`, `fan.py`, `eng.py`) on the rows of the frozen data. For
chart A, my wrapper `brief/engA_frozen.py` supplies the frozen-form rows C3 = (r₂ + s₂)/2 − A, W11 = Dη − D_e and
R₀..R₃ from `rows_jet.txt`. The referee's engA has only X88's raw rows. Two sanity checks, both PASS:
- S equals the hand slope row identically, and raw C3 = 16(cd/t)·C3 at random points (`brief/check_engA_frozen.py`);
- D_u = A + e − u² and D_v = A − e − v² in `field.txt` (`brief/check_field_A.py`).

Results:
- **Field rows only** (S, C3, W11; Lin and the guard rows), h_F symbolic, guards δ, h_F and the leading coefficients:
  - Chart A: the survivor pieces that meet the region m ≤ 0, λ > 0 are exactly cell (ii):
    - (0, 1, w) for w ∈ (−∞, −1) and w = 0, with E1 = L² + 1;
    - (−1, 1, w) for the same w, with E1 ∋ L² + 1 and X − 2h_F·L.
  - Subchart z ≡ 0: the same two cells.
  - Subchart x ≡ 0: no survivor at all.
  - Chart M4: the two points (0, 1, 1, 1) and (−1, 1, 1, 1), with E1 ∋ C − D, L + 4D and 16D² + 1. The other 17
    region pieces have Lin top {c, d}; by the referee's cross-chart step they lie in chart A. Chart M4's x ≡ 0: only
    such pieces.
- **With R₁ and R₂ added:** identical survivors in the region. So the rows cut nothing there, and ψ(J) = 0 appears to
  be unused.
- **Size:** about 220 cell records in the region, of which about 125 are exclusions:
  - 40 with a nonzero constant face;
  - 15 with a guarded-product face;
  - 50 with no rational exponent in the cell;
  - 20 unit ideals.
- **Region screen:** `brief/m4_region_lp.py`, a floating-point LP over the survivor pieces with a margin of 1e-4.
- **Comparison:** M158's lane fan restricted to the region (`brief/region_census.py`) has 71 exclusions, 67 of them by
  the field rows. It also needs quadrupole charts for 6 cancellation cells in the region. The referee's M4 chart
  avoids those charts.

Grade: CLAIM, internally checked. The code is another lane's, the cover is certified only by its own sample
points, and no cofactors are stored.

**Likely failure point.** The mathematics carries little risk: three curve-place engines agree, and the germ
setting is elementary (θ := −2D/ℓ). The risk is the form:
- The cover must be certified in a form that can be checked. X114's "Fan" paragraph says sample-point signatures do not
  certify a subdivision.
- That is about 220 cell records in five charts, plus the cross-chart step written for germs, all in 3 h.

A lane that writes only the natural-language transfer would make Theorem B_N ACCEPTED, but would leave the Lean lane
without data.

**Recommendation: launch.**
- **Why:** it closes the only input of `NoTransversalTX` (and so of `NoSurface`) that has no accepted proof.
- **What the brief changed against the problem as given:**
  1. The target is the frozen statement. The transcendental-x₀ shortcut proves a weaker statement and would need a
     statement change.
  2. The first test shows a route closer to the frozen objects than M137's Frenet route: no Frenet section, no
     dilation (h_F stays symbolic) and no row dictionary (field only). The brief offers it and leaves the choice to
     the lane.
  3. It names the certificate and checker form the Lean lane needs.
- **For the orchestrator:**
  - The same germ fan over the whole exponent space, with R₁ and R₂, would also give the germ form of
    `CurvePoleCells`. Through `PlaceLeaf` it would give K2b's `CurvePoleCells` itself. One fan checker (kind 12)
    could serve both.
  - `GermCellII`'s hypothesis ψ(J) = 0 looks unused. This is harmless, since a stronger proof still proves the
    frozen statement.
- **Paths:** the instruction said to write only `BRIEF.md` and `brief/`. `rules/BRIEF_REPO.md` asks for this file at
  `swarm/X116/BRIEF_NOTES.md`, so it is here.
