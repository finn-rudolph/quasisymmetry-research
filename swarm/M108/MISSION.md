Last updated 2026-11-27 10:54 by the prior-art check of M108 (Claude Opus 5.5)

# (AX0)(i) over Q on X47's curve D(h, s) = 0 by Cramer circuits with target g1^3 (R11 I106; brief of prior-art check M108)

**The prior-art check recommends NOT launching this lane now** (`swarm/M108/PRIOR_ART.md` Sec. 0 and 10).
- I106 as posed (a second g1^2 circuit) is walled by structure.
- The exact version needs det curves of degree at least 2600 per line, which share three structural curves.
- The brief below is narrowed to a gate. Launch it only if the user prefers the curve route to the lift (I107).

- **Kind:** target lane (a gate with a stop rule, then the closure), mostly pipeline.
- **Model:** Opus, xhigh (circuits, det sampling, resultants: pipeline work). The structural parts are the stripped
  curves and the corner bounds. If the gate passes and those become the main work, the orchestrator may hand
  phase 2 to Astra or Fable.
- **Cores:** 4-7.
- **ID:** M108. Your directory is `swarm/M108/`. Its `prior/` and `PRIOR_ART.md` are the check's: read them, do not
  edit them, and put your own files beside them. A Codex launch copies this brief to an X directory; keep M108 in
  the file names you cite.
- No time limit. Rules: `rules/COMMON.md`, `rules/LANE.md`.

**How to work: structure first.**
- Before a big run, look for the identity or argument that decides it. The check found three curves that every
  circuit contains; explaining them (why M drops rank there) may be worth more than sampling them.
- Cluster requests: see `rules/LANE.md`, "Cluster requests", and follow it. No written justification is needed;
  give the commands, resources and the meaning of each answer.
- msolve runs with two or more symbolic parameters carry weights (`rules/CLUSTER.md`, "Weights").

## The question

Prove over Q that M48's 17-row core of model J (stage 10) has no zero with h s g1 != 0 (piece A of (AX0)(i),
ea4faafd). Theorem A0 (881d8f5d) then holds over Q. Off the curve D(h, s) = 0 this is proved (6957894c), and h = 0
is proved (23824c47). What is left is piece A over D = 0, where D = det M is the determinant of X47's 1769-square
circuit for g1^2.

## What is known (read `swarm/M108/PRIOR_ART.md` Sec. 3-5 first: it is your measured starting point)

- **Certificates.** Any Cramer circuit with exact left relations gives det M g1^k in I over Q[h, s] (X47's
  `aleftq.py`, `aplane.py`; 71 s for 1769).
- **Eliminants on h = 3 and h = 5** (mod 65521): (I : g1^2) cap F_p[s] = s^6 l_V f_13 (on h = 5: s^6 l_V l_1 l_2
  f_11), (I : g1^3) cap F_p[s] = s^5, and (I : g1^inf) cap F_p[s] = s^4 on h = 3.
  - C_V: 3 s (16 h^2 + 1) + 32 h^3 (h^2 + 1) = 0 (X47's V_g = 0).
  - C_13: unidentified, of s-degree 13.
- **g1^3 circuits** lifted at a point of C_V (`prior/circ108.py`, circuit c4 and c7) with column order degasc_rev
  have den free of C_V and C_13. Across order families their den share only s^8 (s + h) on h = 3.
- **det M.** For every circuit tried, det M contains C_V, C_13 and s = -h (rank drops of M; `prior/runs/detpoints.txt`).
  On h = 3, deg det M >= 2600 for X47's circuit (den 1262; bound 12106).
- **Sizes and timing.** One det costs 0.64-1.0 s mod p. den has degree 1262-1307 on a vertical line and 1926 on a
  generic line (c4). The K67 scale for comparison: X38, total degree 1580, resultants of degree 2.2e6, 2 h each.

## What is wanted

**Phase 1, the gate** (local, about 3-5 h; the cluster only for item 1 if det's degree exceeds about 4000).
1. **The true degree of det M** for two g1^3 circuits from different order families, regular along C_V (c4 and a
   nat or degdesc variant that is regular there; check with `prior/detpt108.py`).
   - Measure on h = 3 and on one generic line, by interpolation with a check at extra points.
   - On the cluster, use one array job of evaluations if the degree is large.
2. **Shared det components.** Compute the gcd of the two dets on h = 3 and on h = 5 mod p, and identify every shared
   factor. Expect C_V, C_13, s = -h and guard powers; anything else is a new shared curve.
3. **C_13.**
   - Find its equation: E_2 on enough lines, interpolated mod p, then over Q by CRT if it is small. Say whether it
     is rational.
   - Find its geometric meaning: where on the g1 = 0 part of the fibres the order of g1 is 3. It is not the
     k3v3-unit part.
4. **Close C_V and s = -h over Q.** On each, a one-parameter K65 certificate with target g1^3 (or Rabinowitsch).
   - Substitute the parametrisation (s = -32 h^3 (h^2 + 1) / (3 (16 h^2 + 1)) on C_V) and clear denominators row by
     row (K67, M59).
   - Take the gcd of two column orders, then close the finitely many h left.
   - These are new facts in any case: (AX0)(i) on C_V, and on s = -h, over Q.

**Stop rule after phase 1.** Stop, write `result.md`, and do not start phase 2 if any of these holds:
- deg det on a vertical line exceeds about 4000;
- the two dets share a curve other than C_V, C_13, s = -h and the guards;
- C_13 is not rational and no certificate on it is in sight.
Report the numbers. They price the route for good.

**Phase 2, only if the gate passes.**
- Three g1^3 circuits from different order families with exact left relations over Q[h, s].
- Their det curves expanded mod p by sampling (cluster), with C_V, C_13 and s = -h divided out.
- K67's test: two resultants mod p, their gcd a power of the guards; exact lower bounds of the local intersection
  numbers at the shared boundary points (the corner h = s = 0 and infinity; Newton polygons, M59).
- Piece A closed on C_13 over Q.

## What we learn

- **If phase 1 works:**
  - (AX0)(i) holds over Q on C_V and s = -h;
  - det's degree and its shared components are known;
  - the price of Theorem A0 by curves is fixed.
- **If phase 2 works:** Theorem A0 over Q.
- **If it fails:** the failure is the record. A shared non-rational det curve, or det near its bound, closes I106 for
  good. C_13's identity goes to I107 (the lift's g1-edge list) either way.

## Required reading

- `swarm/M108/PRIOR_ART.md` (all) and `swarm/M108/prior/README.txt`.
- `swarm/X47/theorem.md`, by section: "Exact fallback line for piece A", "Generic two-parameter base in
  characteristic zero", "The finite g-edge". Also `swarm/X47/REVIEW.md` verdicts 2 and 7.
- `knowledge/methods.md`: K65, K67 (the plane closure, M59's stripped curve, X38's scale), K84 (the g1-edge items).
- Facts: `swarm/sw facts show 6957894c`, `ea4faafd`, `881d8f5d`; and 72c2e645, 91e6b7a5 (X38's plane lemmas).

## Standards

- `rules/COMMON.md`, "Evidence levels" and "Standards".
- A det degree from interpolation counts only with agreement at extra points.
- A gcd on a line excludes a common component over Q only with the leading coefficients checked to be p-units.
- Every statement over Q comes from an exact certificate (flint over Q, a second engine on one slice); mod-p gcds
  and resultants are exact only as K67 uses them.
- Keep the M108 data regenerable (`scratch/`, generators in git).
