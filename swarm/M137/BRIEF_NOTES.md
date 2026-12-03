# M137 brief notes (brief writer, 3 Dec)

**Closest earlier work.**
- **X73.** Pole and zero table [58f63063], graded accepted in outline. The faces were computed in X73's own section
  K = 1 (`curvature_pole.py`, `weight_regions.py`, `curvature_ends_certificate.py`). The referee spot-checked the
  residue factors, the tie resultant and 81684, but did not recompute the faces.
- **X73's referee, `cc_indep.py`.** The same kind of own face bookkeeping, for constant curvature (ACCEPTED). The
  X73 review said it "extends directly" to the table.
- **X75.** The h_F = 0 classification (`alt1_zero.md`, `alt1_zero_faces.py`, `alt1_zero_slow_cert.py`), on X73's
  engine.
- **X75's referee** (`review/alt1_corner_faces.py`, `faces_samples.sh`):
  - the symbolic-corrections method at fixed r;
  - the corner exact;
  - samples at r = 1/6, 1/3, 2/3, 3/2 on the generic stratum, and a control at r = 1/2.
- Nothing in R15 overlaps.

**What is new.** No new mathematics is sought. What is new is the certification of the two inputs, and a parametric
form of the referee's method.

**First test** (`brief/param_faces.py`; `brief/param_faces.txt`, `brief/param_faces_fast.txt`; about 1 min each on
cores 0-3, exact over Q, internally checked).
- **The engine.** The referee's Frenet section with pi = k^(-r) symbolic, x = pi xi, l = pi la, and the
  corrections E^j xi, E^j la as symbols. z is defined by the slope equation. The raw rows are evaluated in 1.2 s.
- **On 1/4 < r < 1 it agrees exactly with X75.**
  - The top faces are correction-free: h_FF = h_FFF = h_FFFF = 0, l_FF, m_FFF and (on r > 1/3) m_FFG, as in
    `alt1_zero.md`.
  - After those solves the top groups vanish identically, corrections included. This is exactly what makes X75's
    "specialize, then take the next face" legitimate.
  - The next faces of C3, H03 and H04 are X75's three quadratics, coefficient by coefficient.
  - Their lex elimination is X75's generator (2r - 1)(10368r^5 - ...).
  - X = 0, L = 0 and V = 0 are covered on this interval without extra work: X = 0 gives -r L^2/2 != 0.
- **Where it stops.** On 0 < r < 1/4 the top faces of W11, P and N are V^3, V^5 and V^4 times X75's top-edge
  quadratics (and a cubic for N). So on V = 0 they vanish identically, and a second exponent q for z is needed.
  These are X75's "fast spin" and "small" regions. **The referee's strata concern is substantive only here.**
- **On r > 1** the top faces are the same correction-free groups. The exclusion needs the deeper face, which was
  not computed.
- **Not tested:** X73's (A) in this engine. It needs independent exponents for x, l and z, and for the small
  Frenet quadrupole (exponent t), as X73's own proof has.

**Likely failure point.**
- **The 4-hour budget for (A).** X73's `curvature_ends.md` has about fifteen exponent cases: fast spin, three
  ranges of the center-slope order, the small-component analysis with t against s - 1, the residue polynomial at
  m = 1/2, the bounded-slope cases in q, and the unbounded-l table. Each is a face computation, but they add up.
- **For (B),** the V = 0 stratum on 0 < r <= 1/4. It has two exponents (r, q), the tie q = 1/2, and vertices.
- **A real disagreement is unlikely.** X75's faces were reproduced exactly where tested, and the referee's
  samples agree. The risk is incompleteness, not error.

**The critic's question.** If the lane succeeds, a counterexample to (R5) can live exactly where it can now:
- a transcendental orbit in E_6 with closure of dimension 2-3;
- the complex strata K Kbar = 0 and one-sided Q = 0.

The lane changes the grade, not the frontier. It is still worth a short lane:
- algebraic (R5) is the base of the reduction of (R5) to transcendental orbits;
- the parametric engine is the tool the next frontier step needs. That step is X75's own next step 4: no
  transcendental trajectory approaches the alternative-1 or alternative-3 balances, as verdict 8 does for
  alternative 2. It needs the same local classification, with logarithms allowed.

I would raise that as the follow-up.

**Recommendation: launch.** The problem is bounded, the engine works (first test), and (B) is about half done on
the parametric side.

What the brief changed against the problem as given, and why:
1. **[58f63063] is split.** Its pole part (A) is required; the zeros (C) are optional. Algebraic (R5) uses only
   poles, and the zeros would add a third case analysis to a 4-hour lane.
2. **(A) is restricted to what X75 uses.** That is the three alternatives with the refinements its exclusions
   consume. The h_FFF count and the real elliptic corollary are dropped as optional.
3. **The strata are placed precisely.** On (1/4, 1) the strata X = 0, L = 0 and V = 0 come with the
   single-exponent faces (measured). The real stratum work is V = 0 below 1/4, then r >= 1 and the vertices. The
   brief says so, so the lane does not spend time where nothing is open.
