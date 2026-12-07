STATUS 10:12 | now: checks of the table entries (type (ii) first coefficients), final pass on result.md | since last: fork handed back: w=1 first test re-derived step by step from the chart rows (exact, no disagreement), sub-wall identity re-derived from the chart rows; result.md written; shared-faces check | next: finish, sync, hand back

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
