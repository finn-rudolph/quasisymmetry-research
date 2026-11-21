Last updated 2026-11-21 09:29 by X38 (Codex)

# X38 working notes

## RESUME HERE

Status: exact raw stage-11 export complete in 91 s; symbolic modular core in 81 s.
Current run: none; sampler and controls complete. Next: finish CORE10 weighted
degree with N9000, check special lines at certificate primes, and write the costed
unsubmitted request/result. No plane interpolation campaign has been launched.
Second prime COMPLETE: same n=1000, d=1583/1591, gcd degree 17 with identical
multiplicities. Full degasc polynomial identity passes on all 902 rows at both
2147483647 and 2147483629 (runs/l11_p2_*.txt). Target pruning keeps 844 columns;
two off-diagonal g-line sample checks have zero residual on all rows, each solve 0.37 s.
Best tested support weights (2,1,3,2,5,1): n=1000; d=1583 (degasc), 1591
(degasc_rev), N4000 series about 32 s. Gcd measured in runs/l11_best_gcd.txt.
Stage11 first weighted FULL coefficient identity PASSES: 943 active rows, 885
nonzero canonical columns, exact modular polynomial residual zero (runs/l11_wp_verify.txt).
Stage11 weighted lift n=1083, d=1823 (both independent projections agree,
all 1083 numerator tails checked). N=4000 series took 39.3 s. This is a substantial
reduction from n=4577,d=3805, but plane cost still must be measured on coordinate lines.
Singleton-row peeling removes no columns; target-specific solve pruning remains open.
Support experiments: stage11 dp gives 3042 columns; wp(2,1,3,2,4,1) gives 1462.
CORE10 dp gives 6585; wp(2,4,1,3,2,1) gives 2888. Reverse generators changes which
duplicate rows appear but not total support size. Stage11 degree sorting equals nat.
Current step: measure stage-11 and reordered lift supports. Baseline from PRIOR_ART.md:
fixed support has 6585 columns, square rank 4577; in-plane line denominator degrees
3805 / 3751 for two orders, gcd degree 21. Existing evidence is under prior/.
Next: read required knowledge and source files, then measure a stage-11 or better-supported
certificate on (h0,g0,s0)=(3,-7+2t,2+11t). All writes stay in swarm/X38/.

Two read-only collaborators inspect (a) scaling/boundary geometry and (b) certificate
algorithm variants. They do not run computations or alter files.

## Initial cautions and reasoning

- A single affine line disjoint from an exceptional locus does not prove that locus finite:
  a curve can meet the line only at infinity, or at removed guard points. The brief labels
  genericity heuristic; any conclusion about finiteness must retain this qualification.
- A denominator of one square pivot subsystem measures a selected section of a rectangular
  linear system. Its zeros need not be obstructions to any certificate. Degree ~3800 versus
  gcd 21 is strong motivation to change support/sections before reconstructing plane curves.
- Keep exact algebraic identities distinct from mod-p CLAIMs and timing measurements.
- Source audit: prior/padedeg.py re-creates Random(seed) for every weight, so its two
  alleged random combinations are scalar multiples of the same sum. This does not
  invalidate the printed scalar Pade degrees, but agreement is NOT an independent
  projection check. M53 per_prime_series has the same pattern, with an additional
  per-entry numerator-tail check. New probes will use one RNG per weight vector,
  two independent projections, and check all numerator tails / full rows as feasible.
- M46 already excludes diagonal scaling symmetry (gradings.py). M60's s0=1 chart
  retains k0=1/s0; it does not reduce parameter count. Do not repeat that route.
- Geometric lead from collaborator: in M46's boundary family C2, the odd t^3 term
  in S2 is proportional to g0+4h0. This is a projection degeneracy, not yet an
  explanation of fixed-support poles. Compare full coefficient-matrix consistency
  on g0=2h0 and g0=-4h0 before calling the common factors intrinsic.
- Complete written proofs now in theorem.md (unrefereed): C2 projection changes from
  birational to degree two at g=-4h; C4 specializes into C1 at g=2h in weighted
  projective space; guarded monomial rescaling preserves non-guard certificate poles;
  rank consistency caveat; explicit counterexamples to finiteness/common-curve
  conclusions from one affine line.
- Implementation correction: stage11 core has modular coefficients, so all legs of
  its calibration use the SAME prime; probe.py enforces source.modulus. Conversion
  initially rejected flint integer exponents in JSON, fixed by explicit int casts.

## Ranked candidates (provisional, before source inspection)

1. Stage-11 core: additional compatibility equations may permit much smaller lift support.
2. Alternative generator order / weighted order in point lift, then all original equations.
3. Remove identically zero canonical-solution entries before inversion (point solves and
   full-row checks at new plane points). M57 n=210 had only 55 nonzero entries; this can
   reduce n without changing D. Probe on all formulations retained.
4. Rectangular polynomial-module approach: cancel apparent denominators by combining
   sections, if it can avoid reconstructing degree-3800 curves.
5. Ordinary guarded monomial rescaling is now excluded as a way to lower non-guard D
   with fixed support/pivots: A'=RAC with diagonal guarded units, so pole valuations
   off the guards are unchanged. Full proof will be in theorem.md. Different support
   or birational parameter charts are outside this lemma.
6. Stage-9 quotient or I1 only after a structural simplification; avoid the known norm wall.

## Measurements

| Variant | n | line denominator degree | Evidence |
|---|---:|---:|---|
| Prior CORE10 degasc | 4577 | 3805 | prior/padedeg_gl_degasc_N8000.txt (one prime) |
| Prior CORE10 degasc_rev | 4577 | 3751 | prior/padedeg_gl_degasc_rev_N9000.txt (one prime) |
| Stage11 normal/reverse/x-degree lift | pending | pending | runs/l11_*_support.txt: 3042 cofactor columns, vs 6585 baseline |
| CORE10 weighted lift | pending | pending | runs/l10_wp_support.txt: 2888 cofactor columns |
| Stage11 weighted lift | 1083 | 1823 | runs/l11_wp_{support,struct,series,degree}.txt: N4000, 39.3 s, two projections and all tails; D in runs/D_l11_wp.txt |
| Same, full identity | 885 active columns | 1823 | runs/l11_wp_verify.txt: all 943 active coefficient rows pass (one prime; exact modular check) |
| CORE10 weighted lift | 2274 | not resolved at N6000 | runs/l10_wp_{struct,series,degree}.txt: 107.6 s; Pade uncertified, not a measured degree |
| Stage11 weight search | pending | pending | 13 weights: supports 1206..4973; smallest at (2,1,3,2,5,1). Runs/l11_w*_support.txt |
| Stage11 weights (2,1,3,2,5,1), degasc | 1000 | 1583 | runs/l11_best_degasc_*.txt; two independent projections, all tails |
| Same, degasc_rev | 1000 | 1591 | runs/l11_best_degasc_rev_*.txt; 32.4 s for N4000 |
| Same fixed pivots, (3,t,2) | 1000 | 1398 | runs/l11_g_{series,degree}.txt; N3600, 22.94 s, 470 MiB |
| Same fixed pivots, (3,-7,t) | 1000 | 1093 | runs/l11_s_{series,degree}.txt; N3600, 22.18 s, 451 MiB |
| Best second prime 2147483629 | 1000 | 1583 / 1591 | runs/l11_p2_*; gcd 17; full degasc identity PASS |
| Target-pruned best support | 844 | pending new-line calibration | runs/l11_best_prune.txt and l11_best_pruned_struct.txt |
| Pruned support on (3,101,t) | 844 | 1093 | runs/sample_v101.txt: full identity PASS, 21.76 s wall / 21.98 s CPU / 1.25 GiB peak for ENTIRE sample pipeline, N2300 |

## Special-factor rank measurements (both certificate primes)

Full weighted support (1206 columns, 1057 coefficient rows), at s=17:
- g=6: rank(A)=987, rank([A|1])=988, inconsistent. Thus this fixed support cannot
  certify this fibre, regardless of pivot choice. This is a support obstruction at
  these sampled points, not an obstruction to AX(i).
- g=-12: both ranks are 998, consistent, below the sampled generic rank 1000.
  The simple common pole is NOT a fibre inconsistency here. Lower rank means the
  local-regularity caveat in theorem.md section 4 applies; do not call it removable.
Files: runs/special_P_G_rank.txt, P=2147483647/2147483629, G=6/-12.

All controls pass in runs/tool_controls.txt: opposite-pole projection catches the
old equal-weight weakness; planted bivariate curve (including vertical factors)
reconstructs exactly with ten spare lines and a second horizontal restriction;
adding 1 to one cofactor changes 64 full coefficient rows and is rejected.

Best full identity: 902 active coefficient rows, 844 nonzero columns, PASS exactly
mod first prime (runs/l11_best_verify.txt). Two-order gcd degree 17: s0^9, g0^5,
(g0-6)^2,(g0+12), interpreted only on the tested line, not as a global common-curve proof.
Coordinate costs imply about 1408 vertical lines/order/prime at N~2236; complete
three-order/two-prime campaign still tens of core-hours before closure. Draft request
will cost the complete campaign, not treat one cheap slice as a plane decision.

## Dead ends and open items

Direct F4 plane runs and known expensive norm elimination are excluded by the brief.
No cluster requests pending from X38. Generator reversal and x-degree sorting did not
lower support count; singleton row peeling removed no stage11 weighted pivot columns.

M63/NOTES.md now exists: it is developing the re-centring/obstruction derivation,
so X38 does not duplicate I1. M61 has no NOTES.md yet (checked 09:18).
