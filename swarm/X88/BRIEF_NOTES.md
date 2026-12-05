# X88 brief notes (brief writer, Opus, API credits, 5 Dec)

**Closest earlier work.**
- X75, `orbit_closure.md`, `mixed_velocity.md`, `velocity_ends.md` (CLAIM, X75 REVIEW verdict 9).
  - The referee reran the transcripts and found the transfer principle valid.
  - Not checked: the bounds dim <= 3, degree 23, upper values <= 1 and 5547, and the hand steps.
- X78's referee reran `velocity_ends.py` and `velocity_ends_finite.py` identically (X78 REVIEW verdict 1). Nobody has
  re-derived any of it.
- Independent engines that already exist: the X84 referee's `swarm/X84/review/eng.py` (Frenet jet ring, raw rows)
  and the X78 referee's Bishop engine `swarm/X78/review/product_case.py`.

**What is new.** Nothing mathematically new; this is a certification lane. The brief reshapes the target in two ways.
- **Narrower.** (T)'s S has Phi constant, so (D3) needs only three steps:
  - (I), dim S <= 2 dim B: two lines on top of [7f4c1a9f], which is ACCEPTED;
  - (III), the position-surface case;
  - (IV), finiteness of the generic velocity fibre, which comes from the same top-model Hilbert polynomial
    4n + 72 as the degree bound 23.

  By (I), dim S = 4 already forces dim B >= 2, so the position-curve case is not needed. Also not needed: the
  height-three theorem, the D^7 Xi_4 slice of length 10, the truncation 5547, the invariant-locus version and the
  upper-value bounds. The position-curve case also matters nowhere under the threefold half: dim S = 3 gives
  dim B >= 2 by (I).
- **Wider.** X86 REVIEW calls dim S <= 3 "the only [input] at CLAIM level" under (T)'s threefold half at h_F != 0.
  That is imprecise.
  - X78's verdicts 1, 2 and 4 are accepted in outline only as reductions to three more X75 CLAIMs: the
    velocity-boundary classification, the velocity-leading field, and the degree bound 23.
  - Graph [29f45d4d] (b) says so: "Level CLAIM: a reduction to X75's CLAIM inputs".
  - The brief adds these as the secondary target (V), (VI). Two of them come out of (IV)'s computation.

**First test** (`swarm/X88/brief/rerun.sh`, outputs in `brief/rerun/`).
- I reran 15 X75 certificates on cores 0-7 through `swarm/sw run X88`:
  - `position_curve.py` curve, surface, cylinder and affine;
  - `mixed_velocity.py` at 65537, at 65521 and with `--full`;
  - `velocity_ends.py`, with no option and with `--axial`, `--integrate`, `--double`;
  - `velocity_ends_finite.py`, `velocity_boundary_hilbert.py`;
  - `height_projections.py`, plain and `--projective 7`.
- All exit 0, each in about 1 s, peak <= 0.15 GB.
- Where a transcript is committed, the output is identical (hash and timing lines aside). One exception:
  `position_affine.txt` needs the arguments `affine C3 L4_W11`. The default rows give only the W11 half; the command
  is not written down. Rerun with those arguments: identical.
- The top model gives Hilbert polynomial 4n + 72 and boundary 4n + 30 at both primes. The conics are contained, and
  the affine part is empty (unit ideal at h = 1).
- The full-profile sample gives 4n + 54, boundary 4n + 26, affine part empty.
- The argument above, that (D3) needs only (I), (III) and (IV), I checked by reading.
- **What this shows.** Computation is not the bottleneck. The lane's work is:
  - an engine independent of X64's export, X73's `principal_part` and X73's `pole_symbols`;
  - the hand steps of (III).

  An exact Hilbert polynomial of the profile-free top model over Q(i) looks cheap (0.1 s mod p). It would remove the
  modular transfer from (IV).

**Likely failure point.**
- **The own top model.** It is the state-scaling limit (positions and velocities scaled by T) of the level-<=4 flow
  and the level-5 rows, homogenized to nominal degrees before specializing. It has to be derived from the raw rows
  with an own dictionary, and the nominal degrees and T-powers have to be right at all profiles. X75 took it from
  X73's `principal_part` on X64's export, and no referee has re-derived it.
- **(III)'s hand argument.** Restricting to the ray Dt = 0 at top homogeneous order uses the claim that every other
  quadratic term of C_3 is divisible by Dt. It also needs the accelerations to be polynomial of degree <= 2 in the
  velocities. Nobody has read this.

  Either point can fail without (D3) being false. If so, the lane should repair it, for example by a top-model
  argument over a position surface.

**Recommendation: launch.**
- The problem is not solved, it is well posed, and 4 h is enough: the computations take seconds.
- Success leaves (T) at h_F != 0 on outline-grade inputs only. The threefold tree (X84, X86) and the surfaces (X84
  verdict 1, ACCEPTED) are closed. A counterexample could then live only in a gap of those inputs, at h_F = 0, or off
  (T)'s chart.
- Changes against the problem as given:
  - the target is (D3) in (T)'s form, through (I), (III) and (IV);
  - the secondary target (V), (VI) is added, because otherwise the threefold half keeps X75 CLAIM inputs after the
    lane;
  - an exact top model over Q(i) is suggested.
- **Possible follow-up, not in the brief:** X75 left open whether the generic affine fibre is empty (N = 0). That
  would exclude dominant threefolds outright, a second proof of the threefold half independent of the tree. It needs
  the excess at the isolated boundary directions resolved: X75 `result.md`, "Generic affine velocity fiber".
