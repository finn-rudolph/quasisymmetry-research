# X34 working memory

Status: FINISHED LOCALLY, 2026-11-16. `result.md` and `theorem.md` are
the final inventory. X30 mode3/4 chart covers fully certified over Q;
M22 generic-Z2 plus W=-30 cubic slice proved; X33 exact smaller models
proved but Q exclusions unresolved; X29/X27 Q jobs handed to cluster.
All local runs ended. Remaining work requires larger certificate
computations, with explicit verifiers/jobs saved under `cluster/`.

Read protocol, SEARCH_INSTRUCTIONS, mission, referee sections X27/X29/X30/
M22/X33, and the referenced certificate methods. Network and installations
are forbidden; only this directory is writable; only root invokes sync.
Python runs through `swarm/sw run X34`; one heavy process total, <=4GB.

## Round 1: preparation

- Priority 1: X33 slices k3_1,...,k3_9=0, and the same except k3_6=42.
  Saved exact-Q reduced models are available; 8/9 effective variables,
  degree <=5. Existing rational lift attempts timed out at 90--120 seconds.
  W is constant 216 or -120, so no variable saturation needed for these
  particular ideals. Root investigates exact membership certificates.
- Delegated preparation (same lane, disjoint files): x30_cert works on
  mode3/4 eta=+-1 resultant certificates; x29_cert on fixed vacuum slices/
  a=0 line; m22_audit on cheaper generic B(9) method and existing cluster
  job. No delegate may start a heavy job without the root's slot grant.
- M22 generic exact lift job 29267109 is already on the cluster and must
  not be duplicated. Large new jobs will be packaged here with an ASK.

Evidence policy: modular unit ideals remain CLAIMs until an exact rational
identity or fully verified equivalent certificate succeeds. No finite-jet
result proves a magnetic field, a full second-jet locus, or nested tori.

Next: inspect reduced X33 ideal structure; try bounded exact certification;
give serial heavy slots to the later-target preparations; keep every
artifact below 2MB and record unsuccessful attempts explicitly.

## Round 2: first characteristic-zero success

- LEMMA: X30 eta=+-1 modes 3 and 4, generic x*w*(w-1)!=0 charts,
  are unit ideals over Q. Exact first resultants, rational Toeplitz-kernel
  identities, proved degree/valuation bounds, exhaustive finite-field
  interpolation and degree-preserving coprimality prove this. Independent
  verifier passes for both modes (~5 seconds each). Complete proof:
  `x30/theorem.md`; certificates and source audits in `x30/runs/`.
- LEMMA: their w=0 boundary charts (x!=0) have literal rational Bezout
  identities, 1563 terms each, independently multiplied exactly.
- COMPLETE target 2: both w=1 charts now have chunked literal rational
  Bezout identities (4016 terms each), independently replayed along with
  the w=0 identities. Full chart cover and source audits PASS; proof
  `x30/theorem.md`. With X30's accepted pure-torsion result this excludes
  all nonzero pure-mode3/4 first axis variations at eta=+-1 on the stated
  particular-beta finite P5 branch. General modes/eta/resonance open.
- X33: regenerated a=0 slice without final RREF, 19eq/8vars, degree5.
  Coefficients still large (421 bits primitive). Trying no span RREF at
  all levels before a bounded lift. Source copy `x33_model.py`, driver
  `x33_generate.py`. No X33 Q exclusion yet.
- M22: two globally valid polynomial coordinate changes and division on
  the nonzero-alpha branch reduce generic B(9) from46eq/9vars to14eq/6vars.
  This is a reduction only; exact unit step pending. `m22/reduction.md`.
- X29: sorted-generator lift jobs for nine rational targets exported;
  no new target certificate yet. Heavy modular a0 pilot active,180s cap,
  log `runs/x29_a0_sorted_mod.txt`; delegate polls until ended. Exact-Q
  cluster jobs and independent replay: `cluster/X29_README.md`.
  Optional h0 CRT continuation reuses three modular identities and accepts
  only an exact rational multiplication identity (support agreement alone
  is insufficient); package `cluster/x29_crt_continue.py`.
- X33 no-span generation halved the primitive coefficient bound to213
  bits. New exact directional-pivot reduction prepared: a rational vector
  v with v.grad(f_i) constant permits a polynomial coordinate change and
  constant-coefficient elimination, without losing exceptional strata.

## Round 3: M22 boundary theorem; X29 bounded negative

- LEMMA: at M22 second jet(1,1,1,1,-1), with its zero-strain-line
  conditions and additional cubic k3v0=13/4 (W=-30), every stage9 jet
  has zero quadratic part of u. Proof `m22/theorem.md`; independent full
  source rebuild/reduction PASS; final two-variable ideal has a literal
  46-term rational Bezout identity, independently multiplied.
- Complement H=4*k3v0-13!=0 reduces to10eq/4vars; an unsaturated rational
  lift timed out110s. Full generic B(9) remains open. No local M22 run
  active; original cluster lift remains unduplicated.
- X29 ascending-generator modular liftstd pilot timed out180s, no
  multipliers; no new Q result. `x29/STATUS.md`, completed cluster jobs.
- X33 all-equation constant-direction matrix is fullrank, but the first
  cubic admits a constant directional pivot in k4_9+k5_1. Generalizing
  preprocessing to one pivot polynomial (arbitrary other polynomials
  substituted exactly) can remove a variable without any new guard.
  Second rational slice a42 nospan generation currently running with90s
  cap, output `runs/x33_a42_nospan_generate.txt`; root polls to completion.

## Round 4: X33 exact preprocessing and modular certificate supports

- Both Q slice generations ended. Pivot-specific polynomial shears remove
  1 coordinate at a0 (18eq/7vars) and3 at a42 (21eq/9vars), retaining
  degree5 and all branches. Complete proof and independent replay PASS:
  `x30/x33_pivot_lemma.md`, `x30/x33_generation_audit.md`,
  `x30/x33_affine_audit.py`; models `runs/x33_a{0,42}_pivot.json`.
- Literal modular Bezout identities at32003 produced/verified for BOTH
  models, in3.9s/6.2s. These remain CLAIMs, not Q certificates. a0 uses
  6386 multiplier monomials, defining a6398x6386 rational Bezout matrix.
- Root now computes the rank and a fixed nonsingular modular minor for
  that matrix,180s/4GB cap, `runs/x33_a0_rank.txt`. Poll until completion.
  If the rational left kernel is cheaply reconstructible, its exact
  annihilation plus this minor could prove Q membership by duality.
- ORCH confirmed all9 X29/X27 exact lifts and optional CRT job submitted
  to cluster (bulletin00:12). Do not duplicate these jobs locally.
- a0 support rank completed:4594, nonzero minor19591 mod32003,
  leftnullity1804. This is only a Q rank LOWER bound; no consistency
  inference. Existing dense dual recovery may be expensive at this size.
- Exact unimodular LLL changed the a0 generator basis, reducing maximum
  coefficient bits213->184 without changing the ideal (U*A=B, detU=-1).
  Applied to a42 too. Independent polynomial-combination verifier runs
  before using either model. One180s exact lift of the improved a0 basis
  is next, log `runs/x33_a0_lll_lift_driver.txt`; must poll to completion.
- M22 Q(u)3var lift also timed out60s; no generic identity obtained.
  Improved reduced cluster alternatives being finalized; fullB9 open.
- Improved a0 exact-Q lift timed out180.018s with no multipliers. This
  does not disprove existence of a smaller Q certificate. The concrete
  two-slice improved lifts are ready in `cluster/X33_README.md`.
- Final distinct local attempt: first normalized modular dual basis for
  a0 at1000000007,180s/4GB cap, `runs/x33_a0_dual_p1000000007.txt`.
  This measures left-kernel sparsity/recovery feasibility; only exact Q
  left-product identities plus the fixed minor could prove membership.
  Root must poll this run until it ends.
- Final dual attempt COMPLETED in78.708s: all modular left products and
  constant RHS passed;1804 vectors,2,113,596 nonzeros. Reconstruction
  failed at30bits. This is NOT a rational certificate. Complete modular
  basis saved in bounded gzipchunks. Optional cluster continuation
  `cluster/x33_dual_continue.py` reuses it; no active local run remains.
