# M137: the two inputs of algebraic (R5) at level five, recomputed by faces

Brief by the brief writer (3 Dec). Problem from the user and the orchestrator: bring X75's algebraic (R5) from
"accepted in outline" to ACCEPTED by an own recomputation of its two inputs. This is a certification lane.

## The problem

**The statement at stake** (X75, `swarm/X75/result.md`). Every solution of levels <= 5 with w_0 != 0 whose orbit
in the frame quotient is algebraic is Killing, at all twelve constants. This holds for real data, and over C with
independent bars when k = K Kbar is not identically 0. The proof:

1. a nonconstant k has a pole on the compact normalization of the orbit;
2. X73's pole table lists every possible pole;
3. X75 excludes each entry;
4. constant curvature gives Killing [90f798f4].

Steps 3 and 4 are refereed ACCEPTED, on independent engines. The grade "accepted in outline" comes only from two
inputs. Recompute both, independently of X73's and X75's code:

**(A) The pole part of X73's table [58f63063]** (`swarm/X73/curvature_ends.md`, the theorem and its
refinements). At every place over k = infinity, one of the following holds.

1. x and l = Dk/k are bounded, with x^2 -> h_F.
   - For h_F != 0: l/x -> R with R in {1, 4/3, 2}. Either the torsion is bounded and R is 1 or 2, or it has exact
     order sqrt k (Y = lim z^2/k != 0 in X73's z) and R = 2, or R = 4/3 with Y = 4.
   - For h_F = 0: x, l -> 0.
2. x and tau are bounded, and l^2/k -> -1.
3. Dx/x^2 -> -1, l/x -> -2, and (T, S) = (lim k/x^2, lim (i tau/x)^2) is one of three pairs. With the pairs come
   the omega_F values and the relations 2 l_FG + omega_F omega_G = 0 and m_FGG = -l_GG omega_F.

The h_FFF count and the real elliptic corollary are not used by X75; leave them out unless they come free.

**(B) X75's h_F = 0 classification** (`swarm/X75/alt1_zero.md`, Theorem). At an alternative-1 pole with h_F = 0,
write r for the decay order of (x, l) in 1/k, and X = lim k^r x, L = lim k^r l, V = X(X - r L). Then:

- h_FF = h_FFF = h_FFFF = 0;
- r is one of 1/4 (only with q = 1/2, where q is the order of z), 1/2 or 1;
- at r = 1/2: X != 0, l ~ 2x, omega_F = 4, i tau -> 0;
- at r = 1/2 and r = 1: the stated l_FF, m_FFF and m_FFG.

Do this parametrically in r, and in the order q of z where it is free, with **the strata X = 0, L = 0 and V = 0
included**. The corner and the cases r = 1/2 and r = 1 are excluded elsewhere (ACCEPTED). What is wanted here is
that nothing else survives.

**Optional, if time remains: (C) the zeros of k** (`swarm/X73/small_curvature.md`). This is not needed for
algebraic (R5). Without it [58f63063] as a whole stays in outline.

## What is known

- **The rows.** `swarm/X64/lane/polys/C3.txt` and the twelve level-4 and level-5 rows of
  `swarm/X73/brief/res_L45.json` are confirmed from the definitions on, by X73's referee
  (`swarm/X73/review/indep_engine.py`). X75's referee confirmed them again by an own moving-frame construction,
  through relative order 10. They are gauge homogeneous, so they may be evaluated in any section.
- **An independent frame.** The symmetric Frenet section K = Kbar = sqrt k (`swarm/X75/review/alt1_frenet.py`,
  docstring): Q^F = (a - l/2 - i tau)/2, Qbar^F = (b - l/2 + i tau)/2, with twisted jets (D +- 2 i tau). The loader
  and series code is in `swarm/X75/review/bishop_series.py`.

  X73 and X75 used X73's section K = 1 (`swarm/X73/curvature_pole.py`, `weight_regions.py`,
  `curvature_ends_certificate.py`, `swarm/X75/alt1_zero_faces.py`, `alt1_zero_slow_cert.py`). Those are what is
  being checked: compare against them, but do not compute with them.
- **The referee's faces method at fixed r** (`swarm/X75/review/alt1_corner_faces.py`). Expand with every
  correction symbolic. For each row or binary-form contraction, the first coefficient that is not identically zero
  is the initial face, provided it contains no correction symbol. With it:
  - the corner r = 1/4, q = 1/2 is a unit ideal over Q (exact);
  - the generic stratum X L V != 0 gives a unit ideal at r = 1/6, 1/3, 2/3 and 3/2;
  - at r = 1/2 the face ideal survives only with V = 0.

  These are samples; the statements needed are parametric.
- **Brief writer's first test** (`brief/param_faces.py`, transcripts `brief/param_faces.txt` and
  `brief/param_faces_fast.txt`; exact over Q, internally checked, unrefereed). The method is made parametric:
  - pi stands for k^(-r), with r a ring symbol and D pi = -r l pi;
  - x = pi xi and l = pi la, with the corrections E^j xi and E^j la (j >= 1, E = k d/dk) kept as symbols;
  - z := k(Dx + x^2), so z is not a separate unknown;
  - the faces are the k-power groups, and dominance is checked at the interval's ends.

  It runs on the Frenet rows above in about 1 s; the elimination takes 1 min. Results:
  - **On 1/4 < r < 1 it reproduces X75 exactly.** The top faces are correction-free: -h_FF, -h_FFF/6, -h_FFFF/24,
    4(l_FF + o^2 - 6o + 12) and the m_FFF row (o = omega_F), and on (1/3, 1) the m_FFG row. After these solves the
    top groups vanish identically, corrections included, so the next face may be read. The faces of C3, H03 and
    H04 at relative order k^(-2r) are X75's three quadratics. Their lex elimination gives
    (2r - 1)(10368r^5 - 25568r^4 + 27624r^3 - 16494r^2 + 5346r - 729).
  - **This covers X = 0, L = 0 and V = 0 on that interval.** The face equations hold at every limit (X, L), and at
    X = 0 the C3 face is -r L^2/2 != 0.
  - **Below 1/4 it stops, and this is where the strata matter.** On 0 < r < 1/4 the top faces of W11, P and N
    carry the factors V^3, V^5 and V^4. The cofactors of W11 and P are X75's two top-edge quadratics. So on
    V = 0 (which includes X = 0 there) the single-exponent faces are empty, and the order q of z must enter as a
    second exponent. C3, H03 and H04 have no single top on that interval.
  - **For r > 1** the top faces are the same correction-free groups as on (1/4, 1). X75 excludes r > 1 through a
    deeper face; that still needs the own computation.
- **Already ACCEPTED, not to redo.** Every pole exclusion of X75: alternative 2, alternative 3 at the three
  residues, alternative 1 with h_F != 0, the corner, r = 1/2 and r = 1. Constant curvature [90f798f4].

## What is wanted

- (A) and (B) as exact, written proofs in your directory, from your own engine. Every region and vertex of the
  exponent space must be covered, including arbitrary Puiseux denominators. Each face must be shown free of
  corrections, or the step that needs more must be named. Compare every face you derive with X73's and X75's
  stated face, and list each disagreement.
- **If it works:** the algebraic (R5) fact can become ACCEPTED, and the pole part of [58f63063] with it. This
  changes the grade, not the frontier. A counterexample to (R5) can then live only where it can now:
  - on a transcendental orbit in E_6 with closure of dimension 2-3 (CLAIM bounds, `swarm/X75/orbit_closure.md`);
  - on the complex strata K Kbar = 0 and one-sided Q = 0.
- **If it fails:** a region, vertex or stratum that X73 or X75 missed is a new candidate pole type, and algebraic
  (R5) is open again at that place. Give its leading data exactly; it becomes the next exclusion target.
- `result.md` states which of (A), (B), (C) are complete, and what is left for each.

## Angle

The referee's method: own frame, raw rows, every correction symbolic, and the initial face read only where no
correction can reach it, here made parametric in the exponents. One engine serves (A) and (B). X73's (A) has more
exponents: those of x, l and z, and the small Frenet quadrupole component V k^t. Where z, or a quadrupole, is
not a polynomial in the other unknowns, it needs its own exponent. For (B), the first test leaves V = 0 on
0 < r <= 1/4, the region r >= 1 and the vertices. Structure is worth more than case lists. An argument that removes
a whole stratum at once beats a run per region.

## Setup

- Agent: Claude Opus 5.5, effort xhigh, in the repository. Rules: `rules/LANE.md`, `rules/COMMON.md`.
- Cores 0-3 (`swarm/sw run M137 ...`), memory 3 GB (`SW_MEM_GB=3`). Beside you: X77's referee (cores 4-7), M136 paused
  (8-11), X78's brief writer, then X78 (12-15).
- Time limit: 4 hours from 11:48 on 3 Dec 2026.
- The cluster through `swarm/sw ask` (`rules/LANE.md`, Cluster).

## Reading

- `swarm/X73/curvature_ends.md`
- `swarm/X75/alt1_zero.md`
- `swarm/X75/result.md` (the table of exclusions)
- `swarm/X75/review/alt1_corner_faces.py` and `alt1_frenet.py` (docstrings)
- this lane's `brief/`
