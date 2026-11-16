# X29 evidence ledger after the evening restart

This is a working ledger for the root's final report, not `result.md`.
It records only completed evidence unless explicitly labeled pending.
The full locus of nonzero-strain stellarator-invariant vacuum second
jets remains undecided. No nonsymmetric nested-torus field was found.

## Accepted characteristic-zero statements retained from the first session

| Statement | Evidence and exact scope | Files |
|---|---|---|
| The fixed second jet (a,h,k,r,t)=(0,1,1,2,1) has no invariant stage-ten completion over any characteristic-zero extension of Q. | LEMMA, computer-assisted rational proof. Here s=3/2 and W=-4 are automatic. A complete exact rational left kernel and a nonzero modular minor prove that the constant lies in a finite rational Bezout matrix's image. This excludes this fixed jet only. | `rational_exclusion.md`, `dual_certificate.md`, `runs/a0_alt_dual.json` and compressed Q basis |
| Every real zero-strain second jet has an analytic Killing-witness continuation; rank two is attainable exactly when k!=0 and (a!=0 or h!=r). | LEMMA, written characteristic-zero proof. At a=0, W=4k²(h-r) is forced at stage three; for a*k!=0, W can be prescribed. These are symmetric germs, not target examples. | `degenerate_analysis.md`, `degenerate_audit.md` |
| At (1,1,1,1,-1), the full L11 variety has an explicit rational point with a smooth 19-dimensional local solution germ. | LEMMA, exact rational point, raw-equation verification, rank bounds and matching explicit family. Finite-jet tail freedom need not extend to fields. | `s0_point_theorem.md`, `runs/s0_1_rational_point.json`, `runs/s0_1_point_audit.json` |

## Completed finite-field exclusions

All entries below are **CLAIMs restricted to the stated finite fields**,
not Q or real exclusions. Unit ideals exclude points over each field's
algebraic closure, subject to the explicitly included guards.

| Slice | Completed result | Evidence |
|---|---|---|
| Generic fixed second jets: (2,1,1,1,2) and six saved seeded rational tuples | L11 unit at 32003 and 32009, W!=0 | `runs/sweep1.json`, `runs/random_sweep.json`, corresponding answers/statuses |
| Entire line a=0,h=k=1,r=2,t=2s-2, s!=0, W=-4 | L11 unit at both primes; seven-coordinate, 33-equation compact model | `runs/a0_s_Q_L11_compact.json`, matching two completed msolve answers |
| Umbilic fixed second jet (1,0,1,1,1), **additionally W=-2** | Strengthened during restart: **L10** unit at both primes in about 0.3 seconds; exact-Q source has 22 equations, 7 coordinates, 5985 terms. The earlier L11 exclusions are consistent with this. | `runs/restart_cert_h0_Wm2_Q_L10.json`, matching two `msolve_*_small` answers/statuses, `runs/restart_h0_chain_audit.json` |

**Critical scope correction:** the last row does not exclude the full
umbilic second jet. The W*(W+2)!=0 complement remains undecided. Its
old run was interrupted and the restarted 32003 run timed out after
180 seconds. The orchestrator's earlier unqualified umbilic summary
was too broad; X29 posted a correction and does not rely on it.

## New completed parameter-model builds, still undecided

| Model | Exact scope and final size | Completed solver evidence |
|---|---|---|
| `runs/restart_generic_s_L11.json` | F32003; a=h=k=1,r=t=s,sW!=0; full L11 compatibility, 41 equations, 10 variables, 345842 terms including guards | msolve with pair cap 1000 exited by SIGSEGV after about 233 seconds; last reported matrix 119455 by 248632. Cause undetermined; no basis or mathematical decision. |
| `runs/restart_generic_s_span.json` | Equivalent scalar row reduction of that full model; 37 equations, 10 variables, 229159 terms | Pair cap 500 timed out at 180 seconds; no completed basis. |
| `runs/restart_a0_sw_L11.json` | F32003; a=0,h=2+w,k=1,r=2,t=2s-2,s*w!=0,W=4w. Full unsplit L11; h=0 at w=-2 retained. | Build completed under 4 GB. Completion of the model alone proves neither existence nor emptiness. |
| `runs/restart_a0_sw_span.json` | Equivalent rank-coordinate graph removal then scalar row reduction; 71 equations, 19 variables, 461510 terms. Only s and w inverse guards remain. | Pair cap 250 timed out at 180 seconds. The longer pair-cap-100 retry also timed out after 900 seconds (return code 124), with no completed basis. Both used the same F32003 ideal and 4 GB limit; neither decides it. |

These completed parameter builds resolve the previous exporter resource
failure, but not the algebraic decision. The reduced models are the
recommended external solver jobs in `cluster/README.md`.

## Certificate attempts and representations

* The a=0 line's stage-ten generic Q(s) calculation used a verified
  Laurent cleanup, leaving ten equations in five higher variables over
  Q(s). Singular `slimgb` timed out after 180 seconds. No generic or
  full-line characteristic-zero conclusion follows.
* A 60-second modular Bezout-lift attempt on the entire saved a=0 line
  L11 model timed out without a verified identity. No support matrix or
  rational dual certificate was inferred from it.
* `restart_cert_h0.py` imposes the true W=-2 fiber before high-stage
  expansion. Its exact-Q full L11 model completed in about 13 seconds:
  47 equations, 7 active variables, 26485 terms. The smaller L10 source
  gave the two-prime exclusion recorded above. The independent source
  audit checked all 36 affine pivots over Q and both primes, identified
  the 28 already used through L10, and verified actual solver-input
  hashes. Direct Q lift (90 seconds), modular lift (60 seconds), and
  `liftstd` (60 seconds) all timed out without a verified identity or
  support. **No new characteristic-zero exclusion was obtained.**
* `restart_reduction.md` and `restart_cert_reduction_audit.md` justify
  preprojecting bilinear coefficients and deleting unused polynomial
  coordinates without changing equations or guards. Independent audits
  check 196 unfiltered raw Q equations through stage six and matching
  original, compacted, and resumed stage-seven cores.
* `restart_span.md` proves exact scalar-span replacement and protected
  constant-affine substitutions. `restart_rank_compact.md` proves the
  explicit W=4w,iv_W=iv_w/4 graph removal, including the ideal-consequence
  identity and preserved low-coordinate projection.
* `restart_genuine.md` proves twenty direct necessary final conditions,
  Delta(partial_z e_dot+e_br,z)=0. Their coefficientwise Q symbol audit
  passed. This optional fallback is **necessary only**; it is not the
  source of the recommended full-model cluster inputs.
* `restart_macaulay.py` supplies a distinct bounded-degree linear Bezout
  search for the Q umbilic W=-2 source. Both artificial positive and
  negative controls passed after converting FLINT exponent objects to
  JSON integers. The exact support census measured degree 7 at
  2561 monomial rows/1755 multiplier columns, degree 8 at 5150/4717,
  and degree 9 at 9619/11236. The degree-nine augmented map has
  108088703 entries and a 2974416040-byte planning estimate, exceeding
  its original conservative allocation gates; degree ten hit the column
  cap before enumeration.
* The degree-eight Macaulay rank calculation at 32003 completed in about
  9.08 seconds with rank 1999 and augmented rank 2000. Thus **no identity
  exists on that prescribed degree-eight support over F32003**. This
  is not a nonunit-ideal result, not a Q rank comparison, and not an
  exclusion of higher-degree identities. Exact-Q scalar-span inspection
  of the 22-equation source found no affine pivot and retained its 5985
  terms unchanged.
* A stronger exact-Q generator cleanup then succeeded:
  `restart_h0_redundancy.py` verified that all eight quartics are affine
  polynomial multiples/combinations of the two retained cubics. Its
  144-by-16 rational coefficient system has rank 16, and every recovered
  identity was checked literally. Deleting exactly those eight rows
  leaves an equivalent 14-equation Q ideal in the same seven variables.
  The degree bounds prove equality of every total-degree-D Macaulay
  column span for D>=4, so no certificate power is lost. Both finite
  primes pass the witness denominator checks. Proof and exact identities:
  `restart_h0_redundancy_proof.md` and
  `runs/restart_h0_redundant_reduced.certificate.json`.
* The reduced degree-nine census is 9619 rows by 4900 columns, 47142719
  augmented entries and a 1467005608-byte planning estimate, within the
  original gates. The degree-ten estimate is approximately 4.772 GB and
  fails. The reduced degree-nine rank calculation at 32003 completed
  in about 27.98 seconds, with rank 4608 and augmented rank 4609: no
  identity exists on that degree-nine support over this prime. Since the
  deleted quartics preserve the full degree-nine span, this is also the
  outcome for the original 22-generator degree-nine support. It gives no
  Q rank conclusion and does not prove that the ideal is nonunit. The
  cleanup was rerun successfully against the final script. Degree ten
  was not allocated because its planning estimate fails the resource
  gate.
* The modular `liftstd` probe on the equivalent 14-generator reduced
  ideal **succeeded** at 32003 in approximately 70.7 seconds. Its 23126
  multiplier terms satisfy a literal independently verified modular
  Bezout identity. This is stronger certificate data for the already
  known finite-field unit ideal, **not a rational certificate**. Saved
  identity: `runs/restart_h0_reduced_liftstd_p32003.json` and its bounded
  compressed multiplier files.
* A census of that verified multiplier support stopped at its two-million
  product cap after reaching 16759 monomial rows and 4827 columns; this
  is a **partial census**, not the complete support size. Its already
  approximately 5.823 GB planning estimate fails the local gate. No dense
  fixed-support matrix was allocated. Record:
  `runs/restart_cert_h0_reduced_support.json`.
* The bounded low-memory CRT attempt **completed**. Both 1000000007 and
  1000000009 produced verified 23126-term modular identities in about
  77 seconds each, with unchanged support. The combined 75-bit modulus
  did not reconstruct a rational identity. An all-coefficient diagnostic
  found no unchanged rational candidates between prefixes: all candidates
  reconstructed at 15 and 45 bits failed at the next prime. This is no
  observed convergence, not a proof of impossibility. Records:
  `runs/restart_h0_reduced_liftstd.json` and
  `runs/restart_h0_crt_progress.json`.
* The dense-support obstacle is stronger than the planning estimate:
  23126 full support columns and at least 16759 rows require at least
  3100549072 bytes for one native matrix, or 6201098144 bytes for the
  existing matrix-plus-RREF path before overhead. No such allocation
  was attempted under the 4 GB cap.

## Parser audit and cluster handoff

`runs/restart_cert_parser_audit.json` now records exact hashes for 28 actual
stored modular solver inputs, including both reduced parameter models'
expanded cluster inputs and the new umbilic L10 inputs. Every explicit coefficient literal was below its prime,
there were no fraction tokens, and every equation parsed exactly in the
modular polynomial ring. Historical anonymous solver inputs whose bytes
were not saved are outside this audit. This evidence must not be
replaced by an assertion based only on today's exporter code.

`cluster/` provides clean-checkout commands, exact small input chunks,
manifests, and a Linux memfd C launcher. The tiny end-to-end artificial
unit example passed. All local limits remain 4 GB; the checked-in
Python runner's own 6 GB hard clamp is documented. External solver jobs
may use an already authorized cluster allocation without Python, but
this lane has not submitted or launched an external job. Both recommended
reduced inputs have been emitted and audited: generic-s is 7,560,056
bytes in six chunks; the unsplit a=0 plane is 13,718,115 bytes in ten
chunks. Their manifests and checksums are under `cluster/inputs/`.

All local runs have ended, including the extended broad-plane solve,
both Macaulay ranks, the reduced-generator lifts and the CRT diagnostic.
The lane closes at a documented computational impasse. `result.md`
records the completed evidence and open questions; finite-prime
identities alone do not settle Q.

## What remains open

The full nonzero-strain second-jet locus, the entire umbilic slice,
characteristic-zero exclusion of the nonzero-s parameter line, and any
global no-stellarator or no-nested-torus theorem remain open. Zero
strain at one point is known to allow many symmetric continuations;
propagation of zero strain along a symmetry line is a separate lane.
Neither finite jets nor completed finite-field unit computations are
being promoted to a global field theorem.
