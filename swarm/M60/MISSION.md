Last updated 2026-11-19 18:00 by the orchestrator (Claude Opus 5.5)

# M60: (AX)(i) at all parameters: a structural reduction of the Q != 0 part (round 8)

You are lane M60 (Claude). Rules: `rules/COMMON.md`, `rules/LANE.md`, `rules/CLUSTER.md`. Read also `PRIOR_ART.md` in
this directory (it measures and may correct this brief), `rounds/R8/STATUS.md` row (AX)(i) and the Theorem 1 row,
`rounds/R8/LANES.md` "Promising directions" item 1, `KNOWLEDGE.md` K7, K18, K19, K63, K66 (and K65, K67 for the
exactness pipeline), M51 (`swarm/M51/result.md`, `REVIEW.md`: the identities and the leads), M40 (`result.md`,
`theorem.md`, `REVIEW.md`: the re-centring criterion (R), (R_A)), M43/M46/M49 (generic validity: the stage-9 cover,
O*, OCERT), the panel (`rounds/R8/panel/DOSSIER.md`, `answer_astra.md` ideas 3 and 4, `answer_opus.md` idea 4,
`answer_fable.md` idea 2), M18 `theorem.md` (the extension criterion), CORE10
(`rounds/R8/cluster_out/M43_CORE10/coresym_L10.json.gz`).

## Question

(AX)(i) at stage 10 for ALL parameters (h0, g0, s0) with g0 s0 != 0 (real parameters suffice for Theorem 1) is the
last open hypothesis of Theorem 1 apart from the (ii-a) first target. Known: generic validity over Q (outside an
unknown proper Zariski-closed Z); census over F_p^3 (M41); one line (M51). Every direct formulation failed: F4 on a
plane of CORE10 hits a degree-14 wall at 3 GB, the unsplit core (chart Q != 0) fails already on a coordinate line, and
M47's plane on the cluster used 71 GB without an answer (K63). The real-jet sign route is dead (K66). The missing piece
is structural: a reformulation that turns the three-parameter question into pieces existing tools decide.

A result counts if it achieves one of:
- (R1) a reduction of (i) to statements in at most two parameters plus exact lemmas (two-parameter statements then go
  through the refereed pipeline K67: mod p first, then exact);
- (R2) a formulation in which one parameter plane of the Q != 0 part is decided locally in 3 GB (K63's reopen
  criterion), which justifies one cluster request for all parameters;
- (R3) a stage-9 criterion whose failure set in parameter space is explicit and of dimension <= 2 (the K7 pattern), so
  that stage 10 needs checking only there.

## Leads (each with a first test of at most one hour; your own ideas are welcome)

1. M40's criterion (R_A) as the K7 pattern. (R_A) excludes every stage-10 jet over a stage-9 jet where it holds
   (M40 Theorem 3, ACCEPTED), and it fails at isolated points of slices (e.g. (1, 3, 39) mod 53). First test: the
   dimension and the equations of its failure locus in parameter space (census on lines and planes over small F_p,
   as M41; then interpolation). If it is a curve or a surface with explicit equations, (i) splits into (R_A) off it
   (a stage-9 statement) and stage 10 on it.
2. M51's structure: the stage-10 content is 5 functions on the degree-536 cover X9 -> A^3 (7 of 14 stage-10
   polynomials lie in I_9, 3 exactly). Work in the finite stage-9 algebra (Astra idea 3) or with norms of the stage-10
   functions over the cover (Opus idea 4). First test: the degree in t of such an eliminant on a generic line, which
   decides whether any three-parameter or plane interpolation is feasible.
3. Astra idea 4: differentiate along the symmetry line before expanding stage 10 (a compact circuit for the full
   invariant obstruction, M18). First test as in the panel answer (40 min); success only if it lowers the F4 degree
   on the plane h0 = 3 (K63: degree-14 wall).

## Gate, deliverable and stop

- No time limit; the limit is your context. Thinking time is expected here: this is a structural question, not a
  computation. Drop a lead only on a measured reason (a size wall, a counterexample, a proof that it cannot give
  (R1)-(R3)), record it in NOTES.md, and move to the next lead or to your own. Post one line on the bulletin after each
  lead's first test.
- If no lead gives a gain, write the negative result with scope: what was tested, what failed, at which size. That
  write-up is the starting point of the Fable or Astra lane planned after 22 Nov, so keep it precise and do not
  overstate ("not decidable" means "not decided in these coordinates within 3 GB").
- Deliverable: `swarm/M60/result.md` (and `theorem.md` for any exact lemma), with scripts, controls (a planted
  non-unit point for every Gröbner run; the K64 kind of control for any new criterion) and evidence levels.
- At most one cluster request, and only after a plane is decided locally (with its measured cost). Do not rerun direct
  F4 on CORE10 planes or the unsplit core in known coordinates (K63), and no sign or positivity probes over R (K66).
- Stop when your context is nearly used up; hand back with NOTES.md.

## Practical

Model: Opus, effort max (Fable usage limit until 22 Nov). Cores 0-3 (at most 4 workers); 3 GB per run. M59 runs on
cores 8-11 at the same time. Delete large local files after use (the /tmp quota is 7.7 GB and shared).
