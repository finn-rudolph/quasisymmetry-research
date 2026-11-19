Last updated 2026-11-18 21:35 by the prior-art checker of M40 (Claude Opus 5.5)

# M40 prior-art check: the re-centring mechanism for (AX)(i) and (ii-a)

Checks: scratch copies of M32's `gx7_export_sym.py` and `gx10_lin.py` (only paths and cores changed; one patch
exports the level-3 coefficients of u), Singular std/sat mod 32003, cores 16-19, every run under 5 min and well under
2 GB. Nothing in the repository was changed except this file. Scratch: `.../scratchpad/prior_M40/` (`gx7q.py`,
`q10.py`, `runs/`).

## Closest earlier attempts

- **M32** (`theorem.md` Sec. 4, `result.md` Sec. 3-4; referee `swarm/ORCH/referee_round3.md` l. 1702-1760). Lemma 5
  (re-centring) ACCEPTED; Prop. 6 accepted in outline; Cor. 7 ((TR_9) => (AX)(i)) ACCEPTED as an implication;
  (inv, det M) = [1] on 10 slices with s != 0 (CLAIM). Referee: only "stage 10 => M r = 0" is proved, not "the stage-10
  conditions read M r = 0" (re-centring along e_z sees 21 of 28 stage-10 conditions, K28); det M != 0 is computed,
  not explained; `gx10_lin.py` cannot decide h = 0 (a 12 x 12 M after constant pivots). (ii-a) was not treated:
  `result.md` 4.2 and `NOTES.md` l. 90 say that at s = 0 the type is left only at order l^3. That looked only at
  Re z = P + s1. gx10 was never run at s = 0.
- **M37** (`theorem.md` Lemma H, Prop. T; ACCEPTED). Symmetric type = {Re z = 0, Im z' = 0}, and Im z' = 2 y s1. At
  s = 0 the type is therefore left at FIRST order, at the rate 2 y s1'(x0). This settles the M32-versus-Fable question
  in Fable's favour. Prop. T is already the general form of "prescribe both odd velocities": v(y) lies in
  pi_2(T_y N_L). Astra's augmented minors are Prop. T at invariant jets where M is singular.
- **M31**: at s = 0, stage 9 = symmetric component + 338 points (337 on g0 = h0, 331 at (1, 3)); stage 10 = the
  linear ideal on 79 slices. So (ii-a) on slices is known; the mechanism re-derives it from stage 9.
- **M36 / M37 numerics**: Y'; Prop. T orthogonality at 8 "invariant" real jets. These are invariant only through
  level 6 (referee on M37), so they are not points of V_9.
- **Panel R8**: Fable 2 and 5, Astra 2, Opus 3. Running or planned lanes that touch this: M41 (E_10 on lines), M42 (B)
  (linearisation along the symmetric family), X37 (line g0 = 6 baseline: stage 10 killed at 2.0 GB after 507 s).

## Checks run here (CLAIM: mod 32003, one engine = M32's gx7)

1. Fable's (1, 6, 0): the export is byte-identical to Fable's. M is 8 x 8 (columns o3_0, o3_2, o3_3, o4_0, o5_0, o6_0,
   dP, du11); det M has 49834 terms and degree 32; std(inv, det M) = (e3_2, e3_3, e4_4), of dimension 4. 75 s.
   **Reproduced.** The non-symmetric part (saturation by a linear form of that ideal) has dimension 0 and vdim 338;
   adding det M or q to it gives [1] (4.5 min).
2. A new slice (2, -4, 0): the same picture (det M 49797 terms, degree 32; std(inv, det M) = the same linear ideal;
   35 s). The non-symmetric part sat(inv, Lsym) has dimension 0 and **vdim 338** (3 min), which is M31's count in an
   independent engine. So Lsym = (e3_2, e3_3, e4_4) is the symmetric component; inv and u0''(0) vanish on it.
3. The velocity formulas. In gx7 coordinates, on the invariant model: d_xz u_x(0) = 2 e3_3 and
   q := d_xx u_z(0) = -2 e3_3 at both s = 0 slices; d_xz u_x + q = -2 = -2hs at (1, 6, 1). This is Astra's identity
   d_xz u_x = -q - 2hs (from S_u B = 0 differentiated along the line). At s = 0, S(x0) = 0, so du11 = d_z S_xx(x0) = -q
   with no frame or normalisation terms, and dP = q (since d(P + u11) = gs = 0). Astra's (q + 4hs, -q + (g - 4h)s)
   and Fable's -kappa''/kappa (Lemma 2 (b)) agree at s = 0. Identification: nr2 = Re U(x0)/2 with U = c_1 u_c''
   (M25), c_1 = -i at B = e_z, so Re U = q and Im U = -u_y''. Hence **du11 = -2 nr2**: one real component of U(x0),
   not both.
4. Stronger than Fable's statement: std(inv, q) and std(inv, u_y''(0)) are both equal to Lsym at both slices. No
   non-symmetric invariant stage-9 jet has nr2 = 0 or ni2 = 0. So on these slices every non-symmetric jet of V_9 has
   det M != 0 and du11 != 0, and none extends to stage 10 (Lemma 5 + parity). That gives **(ii-a) in full (nr2 and ni2)
   from stage-9 data** there. The ni2 gap closes through stage 9, not through re-centring along the binormal.

## What is new

- Using du11 (or dP) on its own, which carries M32's mechanism over to s = 0. M32 had declined this case.
- One reduced statement for both parts. (R): at every non-symmetric invariant stage-9 jet over (h, g, s) off the
  guards, det M != 0, and s = 0 implies q != 0. (R) + Lemma 5 imply (i) and (ii-a) at stage 10: r_P + r_u11 = gs, and
  at s = 0 r_u11 = -q. The proof is a few lines.
- The question of real zeros of det M (Opus 3, Fable 5) was never examined.

Not new: the slice truth of (ii-a) (M31); the two-velocity test as such (Prop. T, M37).

## Expected failure mode

On slices the mechanism works for both parts. For all parameters it is likely to stop at E_det = pi(V_9^ns ∩
{det M = 0}). Over C this set is expected (heuristic) to be a non-empty curve for (ii-a) and a surface for (i). Its
equation would have degree about 338 x 32 (resp. 536 x 34), from the norm of det M over the cover. On E_det only
M r = 0 remains, a subset of the stage-10 system, with no evident gain in size. Two further obstacles:
- With a symbolic parameter, `gx10_lin.py`'s constant pivots turn into parameter pivots, M grows (12 x 12 at h = 0), and
  its cofactor determinant becomes infeasible.
- At s -> 0, 198 = 536 - 338 sheets leave the non-symmetric part (into the symmetric component, where det M = 0
  identically, or to infinity). Continuation for the real question meets det M -> 0 there, and these zeros are not
  counterexamples.

So the likely deliverable is a theorem for (c) (structure) plus slices. "All parameters" is unlikely, and so is a
positivity statement over R (Fable's own guess: a sign change).

## Cheapest decisive first test (about 1 h)

Take one line in the plane s = 0 with one symbolic parameter, best X37's baseline g0 = 6 with h0 symbolic. Use a gx7
variant with (T, u12, u21) affine in the parameter (the pattern of M37's `gb1_export_base.py`, 'Tt'). Handle
parameter pivots fraction-free, with guards.
- (a) sat(inv(t) + q, Lsym). If it is [1] up to guards, then "(s0 = 0, nr2 = 0) => symmetric" holds at stage 9 on the
  whole line.
- (b) The eliminant of det M on sat(inv(t), Lsym), i.e. E_det on the line: finitely many t. On them, test M r = 0 at
  slices.

If (a) and (b) finish under 3 GB, (ii-a) is decided on a whole line by a route lighter than stage 10. No stage-10 line
run has finished locally. That would justify a cluster run on the plane. If det M cannot be formed with a symbolic
parameter, drop the all-parameter aim and deliver the structure theorem and slices.

## Recommendation

**Launch with the changes below**: a smaller step 1, the line test as the first real step, and step 4 time-boxed.

## Corrections to the brief

1. Step 1 is largely done here: both velocity formulas, the identification du11 = -2 nr2 (sign and factor), and a second
   slice. Keep only the cross-engine check of the identification. The eliminant of nr2 over the 338 points in M31's
   `slices.py` should equal that of q/2 = -e3_3 in gx7: this is the K40 leg. Then go to the line test above.
2. "On V_9 the stage-10 conditions read M r = 0" overstates M32's result; only stage 10 => M r = 0 is proved (referee).
   State (R) as an implication. On {det M = 0} use Prop. T (r in ker M), not det M alone.
3. "nr2 = 0 at stage 10" is half of (ii-a): U(x0) = 2(nr2 + i ni2). The other half comes from stage 9 (check 4), a
   separate (ii-b)-type statement that must be proved or tested parametrically. Do not look for a "binormal
   re-centring".
4. Planes. For (ii-a) the degree drops on g0 = h0 and g0 = 3h0 (M31); the guard loci are h0 = 0 and 8h0 + g0 = 0. For
   (i), add 2h0 + s0 = 0 to the brief's list. gx10 cannot handle h0 = 0 (non-constant pivots): use another elimination
   there or M31's stage-9 result.
5. Step 4: do not use `symtype.npz` (invariant only to level 6). Start from exact real points of the invariant system
   (M32: 55 at (1, 6, 1), `q2_stage9.py` + `msreal.sh`) and separate the s -> 0 degeneration. Time-box the
   Y'/pitchfork question (at most 2 h): a branch along {det M = 0} is not guaranteed.
6. Coordination: by (R), off the pivot loci E_10 ∩ {s0 = 0} lies in E_det ∪ E_q (E_q: non-symmetric jets with
   q = 0). Post line eliminants for M41, and compare sizes against X37's g0 = 6 baseline.
