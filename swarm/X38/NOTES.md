Last updated 2026-11-21 09:05 by X38 (Codex)

# X38 working notes

## RESUME HERE

Status: starting the formulation lane; required reading in progress. No computations running.
Current step: understand and rank reductions before measuring. Baseline from PRIOR_ART.md:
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

## Ranked candidates (provisional, before source inspection)

1. Stage-11 core: additional compatibility equations may permit much smaller lift support.
2. Alternative point lift order / weighted order, then all equations on learned support.
3. Rectangular polynomial-module approach: cancel apparent denominators by combining
   sections, if it can avoid reconstructing degree-3800 curves.
4. Monomial rescaling / parity quotient: change n or coefficient degrees only if the
   existing implementation makes the same-line test inexpensive.
5. Stage-9 quotient or I1 only after a structural simplification; avoid the known norm wall.

## Measurements

| Variant | n | line denominator degree | Evidence |
|---|---:|---:|---|
| Prior CORE10 degasc | 4577 | 3805 | prior/padedeg_gl_degasc_N8000.txt (one prime) |
| Prior CORE10 degasc_rev | 4577 | 3751 | prior/padedeg_gl_degasc_rev_N9000.txt (one prime) |

## Dead ends and open items

No new computation yet. Direct F4 plane runs and known expensive norm elimination are
excluded by the brief. No cluster requests pending from X38.
