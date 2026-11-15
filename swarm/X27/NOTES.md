# X27 working memory

Status: ACTIVE, 2026-11-15. Read protocol, SEARCH_INSTRUCTIONS, mission,
M18/M19 results and scripts, background, referee entries M16/M18/M19/X15/X24,
M21 strain and X15 tail results. No conclusion about stage 11 yet.

Scope: stellarator-invariant vacuum jets through stage 11, pressure through
stage 12, and the three conditional symmetry-line degeneracies. Writes only
X27; no network/install/direct git; Python only via `swarm/sw run X27`.
One heavy process at a time, memory <=4 GB. Root alone syncs.

Evidence inherited (refereed): M18 has a certified nonzero-low-strain,
rank-two invariant stage-10 jet at G=0. Its continuation failed stage 11
only along one sampled family: no global exclusion follows. M19 pressure
stage-11 family is predicted by a count, not established. X15 top-two-level
tails mean non-symmetry must be guarded in the LOW jet. X24 pressure defect
is normalized strain sym grad(u/a(p)), a'/a=(C'-D)/C, not raw strain.

Parallel helpers (all within X27): invariant_algebra studies exact vacuum
normal form / elimination; degenerate_geometry studies the three line
cases and topology; pressure_invariant studies pressure parity and exact
reductions. They must coordinate heavy runs; root is reviewing algebra and
will independently check decisive calculations.

Next: derive the invariant normal form and choose an elimination chart
without silently discarding components; exact computations at several
primes followed by Q where feasible. Investigate recentering along the
fixed line as a necessary prolongation constraint. Record limitations.

Round 1 results (proof audit ongoing):
- Vacuum invariant normal form B0=e_z,u0=(0,a,1), H12=h,H13=k,
  U12=r,U21=t,U13=ah+k,U31=-ah-k. Only strain S12=(r+t)/2.
  gradF=2k e_x, gradG=(0,g,-ag), W=2kg. Generic guards a*k*(r+t)*g.
  Helper deriving all-level invariant symbol/transfer proof; h=0 is an
  additional second-generation pivot locus, not yet excluded.
- `lowjet_certificate.py` completed: arbitrary levels7..11 over the low6
  projection of M18's certified center give 396 high columns, universal
  proposed rank bound385, and a nonzero386 augmented minor throughout
  radius1e-12. Arb100d determinant ~1.8557e266. This is a LOCAL exclusion,
  not all components, and is conditional on the top-two-tail proof until
  audited. Output runs/lowjet_certificate.{txt,json}.
- Geometry helper proves nonzero curvature everywhere on a regular closed
  QS axis via a homogeneous ODE for gradF; this would exclude F-constant
  and dG-zero line branches, leaving zero strain if global jet exclusion
  were known. Proof being written; no global exclusion yet.
- Pressure helper finds total-pressure-gradient degeneracy beta=0 not
  removed by rank-two guard on the line; generic M19 counts do not cover it.

Running: constant-pivot invariant exporter to stage11 over F_32003 with
fixed rational2jet (a,h,k,r,t)=(1,1,1,1,1), rankW chart. Process output
`runs/inv_p32003.txt`; timeout600s,4GB. Must poll/finish before stopping.

Round 2:
- Exact invariant vacuum symbol/transfer/count proofs written and
  independently audited: invariant_algebra.md, invariant_algebra_audit.md.
  The11-tail structural bound for the low6 interval exclusion is proved;
  lowjet_audit.md checks the affine cutoff and Z2 sufficiency. Certificate
  script now explicitly checks first-jet transversality; rerun pending.
- Geometry proof has an IMPORTANT scope qualification: nonzero curvature
  (hence F not constant along line) needs no Morse-axis assumption; dG
  nonzero and exclusion of globally Killing vacuum witnesses require
  nondegenerate transverse Hessian of the witness flux. Bare nested tori
  do not automatically supply that. Zero strain on a line remains open.
- Pressure: exact rational beta=0 stage6 jet with ranktwo and normalized
  H12=-1, all equations checked; first transfer drops on this stratum.
  pressure_analysis.md and runs/pressure_beta0_Z6.json. No stage12 result.
- Fixed rational vacuum2jet exporter completed stage11 over F_32003:
  stage10 21eq in11active vars degree12; stage11 47eq in12 degree14.
  All components of this fixed slice preserved; NO general exclusion.
  Source independently checked against M16 through6 at primes32003/32009.
- Running bounded Singular/slimgb on localized fixed-slice stage10,
  timeout120s; output inv_solve_initial.txt. General-a exporter and
  rankW Laurent localization prepared; audit/run next.

Round 3 status:
- Initial Singular/slimgb stage10 run timed out120s (no result).
- Certificate rerun passes explicit interval transversality guard;
  low6 radius1e-12 excludes arbitrary high extension, radius1e-10
  determinant enclosure includes0 (inconclusive, not existence).
- Fixed2 with W Laurent localization completed stage11: stage9 five
  equations/eight active variables, stage10 ten/eight, stage11 33/eight,
  plus inverse relation W*ivW=1. Files inv_loc_p32003_L*.json.
- All-a k=1 generic chart (a*h*s*W!=0) through6 passes symbolic-Laurent
  and independent M16 checks at primes32003 and32009. It leaves all
  first/second data variable but omits h=0 umbilic and zero-strain
  strata. Complex a^2+1=0 may be exceptional and must not be mistaken
  for a real point. No all-components classification yet.
- CURRENT RUN: bounded msolve on localized fixed2 stage11,120s,
  output inv_loc_solve.txt, solver log inv_loc_p32003_L11_msolve*.
  Must poll and close before further heavy run or final result.

Notable result: localized fixed2 stage11 msolve FINISHED in83.7s,
returncode0, Groebner leading ideal `[1]` over F_32003. Thus the slice
(a,h,k,r,t)=(1,1,1,1,1), W!=0 has no solution over the algebraic closure
of this finite field. This is EXACT FINITE-FIELD CLAIM only: a modular
unit ideal alone does NOT prove emptiness over Q/R. Second-prime and
characteristic-zero follow-up next. No solver is currently active;
helper performing short exact-Q all-a stage6 audit.

Exact-Q audit completed: generic normalized invariant Z6 is a rational
20-coordinate smooth chart on a*h*s*W!=0,k=1. Every raw polynomial
equation vanishes identically over Q (not merely mod p). Proof and
chart scope in invariant_algebra.md Sec7; inv_all_a_rational_check.py.
Second-prime localized fixed2 exporter finished; msolve at32009 now
running (150s timeout), output inv_loc_solve_p32009.txt. Planned next:
bounded all-a generic/umbilic exports to quantify remaining algebra;
try exact-Q fixed2 only if feasible. First-prime unit basis remains
a restricted finite-field claim, no Q/R inference.

Second-prime result completed: msolve returns `[1]` also at p32009
(91s, rc0), same W-localized fixed2 slice. Two-prime agreement still
does not imply characteristic-zero emptiness. CURRENT RUN: all-a
generic export through8 at32003, term cap500000, timeout300s;
runs/inv_all_p32003.txt. Then h=0 all-a branch through9 under same cap.
