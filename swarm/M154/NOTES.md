STATUS 10:19 | now: finished; result.md and subwall.md are final | since last: exact check of the type-(ii) relation 2 x0^2 = h_F from M152's series (result.md 2.4); reread subwall.md against the transcripts | next: a referee for subwall.md and for the first test; then the graph (X89-b, R.1 at h_F != 0)

# M154 notes

Start 09:22 (7 Dec), limit 13:22.

## Plan
1. (problem 3) 0<w<1, varying X, h_F=0. Idea: with Z=Tz, B=Z^2 of order T^{2(1-w)}, the wall faces (i=0 layer of the
   engine series, all Z-degrees) hold in the actual valuation ring modulo relative order T^{1+eps}, eps=1-w.
   So the sub-wall prime is a formal solution of the wall residue system near its invariant plane B=0.
   First order in B is below the precision for every w in (0,1).
2. (item 4) second derivation of the first test's w=1 result.
3. (items 1,2,5) case table, ledger, page count.

## Done (7 Dec, 09:22-09:48)

**Sub-wall node closed (CLAIM, internally checked, two engines).** D-regular valuation over t = 0, residue X of x
transcendental, spin z = 2(c-d) - beta t with a pole of order w in (0,1) in units of sqrt(1/t). Then, at EVERY h_F:
- leading faces: l = 2x (spin-linear W30 - 35 W11/4 = -(L-2X)(3L-4X); W31 spin-free excludes 4X/3), trace
  dP = P(X-P), and the stratum omF = 4, hFF = 5h, lFG = -2 omG, h omG = 0, ... from the spin-free parts of C3, H30, H40;
- first order: with n = l - 2x, n_i = D^i n, B = t z^2 (valuation 2-2w in units of T), the rows C3, H30, H40 are linear
  forms in (n0, n1, B) modulo valuation > mu = min v(n0, n1, B); determinant -2 X^3/9; the combination
  Lambda = H40 - 13 H30/2 + 215 C3/6 is free of n and equals -(2/3) x^2 B. Contradiction.
- This is the first transverse coefficient of X78 regular_center.md (-8 x^2 Y^2/3, Y = z/2): there (bounded spin) it
  forces Y-bar = 0; here Y has a pole and t Y^2 dominates every other term because 0 < w < 1.
- Files: lane/subwall_first.py/.txt (h = 0), lane/subwall_first_h.py/.txt (symbolic h, faces lane/faces_hsym.txt),
  lane/supports.py/.txt (T-layer and Z-degree supports: layer 1 of every even row has Z-degree >= 1),
  lane/subwall_engine2.py/.txt (X78's engine regular_transverse.py, lGG and mGGG off X78's stratum: the Y^2 part of the
  t-coefficient of Lambda is -8 x^2 Y^2/3 at every tested value; extra terms are Y*b, of lower order),
  lane/subwall_flat.py/.txt (X78's Model, flat profile, untruncated in Y).
- Precision check that corrected my first guess: the engine's T-layers are for w = 1. For odd rows the b-term sits at
  relative order w (b/z), not 3 - eps. For even rows everything beyond (1, B) has valuation > v(B). The first-order
  system uses even rows only, so the b-terms of the odd rows never enter.

**Dead end avoided:** expansion of the full wall system in two small parameters sigma = b/z (order w), B = t z^2
(order 2-2w), crossover at w = 2/3. Not needed: the even rows C3, H30, H40 close the node at first order in B.

## Forks
- fork "second derivation w = 1": writes lane/second/, deadline 11:40.
- fork "pointers for the case table": done, lane/table_draft.md.

## Done (10:05-10:15)

- `subwall.md`: the proof (statement, Lemma 1, Steps 1-3, remarks, reproduction). CLAIM.
- Fork "second derivation" handed back (10:07): `lane/second/README.md`. Chart engine from `swarm/M146/attach/rows/`;
  all 13 faces identical at h_F = 0 and 1; every step of the first test re-derived (Groebner over Q(b), no
  resultants); the sub-wall identity re-derived from E1 (A-equation), R0 and R3..R7. I replayed its scripts: the
  transcripts reproduce.
- `lane/shared_faces.py/.txt`: the same face file with residue derivation 0 gives M137's curve table of type (i).
- `result.md`: summary, framework, the case table, the ledger, the h_F = 0 composition, the second derivation, the
  page count, failures, ideas.

## For whoever continues

- Nothing is running; no cluster request.
- Referee targets, in this order: `subwall.md` (short; the only non-mechanical point is Lemma 1 and the definition of
  mu in Step 3), then the first test with `lane/second/`.
- Not done: a certificate in M152's format for R.1 (needs a two-scale congruence chart); the four type-(ii)
  coefficients of result.md 2.4 as a certificate (they are computed: `lane/type_ii_first.py/.txt`, which reads M152's
  cache `scratch/M152/curve_ii_eqs_7.pkl`, not in the repository); the leading step of R.0 as a resultant
  computation (result.md 9).
- 10:17: one shell command (a python heredoc that edits result.md, no removal in it) was refused by the harness's
  removal check, which could not parse it. I made the same edit with the file-edit tool and did not resend the
  command.
- The graph was not touched (lanes do not edit it). Candidates: a new fact for the sub-wall closure (every h_F, any
  dimension, X transcendental); X89-b; [0d12eb98] 5(b) no longer needed at varying centre for 0 < w < 1.
