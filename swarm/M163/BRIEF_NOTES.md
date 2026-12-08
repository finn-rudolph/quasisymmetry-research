Last updated 2026-12-07 by the brief writer of M163 (Claude Opus 5.5)

# M163: brief notes

Problem (the user, 7 Dec, as relayed with two corrections): (T) [a6f912ca] is unreadable; find a statement that is not
ugly, similar to (T) or much more general (a theorem about a class of systems or structures in which (T) is an
instance or a consequence, or which does (T)'s job), with a conceptual proof second; "irreducibly computational, and
why" is a valid outcome; no casework, no new certificates. Setup: independent, Fable xhigh, cores 12-15, 3 GB, 6 h;
the lane gets the statement of (T) and that it is proved, nothing about the route; no angle.
Statement: `statements/T_level5.md` (new), dictionary next to it. Brief: `swarm/M163/BRIEF.md`.

**Not solved, not badly posed.** (T) is proved (both parts ACCEPTED), but no lane has asked for a readable or general
form. Readable neighbours already exist in the project and are withheld from the lane, so that the referee can judge
the lane's statement against them:
- X78's original form: no X-invariant S of dimension >= 2 on which the rational first integrals Phi = (w_0, Xi_4, M,
  L) of level 5 are constant ([d5aef20e]; needs the recovery guard, which is why the graph uses the rows form);
- four genuine rows suffice on an invariant S (M145 (H'), [9229f3d5]); M160: rows 0-8 suffice for the threefold half;
- S3's route 3 (`rounds/R18/strategy/strategy.tex` l. 298-306): "no invariant variety of dimension >= 2 in a fibre
  of Phi";
- M140's finite uniform forms [73fb89f3] ((D'_J) implies (T)).
None of these is a conceptual statement with a conceptual proof.

**Closest earlier work.**
- The proofs of (T): h_F != 0 by M142's composition of X78, X83, X84, X86, X88 (tree), or X88 + X89 (N = 0) for
  threefolds and X84's chain for surfaces ([a282cf5c]); h_F = 0 by X89 and M154's node list ([30ee138c]). About 45
  case leaves for (N) in all (S3, `rounds/R18/strategy/strategy.tex`).
- Independent lanes on pieces of the same system: M146 (one argument for invariant curves and surfaces: not proved;
  Theorem 1, no surface over a position curve), M148 (dominance of threefolds: proved for delta != 0), M149 ((P),
  periodic orbits: not proved; local rigidity near helices), X60 ((N) itself: a sign theorem near spherical curves).
- Conceptual screening in R18: S3's "mechanism is overdetermination, not positivity" (strategy Sec. 3.1); M161 (no
  level-4 signed identity of S3's form at any degree; level 5 open); M159 (radial model: profile acts by coordinate
  changes at p_u, p_v, CLAIM); M162 (running: the meaning of omega_F - 4).

**What is new.** The demand itself: a statement chosen for readability and generality rather than for a proof
route, and the explicit permission to answer "irreducibly computational". The lane also gets Part B (the field
origin of D and the rows), which M146 had in outline (its K1) and M148 as one sentence.

**First test.** Question: does (T) have any content at a generic profile, or only on exceptional profiles?
- Exact (`brief/ft_jac.py`, `ft_jac.txt`, 18 s, laurent.py only): at three random rational points P of U with random
  delta and lower constants, put h_FFF = Xi_4(P) and solve R_1..R_7 = 0 for the five level-5 constants (rank 5 =
  augmented rank 5). Then P is in Z for these constants, and the Jacobian of the eight rows has rank 6 at P: the
  component of Z through P is a curve, smooth at P, and D(P) is not tangent to it. So the map
  Psi = (Xi_4, Phi): U --> C^6 (Phi solves the rows for the level-5 constants) has generic rank 6, its generic fibre
  is a curve, and that curve is not invariant (consistent with X73's generic rank 7 and Theorem 2, orbits algebraic
  off E_6, in outline; [d5aef20e]).
- Mod p (`brief/ft_dimZ_pair.py`, driver `ft_pairs.sh`, transcript `ft_pairs_p32003.txt`; CLAIM, p = 32003, one random
  profile): a component of Z of dimension >= 2 has two algebraically independent chart coordinates, so it meets
  {x = x0, y = y0} for random x0, y0. On Z, eta is integral over the other six coordinates (R_0 has the unit
  eta^2-coefficient -16 c d t^2), so 15 pairs from t, c, d, a, u, v decide "dim Z <= 1". Done: (t, c), (t, d), (c, d)
  and (t, a) give unit ideals (2.5-7 min each): at this profile Z has no component of dimension >= 2 whose position
  image is a surface or more, nor one on which t and a are independent. (t, u) timed out at 600 s; the other ten
  pairs were not run (stopped for time). Partial: not covered are components with position image of dimension
  <= 1 on which t and a are dependent.
  Earlier attempts with two random affine hyperplanes (10 variables, then 6 with z t c d = 1; Singular, then msolve)
  were stopped after 18 and 9 min or killed above 2 GB (`ft_dimZ*_stopped.txt`, `ft_dimZ_ms_p32003_k2.txt`): not
  results.
Reading: at generic values of (h_FFF, level-5 constants) (T) holds for a dimension reason (the generic fibre is a
curve, exact; and, as far as the slices go, Z has no other component of dimension >= 2). Up to the uncovered
slice cases, its content sits on the proper subvariety of profiles where a fibre of Psi jumps or Z meets the indeterminacy locus
Da Db = 0, and where the jumped part could be D-invariant. This is X78's note "the hard part of (T) is uniformity in
the constants", as a two-line computation. Not given to the lane (it is a reading of the statement the lane will
likely make itself).

**Likely failure point.** A readable equivalent is within reach (the lane will likely rediscover the first-integral
form, or "every solution of the fifth-order system is algebraic", within the first hour). The conceptual proof is the
hard part: by the first test, any proof must see the exceptional profiles where fibres jump, and no structure is
known that predicts them (the known proofs find them through valuations at t = 0 and the velocity boundary, with
special values omega_F = 4, (k, omega_F) triples, the square-root wall). A general theorem whose hypotheses must be
checked on this system by the same computations would only repackage the casework: the referee should check that the
hypotheses of a general theorem are verified for (T), not assumed. The most likely honest outcome: a clean statement
(fibres of a rational first-integral map, or algebraicity of the fifth-order flow) proved equivalent to (T), plus a
precise "why computational" for the exceptional profiles; less likely, a mechanism (for example a differential Galois
or Painleve-type property of the level-4 flow) that explains them.

**Recommendation: launch** (the user's choice; Fable xhigh, 6 h, cores 12-15, 3 GB). The problem is open in the sense
asked, the inputs are checked, and every outcome the user named is useful.

**What the brief changed against the problem as given, and why.**
- Included Part B (pairs, profile constants, the expansion, levels, the reduction fact, constant solutions = Killing)
  beyond the bare chart form: the problem asks for a reformulation in natural terms, and Part B holds the natural
  terms. It contains definitions and four known facts (the profile functions h, w; level 2; the reduction; (F3)(b)),
  nothing on the route of (T)'s proof.
- Defined "(T)'s job" as the orbit-closure consequence (dim <= 1 for the closure of a nonconstant analytic solution
  in Z), which is exactly how M142/M147 use (T); and said that the argument applies it to real solutions from pairs,
  so a statement for real data only does part of the job.
- (T) in the guarded rows form at every delta != 0 (no h_F condition, no "t not constant").
- Attached `source_rows/` (levels 3-4 in axis variables, M150's checked files) besides `rows/`, so that natural-terms
  work can start from the axis variables; level 5 only in chart form (the lane must build its own engine if it needs
  level 5 in axis variables).
- Withheld: X78's Phi form, the genuine rows, the weights, X73's generic rank and every node of the proof of (T).

**Tools and environment.** The lane needs Python with numpy, scipy, sympy, python-flint (as in
`~/Code/lanes/pyproject.toml`) in an environment in its own directory, and Singular 4.4, msolve (system). The brief's
Tools line assumes that environment exists; if the orchestrator gives the lane only the system python3, change that
line ("python3 with the standard library, numpy and scipy").

**For the launcher.** After `swarm/ORCH/independent_lane.sh M163 claude 12-15 3072 6` has created the directory:
`swarm/M163/brief/stage.sh` (copies `rows/` and `source_rows/`, removes project references, runs both loaders'
self-checks, prints the sha256 below).

sha256 of the staged files (the `rows/` files differ from `swarm/M146/attach/rows/` by the removed provenance
comment and the README edits):

    0effaa3230c23ef9c800351d2d00e035b32e76389a80d247e5ca4307f7e5103f  rows/field.txt
    6ceb99dfd0e085d05737cc5d0d260d34149b9c61f3c5edfabf1a5fdb9c19b739  rows/laurent.py
    dd6d4c146dab9f48bed53246f7192bd97aaba90769a90244ba688900bad95ead  rows/load.sing
    239e71996d5f965565039d15836738edfa27f962d9f462ee44e33364a774728c  rows/README.md
    9890e05ead61289f661a98b836c1ca718a70fc74f401f4ad603d7bc76241de07  rows/rows_chart.txt
    a6644d1ba54da96b59302a889680619e04bd03f63f83cc7fba13d6d7db9b7f5a  rows/rows_jet.txt
    56ef5b1555b608c436e0f51b1341bdbdba52027a045a77e1e8c99a92cbab9a18  source_rows/C3.txt
    7bbe397c706bc8a60a5ec8dacc627fce2d44e9ecc8614797aceef69716a5085d  source_rows/c.txt
    c5c5ed970cbe8a1ba452c1a788f21c8aacaa2cfd12ccc1a5ae4670172149c256  source_rows/e03.txt
    5407afc36c2cc109580863928b5bd0c348420e2e27c0b94a415568e9181b96fe  source_rows/e12.txt
    0af8681ecbf8b437a5b1fa4c0aa9a90b551efe3d592aca529ea1d003bf4733c6  source_rows/load.sing
    1ed9a4fb990f5af97abc5b909721432fec756a4561c4911659a9b2dc7f990c42  source_rows/O.txt
    915732e98dc69019d31b7f453b505d4c75b78f7c20eba3ac140f7d01d4aa6e9a  source_rows/README.md
    c50cd73b0533079bbe0a3d278db8c3bbaaf90e379f5f7314a129926a9447fdaf  source_rows/w0.txt
    f1e89ec03c3fb1ee5bbc267775953344bcadbe8bd7db7e75ab4b0fd219a854aa  source_rows/w11.txt
