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

## Round 1 result (11:14 local)

Three NEW toroidal GS seeds with nonconstant I have exact rank_Q J9=673,
nullity58. Evidence: six nonzero minors (40009,40031), X18's proved upper
bound, and independent full polynomial Jacobian assembly agrees on all
559215 entries per seed/prime. Exact force balance and guards pass.
Files: `gs_examples_certificate.py`, `gs_examples_symbolic.py`,
`examples.md`, `runs/gs_examples_{rank,independent,symbolic}.{json,txt}`.
All six main/audit runs ended. Certificate agent is attempting an optional
small-order axis determinant coefficient to sharpen the genericity bound.

Family: psi=(R²-1)²+(cR²+d)z²+eH6,
H6=R6-12R4z²+8R²z4-3R²+2, P'=-(8+2c), I²=Q-4d psi.
Cases (c,d,e,Q)=(2,1,0,4),(1,-1/2,0,3/4),(2,1,1/24,43/12),
all at R=1,z=1/2 where I=1. Compact sublevel components containing
these centers are proved separately from finite-jet calculations.

Genericity proof in preparation: automatic U near elliptic axis, fixed
cleared Jacobian minor expanded there; coefficients are rational in
finite CK axis/profile data. Known witness makes a finite coefficient
polynomial nonzero. This gives open density in full analytic Cauchy data,
and algebraic exceptional sets in arbitrary finite polynomial-data families.
No infinite-codimension or complete exceptional classification claim.

## Round 2 proof and sharpening (11:21 local)

`genericity.md` proves open dense stage9 regular centers for the full
analytic elliptic-axis CK data class (profiles allowed to vary). The
exceptional-everywhere sets are proper relative real algebraic sets in
finite polynomial-data families by Noetherianity; in full analytic data
they lie inside a proper finite algebraic cylinder. No classification of
the real exceptional zeros or infinite codimension is inferred.

New exact axis determinant calculation: the fixed X25 cleared673-minor
at the original c=2 Solovev seed, centered along (1,0,t), has mod40009
order113 and coefficient25905. This proves its rational coefficient
[t^113]Delta is nonzero (does NOT prove lower rational coefficients zero).
Same minor at a second prime is being replayed. Thus N=113 replaces the
crude degree bound13460; coefficient data through123 suffice. Script:
`axis_minor_valuation.py`, `runs/axis_minor_valuation_40009.{json,txt}`.

Root inspected exact interpolation/Schur algorithm: entries degree<=20,
21 interpolation nodes, independent extra evaluation checks; successive
invertible-block Schur complements and division by t preserve valuation
and leading coefficient with tracked permutation signs. Finite precision40
is sufficient because final unit appears with16 degrees still retained.

Axis-mode work yields lower-order restrictions for invariant modes that
EXTEND across the elliptic axis: psi_Rz=psi_RRz=psi_zzz=0. An all-order
reflection/triangular extension and exact first even obstruction are under
proof audit. These conditions are not claimed for arbitrary local off-axis
rank exceptions. Consolidated `theorem.md` is being audited.

## Round 3 completed results (11:22 local)

- Both exact finite-field axis calculations completed: the SAME fixed
  cleared minor has coefficient[t^113]25905 mod40009 and18025 mod40031.
  `axis_minor.md` proves the algorithm and nonvanishing. `genericity.md`
  now uses E113 and data through123; δ113=0 alone is also an explicit
  necessary condition for no regular center. Source indices copied into
  `runs/axis_minor_source.json`. All interpolation/Schur jobs ended.
- `axis_conditions.md` proves a genuinely new restricted classification:
  an invariant non-Killing strain mode extending to an elliptic circular
  axis forces up/down reflection symmetry. With I,P,rho fixed, every
  radial Cauchy derivative from degree5 onward is forced by f'',f''',f''''.
  This is infinite codimension only for the invariant axis-extended mode
  subclass, not the full exceptional-everywhere locus.
- Root and genericity subagent independently checked the all-order
  triangular proof and compact-torus topology. Exact degree4 symbolic
  closure reproduces X25's independent cubic and verifies coefficient1/3
  of the fifth radial derivative. All symbolic runs ended.
- Consolidated `theorem.md` states genericity, exact finite-family
  algebraicity, the fully qualified global no-nearby-QS theorem, three
  new toroidal examples, and the restricted mode theorem. Final audit
  file is being completed; no calculation is active.

Remaining open: actual existence/classification of exceptional tokamak
seeds, whether all-stage rank failure supplies a compatible convergent
local mode, and local-to-axis/periodic continuation. The presented
necessary cylinder/Noetherian ideals do not decide their real zero sets.
No efficient further complete elimination or extension proof is available
from this lane; additional finite rank samples would not settle these
structural gaps. Stop after final audit/result sync, not before.

## FINAL STATUS

FINISHED. `result.md` records every result, evidence level, files and
remaining structural gaps. `theorem.md` is the theorem index;
`proof_audit.md` independently accepts genericity/global arguments,
compact-torus topology, exact minor inference, and the restricted
all-order reflection/triangular proof. No corrections were needed.
All computations and delegated substantive work have ended; six primary
minors replayed successfully. There is no FOUND and no universal
classification of exceptional tokamak equilibria. The completed results
are genericity with explicit E113, three new exact toroidal certificates,
and restricted invariant-mode infinite codimension. No additional run
or unrecorded promising variant remains active. Final sync and stop.
