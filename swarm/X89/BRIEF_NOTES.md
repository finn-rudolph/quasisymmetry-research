# X89 brief notes

## Closest earlier work

- **X75 `mixed_velocity.md`**: the first state-limit semicontinuity argument. It gives finiteness of the generic
  velocity fibre.
- **X88** (`proof.md` §4, ACCEPTED, [bd5c8b3e]):
  - The same argument, exact over Q: the special model has 4n + 72, the boundary 4n + 26 (4n + 30 at G = 0), so
    N <= 23.
  - The X88 referee's `locate` at one random sample: X has 4n + 54 and the affine part is empty. The referee read
    the a = 0 excess as "the obstruction, mainly on the conics" (X88 REVIEW, open question 1).
- **X78 `proj6_projective.md`** (CLAIM):
  - corrected generators (lifted boundary relations, J in I : h);
  - a determinant-order lower bound of conormal length 2 at p_u, p_v, valid at all profiles;
  - together N <= 17.
- **N = 0 itself** was never attempted.

## What is new

- The problem is N = 0, uniformly in the profiles.
- The test localizes the excess:
  - The a = 0 excess sits only at the branch points p_u, p_v: lengths 14 and 2 in I : h and I : h^2 at each.
  - It is identical in the profile-free state limit and at all 16 tested cases.
  - What the state limit adds sits at q0 = (1:0:0:0:0), where the isolated directions collide: 14 in I : h.
  - At omega_F != 4 the limit adds 4 more, from G = 0 in the boundary.
  - So the referee's reading needs one correction: the conics are not where the profile-free limit fails.
- The weaker target "no affine point with a != 0" also suffices for (T). On a = 0, Da = h_F - 2 delta t c.

## First test

`swarm/X89/brief/fibre_test.py` (transcript `fibre_test.txt`, layer table `layers.py`/`layers.txt`). It ran mod
32003, using the X88 referee's literal engine (`swarm/X88/review/own.py`) at numeric positions; delta = 1. A case
takes about 10 s to generate and 1 s to test.

**Cases.** Sixteen:
- random profiles (2);
- omega_F = 4;
- h_F = 0;
- h_F = 0 with omega_F = 4;
- all zero except omega_F;
- all zero except h_F and omega_F;
- all 13 zero;
- all zero with omega_F = 4;
- level-5 constants zero;
- X78's m = p = 1 locus (omega_F = 4, l_FG = -2 omega_G), and the same with h_F = 0;
- X73's curvature-end relations (omega_F = 40/9, 2 l_FG + omega_F omega_G = 0, m_FGG = -l_GG omega_F);
- three of these again at a second position.

**Results.**
- **The affine chart is empty in all 16.**
- **The Hilbert polynomial of X_P:**

  | Profile | X_P |
  |---|---|
  | omega_F != 4 | 4n + 54 |
  | omega_F = 4 | 4n + 58 |
  | omega_F = 4, l_FG = -2 omega_G | 4n + 60 |
- **The colon chain I : h^k** has lengths 28, 4, 0. On the m = p = 1 locus it is 30, 4, 0, with the extra 2 at q0.
- **The location of the excess** comes from primary decompositions.

**Inferred from the data, not proved:**
- The fibre structure depends only on G and on l_FG + 2 omega_G.
- The profiles nevertheless enter the generators one velocity layer below the top (`layers.txt`). So the uniformity
  is local at the three points, not visible in the generators.

## Likely failure point

**The upper bound.** To prove emptiness, the semicontinuity argument needs a special model that is exact at q0 and
that keeps G in the boundary.
- The isotropic state limit cannot do this.
- An anisotropic degeneration with t c d fixed, or a weighted blow-up at (q0, T = ∞), is untested: X78 cancelled
  its "alternate-position scaling" before it produced evidence.
- At omega_F = 4 the q0 structure depends on l_FG + 2 omega_G (the X78 m = p = 1 locus). A profile-free model can be
  exact there only after a case split.

**The lower bound.** The second risk is the universal lower bound at p_u, p_v. It needs local length 14 (+2) per
point, symbolically in 13 profiles; X78 reached 2. The size of a depth-h^2 computation is unknown.

**The outcome I would expect if it does not close:** a CLAIM-level mod-p certificate, or N = 0 off omega_F = 4.

## Recommendation

**Launch.** The statement looks true, and the obstruction is now located at three named points with exact lengths.
The angle given (h-adic analysis at the conics' embedded points, or X78's generators) is kept, but re-aimed: the
conics' excess (p_u, p_v) is universal and needs only a lower bound, and the upper bound must be repaired at q0 and
in the boundary's G-dependence.

**What the brief changed against the problem as given:**
- It restates N = 0 precisely, and allows an explicit profile case split.
- It states the weaker statement (no affine point with a != 0) that suffices for (T), on the condition that the lane
  says which statement it proves.
- It asks for the most readable uniform argument with certificate sizes, not a comprehensive Groebner computation in
  13 parameters.
- It gives fallback deliverables: a bound below 17, or N = 0 off a named locus.

**If it succeeds,** a counterexample to (T) could only live among surfaces (X84 verdict 1 at h_F != 0; open at
h_F = 0), in the dominance argument [5d4db2d5], or off the chart. (N) is already proved; the gain is simplicity.
