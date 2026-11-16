# X34 final local result

Status: **finished locally**, 2026-11-16. All local computations have
ended. Target2 is fully certified in characteristic zero. Target4 has a
new exact cubic-slice theorem. Targets1 and3, and the rest of target4,
remain unresolved over Q; improved, verifiable cluster jobs are saved
and have been requested. No FOUND field or global nonexistence theorem
is asserted.

## Established results and evidence levels

1. **LEMMA: all six X30 eta=+/-1 mode3/4 charts are unit ideals over Q.**
   For each mode n=3,4, the generic chart has exactly the guard
   `x*w*(w-1)!=0`; its two boundary charts w=0,1 have exactly `x!=0`.
   The generic proof verifies exact first-resultant identities, rational
   Toeplitz-kernel identities and determinant degree bounds, then uses
   degree-preserving modular coprimality. The boundary proofs are
   literal Q Bezout identities with1563 terms at w=0 and4016 at w=1,
   independently checked by multiplication. Both source audits and all
   independent certificate verifiers pass.

   Complete proof and reproducibility: `x30/theorem.md`,
   `x30/generic_verify.py`, `x30/boundary_verify.py`, `x30/reproduce.sh`.
   Certificates: `x30/runs/` and `runs/x30_n{3,4}_w1*`.

   Together with X30's already accepted pure-torsion result, this excludes
   every nonzero pure-mode3 or pure-mode4 first axis variation from
   extending quadratically through the stated finite formal P5 hierarchy
   at eta=+/-1. Hypotheses include the unit circular base, stellarator
   symmetry, real nu!=0, sigma0=0 and the specified particular-beta
   branch. Arbitrary retained profiles and doubled second-order axis
   corrections remain free. The result does not cover mixed Fourier
   modes, other eta or extra resonant homogeneous beta data.

2. **LEMMA: M22 B(9) on an additional cubic slice.** At normalized
   second jet `(a,h,k,r,t)=(1,1,1,1,-1)`, impose the stated finite
   zero-strain-line conditions and `k3v0=13/4`, equivalently W=-30.
   Every invariant stage9 vacuum witness jet then has zero quadratic
   part of u, over every characteristic-zero extension field.

   Two global polynomial coordinate changes use constant Bezout
   identities for their coefficients, introducing no parameter guards.
   On the presumed nonzero-alpha branch, exact division and constant
   pivots reduce to a bivariate ideal. A46-term literal rational Bezout
   identity excludes that branch. An independent verifier rebuilds the
   original stage9 source, verifies all reductions and all quadratic-u
   components, and the final multiplication passes.

   Proof: `m22/theorem.md`. Reproduction:
   `m22/verify_reduction.py --source` and
   `m22/lift.py swarm/X34/m22/h_zero.json 1 --verify-only`.
   Run each Python script through `swarm/sw run X34`.
   This is a finite-jet vanishing theorem; symmetric completions are
   compatible with it. Full generic B(9) is not proved.

3. **LEMMA: smaller exact models for the two X33 MHS slices.** At
   X24's fixed generic second jet, fix k3_1,...,k3_9=0 except k3_6=a,
   with a=0 or42. Polynomial shears and global constant pivots give
   equivalent models of18eq/7vars and21eq/9vars, both degree<=5.
   W=216 or-120 is constant, so no nonconstant guard is lost or added.
   The second slice has L=0 and remains a separate rank-drop stratum.
   Verified integer unimodular generator changes reduce coefficient
   heights213->184bits and213->173bits.

   Proofs: `x30/x33_pivot_lemma.md`, `x30/x33_generation_audit.md`,
   `x29/x33_lll_proof.md`. Independent exact replays:
   `x30/x33_affine_audit.py`, `x29/x33_lll_verify.py`.
   Final models: `runs/x33_a{0,42}_lll.json`.
   These are equivalence results, not exclusions.

4. **CLAIM, exact finite-field evidence only: X33 modular certificates.**
   Literal Bezout identities for both pre-LLL reduced ideals were
   checked over F_32003. For a0 the support matrix is6398x6386;
   a4594-square minor has determinant19591 modulo32003, proving only
   the corresponding rational rank lower bound. A complete normalized
   modular left basis at1000000007 has1804 vectors and2,113,596 nonzero
   entries; every column and the constant RHS were checked. Rational
   reconstruction failed at30bits. No Q membership is inferred.

   Files: `runs/x33_a{0,42}_mod*`, `runs/x33_a0_rank*`,
   `runs/x33_a0_dual*`; tools in `cert_tools/`.

## Negative and incomplete results

- X33: the improved a0 rational lift timed out180.018seconds. The
  first dual-basis run completed78.708seconds but produced no rational
  certificate. Continuing over many primes is a large computation;
  the first verified modular basis is retained for reuse.
- X29/X27: an ascending-generator a=0-line modular liftstd pilot timed
  out180.052seconds before returning multipliers. No new Q exclusion
  for the seven fixed fibers, a=0 line or optional umbilic W=-2 fiber.
  The earlier X29 a=0,s=3/2 Q theorem is not counted as a new result.
- M22: the complementary `H=4*k3v0-13!=0` branch reduces to10 equations
  in4 variables. Its direct Q lift timed out110seconds; a distinct
  Q(k3v0)3-variable lift timed out60seconds. No generic identity was
  obtained. Any coefficient-field success must retain and treat every
  root of its denominator polynomial.

Timeouts and failed reconstruction are computational limits, not proofs
of non-unit ideals, existence, dimension or positive lower bounds.

## Handoff and what remains open

- `cluster/X29_README.md`: nine sorted exact-Q lift jobs, complete source
  chunks, original fibers/guards, independent multiplication verifier,
  plus optional h0 CRT continuation. The orchestrator confirmed these
  jobs submitted; track `swarm/ORCH/cluster/JOBS.md`.
- `cluster/X33_README.md`: exact-Q lifts for both improved models and
  the normalized-dual alternative. `cluster/x33_dual_continue.py` reuses
  the completed large-prime basis and requires exact rational products
  plus independent replay before success. Requested through sw ASK.
- `cluster/m22_README.md`: smaller four-variable Q and parameter-field
  alternatives to the existing raw20-hour M22 lift. The latter was not
  duplicated. Choose alternatives deliberately; do not automatically
  launch every route.

The full X33 fixed-second-jet stage10 question, the full nonzero-strain
stellarator-symmetric locus, generic M22 B(9), and the global exact-QS
nested-torus problem remain open. Finite jets are not fields. This lane
stops at a documented local algebraic/resource impasse for the remaining
certificates; the concrete larger computations belong to the orchestrator.

The top-level theorem index is `theorem.md`; continuation memory is
`NOTES.md`. All local runs are closed, all artifacts are below2MB, and
all writes in this lane were inside `swarm/X34/` except authorized
`swarm/sw` bookkeeping.
