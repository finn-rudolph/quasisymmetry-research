# X87: level 6 with pressure on classes

The problem is `swarm/X85/REVIEW.md`, Next steps 1 (open question 3), then Next steps 2 (the pole table only).

## The problem

**Setting** (X85's): X28's hierarchy with pressure and current (Theorem B, phi-independent particular beta branch,
I0 = 0), B0 = eta = 1, arclength s, nu != 0; M23's variables P = kappa'/kappa - nu sigma, T = tau - I2 + nu/kappa^2.
X28 order n is level n + 1. Level 6 (X28 order 5) has four rows, C52, C53, C54, Q5: the u^2v^2, uv^3, v^4
coefficients and the ODE of the terminal residual of [E2]_6 (`swarm/X31/fifth_theorem.md` Sec. 1). Which new
constants enter them is part of the answer: M23's class engine uses B5's six coefficients, j4 and I6; the review's
"Tools and techniques" 3 also lists p_psi's q^2 coefficient.

1. **Exporter.** Extend the referee's `swarm/X85/review/indep_rows.py` (constant curvature, levels <= 5) to level 6,
   on classes with varying curvature as well (classes on which the axis functions are polynomial or Laurent in one
   orbit variable). Import nothing from M23's or X31's engines: they are what it is checked against. Validate it:
   - on the known level-6 failures [1c5c866f]: M23's nonconstant zero-quadrupole class (X31's Theorem F: no level-6
     constants exist at any A > 1, nu, I2; rows to compare in `swarm/X31/fifth_build.py`), and X31's unique physical
     level-5 point on its new component (nu = 2 omega; the profile-free coefficient C54[kappa^4] ~ 8.5094e-5,
     `swarm/X31/pressure_fifth_exact.py`);
   - on a Killing (helical) germ, which must pass.
2. **Matrix and orbit ranks.** For variable curvature (any germ of levels <= 5, kappa nu != 0, no symmetry): the
   new-constant part of the level-6 rows, by the variation method of `review/indep_level5.py`; its pointwise rank and
   its rank along level-<=5 orbits, with every degenerate stratum. Is level 6 again equivalent, on a full-rank subarc,
   to constancy of explicit rational functions of the lower state (X85's rational recovery one level up)?
3. **If time is left: the pole table** (Next steps 2). On an algebraic non-Killing orbit with varying curvature, the
   places of its compact normalization where kappa has a pole or a zero, at levels <= 6: the pressure analogue of
   X73's table [58f63063], used as X75 used it [c398917b]. The review's "Tools and techniques" 1-2 are the tools.
   Control: M23's curves F4 = D4 = 0 and X31's point are algebraic level-5 orbits with varying curvature, so their
   places must survive the level-5 table and leave at level 6.

## What is known

- `swarm/X85/REVIEW.md`, verdicts 1-4 and 7, all accepted: constant curvature is closed at level 5 ((CC_p)), so only
  varying curvature is open; the level-5 matrix, orbit ranks and recovery; the referee's exporter, with rows
  identical to two other exporters. Pressure (R5) is false at level 5 ([1c5c866f]), so any pressure rigidity chain
  runs at level 6.
- Level 6 with pressure exists only on two classes, in M23's engine family: `swarm/M23/engine_g0_5.py` (M23
  `theorem.md` Sec. 8), X31's `fifth_build.py`, `fifth_direct_audit.py`, `pressure_fifth_exact.py`. Fully symbolic
  EngineP at order 4 does not fit 2 GB; the variation method does.

## What is wanted

The validated exporter with its scope; the level-6 matrix and the rank table with every guard; the recovery
statement, or the stratum where it fails. Name the evidence of each statement.
- **If it works:** level 6 with pressure is a finite set of explicit conditions along level-<=5 orbits, the base of
  any (R6_p). A counterexample can still live where the recovered level-6 vector is constant: on algebraic orbits
  (item 3 attacks them), on transcendental ones (the pressure analogue of (T)), on rank-deficient strata, and off the
  branch (nu = 0, eta = 0, resonant beta, tubes off X28's branch).
- **If it fails:** a validation mismatch means one engine is wrong, and [1c5c866f] rests on M23's and X31's: report it
  at once (`URGENT` in the status line). A rank drop on moving orbits leaves free level-6 constants there: name that
  stratum; it is where a level-6 counterexample would be sought.

Not your task: X82's branch question, the level-5 rank-5 stratum (X85 open question 2), other branches.

## Setup

In the repository, with the cluster. Astra (Codex), effort max. Cores 8-11, 4 GB on the workstation (`swarm/sw run
X87`); heavy steps go to the cluster. Time limit 4 h from 5 Dec 10:10.

## Reading

- `rules/LANE.md`.
- `swarm/X85/REVIEW.md` and `swarm/X85/review/` (`indep_rows.py`, `indep_level5.py`, their transcripts);
  `swarm/X85/level5_structure.md`.
- The validation targets: `swarm/M23/theorem.md` Sec. 6-8; `swarm/X31/fifth_theorem.md`; `swarm/X31/result.md`
  Sec. 3-4.
- For item 3: graph facts [58f63063], [c398917b] (`swarm/sw facts show <id>`).

## Continuation (5 Dec 13:20, 3 h)

The pole table at levels 5-6 (`REVIEW_1.md`, Next lanes 1): exclude each of the three pole types of the curvature on
algebraic orbits with varying curvature, the pressure version of X75 [c398917b]. Start with the bounded-tilt,
bounded-speed type; M23's curves and X31's point must pass level 5 there and fail level 6. Time limit 3 h from 5 Dec
13:20.

## Continuation 2 (5 Dec 15:15, 4 h)

The bounded curvature poles with r = -1 at level 6 (`REVIEW_2.md`, open question 1, Next steps 1 and 4): exclude
them, or name the stratum where one survives. M23's class sits at r = -1 and is the control: it must fail there by its
five-power unit. Time limit 4 h from 5 Dec 15:15.
