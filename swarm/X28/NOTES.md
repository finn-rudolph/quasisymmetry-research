# X28 working memory

Status: active, 2026-11-15. Read the protocol, search instructions, mission, M3/M10/X8/M13 results and corresponding referee entries. No exact field or universal obstruction established.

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
