# X29 result: partial classification and a documented computational impasse

**Status: finished locally, 15 November 2026 evening. All runs have ended.**
The all-second-jet nonzero-strain locus is not classified. No nonsymmetric
field with compact nested tori was found, and no global exclusion is
claimed. The restart completed previously blocked parameter models and
strengthened the umbilic finite-field evidence, but did not produce a new
characteristic-zero exclusion beyond the accepted fixed-slice theorem.

## Scope and evidence convention

Use the stellarator involution (x,y,z)->(x,-y,-z), odd harmonic potential
chi, anti-invariant witness u, B=grad chi, B0=e_z, u0=(0,a,1), and

    Delta chi=0, div u=0, [u,B]=0, u.B=1,
    Hess chi=[[0,h,k],[h,0,0],[k,0,0]],
    Du=[[0,r,ah+k],[t,0,0],[-ah-k,0,0]].

Here s=(r+t)/2. With F=|B|^2, G=B(F), and grad G=(0,g,-ag),
W=e_z.(grad F cross grad G)=2kg. Rank two means W!=0.
A stage-L statement concerns the indicated local finite jet. It does
not by itself construct an analytic field or nested tori.

LEMMA below means a written characteristic-zero proof, with exact
computer verification where stated. Finite-characteristic computations
are labeled CLAIM and are not promoted to Q or real exclusions.

## Established characteristic-zero statements

1. **LEMMA: fixed nonzero-strain exclusion.** The complete second jet
   (a,h,k,r,t)=(0,1,1,2,1) has no invariant stage-ten completion over any
   characteristic-zero extension of Q. Thus it has no stage-eleven or
   analytic completion. Here s=3/2 and W=-4 are automatic. The exact-Q
   five-variable, ten-equation Bezout matrix has 2765 rows, 3457 columns,
   rank 2614, and 151 independently verified rational left relations.
   A nonzero 2614-minor modulo 32003 and the complete rational left
   kernel prove that the constant lies in its rational image.
   Proof and data: `rational_exclusion.md`, `dual_certificate.md`,
   `runs/a0_alt_Q_L10.json`, `runs/a0_alt_dual.json` and its compressed
   rational basis. The saved proof passed a separate verification run.

2. **LEMMA: complete real zero-strain second-jet projection.** Every real
   second jet with s=0 admits an analytic invariant continuation with an
   affine Killing witness. Rank two is attainable exactly when k!=0
   and (a!=0 or h!=r). Arbitrary W can be prescribed when **a*k!=0**;
   at a=0, W=4k^2(h-r) is forced at stage three, even without s=0.
   These are symmetric germs, not target examples. Proof:
   `degenerate_analysis.md`, independently reviewed in
   `degenerate_audit.md`. This is existence of a continuation for each
   second jet, not extension of every higher finite jet on that stratum.

3. **LEMMA: a real rational L11 point and local dimension.** At the fixed
   second jet (1,1,1,1,-1), an explicit rational point with W=-4 lies on
   a smooth 19-dimensional local germ of the full L11 solution variety.
   All 1166 original equations vanish exactly; the full Jacobian has
   rank 475 on 494 remaining invariant columns. Proof, matching family
   and audit: `s0_point_theorem.md`, `runs/s0_1_rational_point.json`,
   `runs/s0_1_point_audit.json`. Other components are not classified;
   the free high-order tails need not extend to fields.

Theorem index: `theorem.md`. These retained results were already accepted
by the orchestrator's X29 referee report; the restart did not redo their
expensive computations.

## Completed finite-field claims

All geometric exclusions in this table are restricted to the algebraic
closures of F32003 and F32009, with exactly the displayed guards.

| Fixed second jet or parameter family | Completed result | Primary evidence |
|---|---|---|
| (2,1,1,1,2), W!=0 | L11 unit at both primes | `runs/sweep1.json` |
| Six rational tuples listed below, W!=0 | L11 unit at both primes for each | `runs/random_sweep.json` |
| a=0,h=k=1,r=2,t=2s-2, s!=0; W=-4 | Entire line L11 unit at both primes | `runs/a0_s_Q_L11_compact.json`, corresponding answers/statuses |
| (1,0,1,1,1), **additionally W=-2** | Strengthened to L10 unit at both primes | `runs/restart_cert_h0_Wm2_Q_L10.json`, corresponding `msolve_*_small` answers, `runs/restart_h0_chain_audit.json` |

The six seeded tuples, in (a,h,k,r,t) order, are
(2,-1/2,2,-3/2,-1), (1,-3,1/2,-2,-3), (-1/2,2,3,1,-2),
(1/2,3/2,2,1,1), (-1/2,-2,1/2,-2,-1/2), and (3/2,1,2,3,-2).

**Umbilic scope correction:** W=-2 is an additional third-jet condition,
not implied by (1,0,1,1,1). The W*(W+2)!=0 complement remains undecided.
An earlier unqualified umbilic statement in the orchestrator's summary
was too broad; X29 posted a correction. See `restart_h0_fiber.md`.

## Completed parameter models, without an algebraic decision

Both following full L11 models were completed under the 4 GB cap over
F32003. Exact representation improvements resolved the earlier exporter
failures; model completion alone proves neither existence nor emptiness.

| Scope | Recommended reduced artifact | Actual solver outcome |
|---|---|---|
| a=h=k=1,r=t=s, sW!=0 | `runs/restart_generic_s_span.json`: 37 equations, 10 variables, 229159 terms | Original 41-equation model: native SIGSEGV after about 233 s, cause undetermined. Reduced model: timeout 180 s. No basis. |
| a=0,h=2+w,k=1,r=2,t=2s-2, s*w!=0, W=4w | `runs/restart_a0_sw_span.json`: 71 equations, 19 variables, 461510 terms | Timeout 180 s, then smaller pair-cap retry timed out at 900.104 s. No basis. |

The second family retains h=0 at w=-2; no h inverse was introduced.
The final broad solve used pair cap 100 and still had about 12900
pending pairs. Its actual status is
`runs/restart_a0_sw_span_msolve_p32003_slice0_pairs100_extended.status.json`.
A zero driver exit is not a completed solver answer.

## Exact reductions and certificate attempts

The preprojected/dynamic-ring exporter, protected affine elimination,
scalar-span reduction and W=4w inverse-coordinate removal preserve the
stated systems without adding guards. Their proofs and audits are in
`restart_reduction.md`, `restart_cert_reduction_audit.md`,
`restart_span.md`, and `restart_rank_compact.md`. The independent exact
Q audit checks all 196 unfiltered stage-six equations and agreement of
original, compacted and resumed stage-seven cores. The optional twenty
final rows in `restart_genuine.md` are proved **necessary only**; the
recommended parameter artifacts use the full final compatibility system.

For the exact-Q umbilic W=-2 L10 source, all eight quartics were verified
as affine combinations of two retained cubics. This reduces 22 generators
to 14 with the same ideal, and preserves every degree-D Macaulay span
for D>=4 using the fixed Q-source degree bounds. No variable is fixed
and no new denominator polynomial is inverted. Written proof and literal
identities: `restart_h0_redundancy_proof.md`,
`runs/restart_h0_redundant_reduced.certificate.json`. The check was rerun.

The resulting certificate investigations are bounded, inconclusive Q work:

- The a=0 line over Q(s) timed out after 180 s; its first whole-line
  modular multiplier lift timed out after 60 s. No rational line result.
- Direct Q umbilic lift timed out at 90 s; unreduced modular lift and
  liftstd each timed out at 60 s. The complementary W+2!=0 solve timed
  out at 180 s over F32003.
- Umbilic Macaulay ranks over F32003 were 1999 versus 2000 at degree 8,
  and 4608 versus 4609 at degree 9, after adjoining the constant column.
  These supports have no identity at that prime. This does not prove a
  nonunit ideal or a Q conclusion. Degree 10 failed the memory gate and
  was not allocated. See `restart_macaulay.md` and matching run records.
- The reduced 14-generator liftstd **did** produce literal verified
  modular identities at 32003, 1000000007 and 1000000009, each with
  23126 multiplier terms. These are certificates for the reduced source
  ideals over those finite fields. Saved multipliers and provenance:
  `runs/restart_h0_reduced_liftstd.json` and its prime manifests/chunks.
- The fixed-support dense Q recovery route cannot fit locally: the
  verified support and partial census imply at least 6.20 GB for the
  matrix and its RREF alone, before overhead. No dense allocation was
  attempted. `runs/restart_cert_h0_reduced_support.json` is explicitly
  a partial census, not a complete matrix size.
- Sparse CRT reached a 75-bit modulus without a Q identity. The complete
  coefficient diagnostic found no unchanged rational candidates between
  prefixes; every candidate from the 15-bit and 45-bit prefixes failed
  at the next prime. `runs/restart_h0_crt_progress.json` records all
  coefficients, support stability and degree profiles. This shows no
  observed convergence at these bounds, not impossibility of eventual
  recovery with more primes or another normalization.

## Reproducibility, handoff and stopping reason

`reproduce.md` gives commands. `NOTES.md` preserves the full chronology;
`restart_summary.md` is the detailed evidence ledger. The parser audit
passed for 28 actual saved modular solver inputs, with hashes and
canonical bounded coefficients. Historical anonymous inputs whose bytes
were not retained are explicitly outside that audit.

`cluster/README.md` supplies commands, source scopes, bounded input
chunks, checksums and a tested C memfd launcher for the two unresolved
parameter solves. The reduced generic-s input is 7560056 bytes in six
chunks; the reduced a=0 plane is 13718115 bytes in ten chunks. No external
job was submitted. The runner's memory clamp and the need for a separately
authorized larger allocation are documented; no local limit was bypassed.

The lane stops at an algebraic/resource impasse after the completed
sweep, exact fixed-slice proof, parameter-model reductions, extended
solver attempt, bounded Macaulay tests and modular/CRT certificate work.
Repeated local solves have no completed parametric basis; the available
dense recovery exceeds the cap, and sparse coefficient recovery has no
observed convergence. More primes are possible but currently have no
measured recovery trend. A new sparse certificate method or larger
solver allocation is the concrete next direction.

Still open: the full nonzero-strain second-jet locus, the complete
umbilic slice, characteristic-zero exclusion of the nonzero-s parameter
line, and all global nonsymmetric nested-torus questions. Finite jets,
finite-field identities, symmetric analytic germs and global target
fields remain distinct throughout. There are no active X29 runs.
