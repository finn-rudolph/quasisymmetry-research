# X28 working memory

Status: active, 2026-11-15, 19:18 UTC. Formal axis reduction proved and independently audited. No exact field or universal obstruction established.

## Scope and evidence

- Work only in this directory. Python only via `swarm/sw run X28`; one heavy process at a time, memory <=4 GB. Parent alone syncs.
- M10's factorisation of the fourth-order obstruction through `(etabar,iota0,p'(0))` is a numerical local derivative observation, not a proved global factorisation. Referee requires connected fibres for a global inference. Its four-versus-three count is not a zero exclusion.
- X8's vacuum terminal compatibility and completion are proved formal statements; the nominal third-order function count is already -1. Neither count nor positive local numerical residual excludes all axes.
- Formal coefficients are not an all-orders field and do not pass the search acceptance tests.

## Current round

1. Subagent `nearly_circular` investigates an exact M10 reduction; owns `circular_*` files.
2. Subagent `third_order` derives explicit Frenet-frame vacuum lower-order elimination and periodic solvability; owns `vacuum_*` files.
3. Parent derives the pressure terminal identity / lower-order magnetic differential equations and audits the reductions.

Read: `swarm/P2/nae.py`, `swarm/P2/near_axis.md`, `swarm/M3/quadratic_form.md`, `swarm/M10/result.md`, `swarm/X8/{result,terminal_reduction,function_count,method}.md`, `swarm/M13/result.md`, reference near-axis section (lines129-305), referee M3/M10/M13/X8 sections. More targeted source reads next.

Next: explicit MHS terminal compatibility, pressure beta solvability including resonances; exact symbolic verification, then integrate a theorem file and assess whether any promising structural exclusion remains.

## Round 1 results (19:18 UTC)

- **LEMMA:** `vacuum_reduction.md` eliminates x2 and x3 by a finite Frenet polynomial recurrence. The sole remaining binormal function at each level is fixed algebraically when nu!=0. The physical second-order condition is one scalar differential expression Q2; third order adds two Q3 expressions. This is necessary and sufficient for smooth formal P4 completion with prescribed QS strengths, on a regular closed axis with eta!=0, curvature>0 and nu!=0. No symmetry assumption, no convergence or universal inconsistency claim.
- **LEMMA:** the shear coefficient in one Q3 condition has a strictly positive denominator, yielding explicit j(phi), which must be constant. Weighted Fredholm integrals are written; forcing sign remains unknown.
- **LEMMA:** `pressure_terminal.md` proves the full MHS terminal identity and completion, solves beta through degree3 on the specified nonresonant/particular branch, and gives the pressure version of the eliminated Q2/Q3 recurrence. Resonant homogeneous beta modes explicitly retained as outside that special branch.
- **LEMMA:** the vacuum sigma integral implies planar axes have nu=0 and smooth bounded nearly-circular families have nu=O(eps^2). Proof in `vacuum_reduction.md` Sec6.
- Independent algebra review: `audit_reduction.md`; exact kernel checks n2..8 and determinant signs: `runs/audit_kernel.txt`. Exact pressure source checks all passed: `runs/pressure_checks.txt`.
- M10 interpolation attempt: exact similarity normalization of a saved numerical seed reaches residual2.8e-14; prescribing nearby rational first data produces a huge tangent step (18.4 for a0.00167 parameter change). This failed conditioning experiment proves neither obstruction nor factorisation. Agent assessing whether the new eliminated recurrence makes a symbolic circle computation practical.

Next round: finish a reusable exact recurrence/control; try the smaller circle reduction before honestly deciding whether M10's zero set remains out of reach. Keep the new proofs distinct from numerical M10 claims.
