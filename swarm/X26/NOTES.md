# X26 continuation memory

Status: ACTIVE, 2026-11-15. Mission/protocol and referenced X18/X25 proofs read;
referee X18, X20-X25 and current bulletin inspected. No new theorem claimed yet.
All writes confined to X26; only root syncs; Python through `swarm/sw run X26`.

## Objective and distinctions

Make genericity of at least one X18-regular point precise for analytic GS
solutions with elliptic circular axis, derive necessary exceptional data,
and certify further toroidal seeds (including nonconstant I). End with
`theorem.md` and `result.md`, keeping finite jets distinct from fields.

Accepted input: X18 regular rank r9=673 (731 columns, nullity58), X25
compact-torus Solovev witness and global corollary. One regular center
implies V(B)=Killing by adjugate propagation. The reverse implication from
failure of all finite rank tests to an actual strain mode is NOT proved.
Nor does absence of periodic modes settle nonperiodic local germs.

## Current round and delegated work

- root: read sources, scrutinize topology/genericity and derive finite
  analytic determinant conditions at the axis, integrate and audit proofs.
- genericity subagent: natural CK axis/profile parameter space, proper
  analytic exceptional subset, careful infinite-dimensional formulation;
  output `genericity.md`.
- axis_exceptions subagent: low-order necessary axis conditions for general
  modes, scope of toroidal exceptional classification; `axis_conditions.md`.
- certificates subagent: sequential exact two-prime stage9 certificates at
  2-3 further explicit toroidal GS seeds, nonconstant I and shaping;
  `examples.md`, scripts and `runs/` artifacts. This subagent owns the
  single heavy compute slot. Other workers do no heavy Python in parallel.

## Next

Establish the natural parameter class and guard behavior near an elliptic
axis. Check each claimed genericity/topology implication and independently
audit new exact seed assembly. Sync after each notable result and at most
10 minutes between updates. No numerical CLAIM/FOUND at present.
