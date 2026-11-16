# X29 evidence ledger after the evening restart

This is a working ledger for the root's final report, not `result.md`.
It records only completed evidence unless explicitly labeled pending.
The full locus of nonzero-strain stellarator-invariant vacuum second
jets remains undecided. No nonsymmetric nested-torus field was found.

## Accepted characteristic-zero statements retained from the first session

| Statement | Evidence and exact scope | Files |
|---|---|---|
| The fixed second jet (a,h,k,r,t)=(0,1,1,2,1) has no invariant stage-ten completion over any characteristic-zero extension of Q. | LEMMA, computer-assisted rational proof. Here s=3/2 and W=-4 are automatic. A complete exact rational left kernel and a nonzero modular minor prove that the constant lies in a finite rational Bezout matrix's image. This excludes this fixed jet only. | `rational_exclusion.md`, `dual_certificate.md`, `runs/a0_alt_dual.json` and compressed Q basis |
| Every real zero-strain second jet has an analytic Killing-witness continuation; rank two is attainable exactly when k!=0 and (a!=0 or h!=r). | LEMMA, written characteristic-zero proof. At a=0, W=4k²(h-r) is forced at stage three; for a!=0, W can be prescribed. These are symmetric germs, not target examples. | `degenerate_analysis.md`, `degenerate_audit.md` |
| At (1,1,1,1,-1), the full L11 variety has an explicit rational point with a smooth 19-dimensional local solution germ. | LEMMA, exact rational point, raw-equation verification, rank bounds and matching explicit family. Finite-jet tail freedom need not extend to fields. | `s0_point_theorem.md`, `runs/s0_1_rational_point.json`, `runs/s0_1_point_audit.json` |

## Completed finite-field exclusions

All entries below are **CLAIMs restricted to the stated finite fields**,
not Q or real exclusions. Unit ideals exclude points over each field's
algebraic closure, subject to the explicitly included guards.

| Slice | Completed result | Evidence |
|---|---|---|
| Generic fixed second jets: (2,1,1,1,2) and six saved seeded rational tuples | L11 unit at 32003 and 32009, W!=0 | `runs/sweep1.json`, `runs/random_sweep.json`, corresponding answers/statuses |
| Entire line a=0,h=k=1,r=2,t=2s-2, s!=0, W=-4 | L11 unit at both primes; seven-coordinate, 33-equation compact model | `runs/a0_s_Q_L11_compact.json`, matching two completed msolve answers |
| Umbilic fixed second jet (1,0,1,1,1), **additionally W=-2** | L11 unit at both primes; 62 equations, 12 coordinates after constant compaction | `runs/h0_Wm2_p32003.json`, `runs/h0_Wm2_p32009.json`, matching answers |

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
| `runs/restart_a0_sw_span.json` | Equivalent rank-coordinate graph removal then scalar row reduction; 71 equations, 19 variables, 461510 terms. Only s and w inverse guards remain. | Pair cap 250 timed out at 180 seconds; no completed basis. |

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
  expansion. Its exact-Q smoke through full stage six passed all raw
  equations and W=-2 identities. The root's production Q build and
  possible certificate work were **pending when this ledger was
  written**; consult their later statuses before any final claim.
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

## Parser audit and cluster handoff

`runs/restart_cert_parser_audit.json` records exact hashes for 23 actual
stored modular solver inputs, including the first expanded generic-s
cluster input. Every explicit coefficient literal was below its prime,
there were no fraction tokens, and every equation parsed exactly in the
modular polynomial ring. Historical anonymous solver inputs whose bytes
were not saved are outside this audit. This evidence must not be
replaced by an assertion based only on today's exporter code.

`cluster/` provides clean-checkout commands, exact small input chunks,
manifests, and a Linux memfd C launcher. The tiny end-to-end artificial
unit example passed. All local limits remain 4 GB; the checked-in
Python runner's own 6 GB hard clamp is documented. External solver jobs
may use an already authorized cluster allocation without Python, but
this lane has not submitted or launched an external job. New reduced
input chunks are to be emitted by the root; their manifests, not this
draft, establish successful preparation.

## What remains open

The full nonzero-strain second-jet locus, the entire umbilic slice,
characteristic-zero exclusion of the nonzero-s parameter line, and any
global no-stellarator or no-nested-torus theorem remain open. Zero
strain at one point is known to allow many symmetric continuations;
propagation of zero strain along a symmetry line is a separate lane.
Neither finite jets nor completed finite-field unit computations are
being promoted to a global field theorem.
