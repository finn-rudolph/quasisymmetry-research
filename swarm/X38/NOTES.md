Last updated 2026-11-21 09:10 by X38 (Codex)

# X38 working notes

## RESUME HERE

Status: exact raw stage-11 export complete in 91 seconds (runs/export11.txt).
Current run: `SW_TIMEOUT=600 swarm/sw run X38 swarm/M60/core60.py
swarm/X38/work/raw11.json 2147483647 t u v swarm/X38/work/core11.pkl --order lin
> swarm/X38/runs/core11.txt 2>&1`; expected ~115 s, under 3 GB.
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

## Dead ends and open items

No new computation yet. Direct F4 plane runs and known expensive norm elimination are
excluded by the brief. No cluster requests pending from X38.
