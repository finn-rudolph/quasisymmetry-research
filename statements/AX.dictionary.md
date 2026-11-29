Last updated 2026-11-28 18:58 by M116 (Claude Opus 5.5)

# AX.md: dictionary for referees and brief writers

`statements/AX.md` is, byte for byte, the statement the astra-AX experiment received: `~/Code/astra-AX/STATEMENT.md`,
which is the same file as `swarm/M112/astra/STATEMENT.md` (sha256 88211124...). It was written on 27 Nov at 19:02
by a one-off writer, an orchestrator subagent with no lane ID, no lane directory and no notes. It has not changed
since: the experiment started at 19:41 and read exactly this text.

## The graph fact it states

- (AX) at finite stages [71997388] (partial), with parts (i), (ii-a) and (ii-b) under the fact's quantifiers:
  - (i) is (AX)(i) at finite stages [f785685f];
  - (ii-a) covers both targets, the first [f55883cb] and the second [dc3f3ff7];
  - (ii-b) is [cefabb8d].
- It is the input of Theorem 1 [c288533e], proved as an implication. The container forms [30948700] and [4fdfb117]
  assume some of its parts.

## Form

- **Stage.** Each part has its own finite stage, which may depend on the parameter point, and only real jets count.
  This is the fact's own form. That Theorem 1's proof needs no more is `swarm/X40/REVIEW.md` verdict 13 (M27
  `theorem.md` Sec. 3, proof of Theorem A, l. 170-181), as recorded on [c288533e]. No record shows that the writer
  re-read that proof.
- **"L >= 6" instead of "some stage".** The two are equivalent, because truncation maps J_L' into J_L for L' >= L.
  This is the writer's own remark.
- **Parameter scope.** All real (h0, g0, s0) with g0 != 0. This is the fact's scope, and M27's Theorem A needs it at a
  general axis-type point. It is not the weakest scope Theorem 1 needs: Theorem 1 uses (i) only on
  D_ell = {g0 s0 != 0, g0 (g0 - 4h0 + 4s0) > 0}, and (ii-a), (ii-b) only on g0 (g0 - 4h0) > 0 ([6394de0d],
  `swarm/M65/scope.md`). `AXp.md` restricts to its theorem's elliptic region; a brief aimed only at Theorem 1 could do
  the same here.

## Conventions (statement -> graph)

Graph notation: `rounds/R8/RESULTS.md` ("Notation for (AX)"), M27 `theorem.md` Sec. 3, M31 `theorem.md` 1.1.

| Statement | Graph / engine |
|---|---|
| frame: l = x-axis, B(0) = e_y, (N2) d_x d_y chi(0) = 1 | normal form k0 = 1; M40's frame (writer's test A, below) |
| chi in P_L: the L-jet itself, harmonic and sigma-odd | qexp's line coordinates (c-jets, s_j, n_j, a_j), which over-parametrise the L-jet by two real directions per stage (top-order a, n, s; the writer's remark) |
| (N3) W(0) != 0; (N4) u(0) parallel to B(0), with u = N/W | g0 != 0; the axis-type condition a(0) = 0. (N4) is two conditions, but the extra one, u_x(0) = 0, holds for every sigma-odd chi |
| h0 = -d_x d_z chi(0), g0 = W(0)/2, s0 = s(0) | h0, g0 (W = 2 g0), s0 |
| nominal stage w: the coefficients of T and D of degree w - 4; "stage <= L" means degree <= L - 4 | nominal stage of M25's line system; qexp's raw rows are the Cartesian T and D by degree, stages 5-11 ([8da8c3b8], M71 REVIEW verdict 14) |
| m(x) = u_y + i u_z on l, with n_j = nr_j + i ni_j; s(x) = S_u(e_x, B x e_x), with s_j | m = 1 + pX + n2 X^2 + ...; the strain s; same names |
| (ii-a): n2 = 0 | both targets: nr2 = 0 (first) and ni2 = 0 given nr2 = 0 (second) |
| (ii-b): s1 = 0 and n3 = 0 | s1, nr3, ni3 [cefabb8d] |
| the experiment's b, g, a (its PROOF.md) | b = -h0, g = g0/2, a = -2 s0 (`swarm/M112/REVIEW.md`, "Conventions"; checked by `swarm/M112/review/forward.py`) |

## How it was checked against the code

- **M112's review** (the writer left no notes):
  - M112 states that the conventions agree with the graph's (h0, g0, s0 and the nominal stage). It established this
    by reading, not by computing (`swarm/M112/REVIEW.md`, "Conventions").
  - `swarm/M112/review/forward.py` is an engine written from the statement's definitions, using exact truncated
    series over Q. It checks the experiment's jet recursion against the statement at stages 6-8 (logs
    `review/forward_K5_a.txt`, `forward_K7_a.txt`, `forward_K6_s0.txt`). Negative control: adding a harmonic
    sigma-odd quintic breaks T and D.
  - It does not compare the statement with qexp or with any other project engine.
- **The writer's own checks.**
  - In its final message the writer reported exact comparisons over Q with qexp (`swarm/M31/qexp.py`). That message
    survives only in the orchestrator session's transcript.
  - Its scripts (`mine.py`, an implementation of the statement's definitions, and `check_A.py`, `check_BC.py`,
    `check_D.py`, `check_E.py`) were left in that session's scratchpad without output. M116 copied them unchanged
    into `statements/AX.checks/` (they put `/home/d92/Code/mhd/swarm/M31` on the path for qexp) and reran each on
    28 Nov with `swarm/sw run` from the repository root (qexp at commit 5a493a2; a few seconds each); the outputs are
    the `.out.txt` files there. Internally checked only: nobody has reviewed these scripts.
  - The rerun: `check_A`, `check_D` and `check_E` end with ALL OK. `check_BC`: test B passes (both seeds, with the
    negative control), and test C's stage-5 part agrees with (16 h0 + g0) s1 = 0 on all six seeds; its stage-6/7 part
    prints FAILURE (exit status 0 nevertheless): relation 1 holds, but the sampled (nr3, ni3, s2) did not vary and
    the extension to stage 7 was inconsistent on both seeds. Stage 7 is what `check_D` tests by another route.
    Whether that sub-test was meant to pass is not recorded; the writer's report below does not mention it.
  - The writer reported that these passed:
    - A: chi built from qexp's coordinates at L = 6-8 gives back h0, g0, s0, s_j, n_j, a_j, the normal form and
      u(0) = e_y. Hess chi(0) and Du(0) match M40's matrices.
    - A': chi in the statement's normal form gives back qexp's c_1 and c_3, so the jet spaces and the conditions
      coincide.
    - B: at stages 5 and 6, the statement's jets satisfy qexp's reduced conditions; a negative control fails them.
    - C: on s0 = n2 = 0, stage 5 is solvable exactly when (16 h0 + g0) s1 = 0, and stage 6 forces M31's first linear
      relation among nr3, ni3 and s2.
    - D: at stage 7 on s0 = n2 = 0, qexp's points satisfy all 40 of the statement's conditions. Breaking only M31's
      second relation violates exactly one condition, T[2,1,0].
    - E: symmetric jets at stage 9 satisfy all 112 conditions and have s0 = s1 = n2 = n3 = 0.
  - Not covered, by the writer's own account: the case s0 != 0 at stage 7, point by point, and the stage-8 slice
    check, which did not run.
- **Open:** an independent check of the statement against qexp, using random jets, conditions computed both from
  the text and from qexp, exact over Q, including s0 != 0 at stage 7 and stage 8; and an explanation of `check_BC`'s
  stage-6/7 FAILURE. Until then this statement's agreement with the code rests on the writer's unreviewed scripts.

Used by: `~/Code/astra-AX/` (copies in `swarm/M112/astra/`); review `swarm/M112/REVIEW.md`.
