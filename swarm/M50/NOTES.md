Last updated 2026-11-19 06:03 by M50 (Claude Opus 5.5)

# M50 notes: second engine for hypothesis (c) (CORE10)

Status: started 05:35. Step 1 done (e50.py); step 2 (comparison with qexp at points) next.

## Done
- `e50.py` (independent exporter, own c-jet elimination with constant pivots at a point): stage <= 10 at p0 mod
  2147483629 in 1.3 s. Raw rows per stage 4, 4, 12, 12, 24, 24 (T, D coefficients of degree w-4; sigma-even ones and
  degree 0 checked to vanish). After the c-jet elimination: 1, 2, 8, 8, 18, 18 conditions = 55, the same counts as
  qexp's symbolic export. The top c-jets enter linearly with constant coefficients at every stage (checked).
- First-principles check of the coordinate map (`--linecheck 7`): on l, u = grad F x grad G / W gives u.B = 1,
  u_y B_z - u_z B_y = a(X), F'/(2F) = k(X), W/(2 k b^6) = g(X) of (E0), all to X^7, at p0 mod p. So the adapted
  variables are the line functions of M25 Lemma 3 (gamma_3 formula and (E0) confirmed on Cartesian fields).

## Plan
1. `e50.py`: independent exporter (K38 style). Builds chi from the adapted jets (map written from M25 theorem.md
   Lemma 3 / Sec. 2.1 and M27 theorem.md Sec. 1, not from qexp code), computes B, F, G, H, T, W, D in Cartesian
   Taylor series, outputs the Taylor coefficients of T, D of degree w-4 (stage w <= 10) with c-jets as variables.
   Self-check of the coordinate map from first principles: on the line, a = u_y B_z - u_z B_y with u = grad F x grad G / W,
   and g = W / (2 k b^6) must reproduce the input a(X) and g(X) of (E0).
2. c-jet elimination (own code), then at 3 random points + p0, mod a large prime, stage by stage:
   I_w(mine) = I_w(qexp) for w <= 9 (Singular std/reduce both ways), and for w = 10 (I_10 = [1] at generic p, so
   ideal equality is empty) span(NF(stage-10 rows mod std(I_9))) equal for both exporters.
   qexp reference: `swarm/M31/runs/i3_L10.json` (symbolic export, 55 rows, generated after the last change of qexp.py).
3. Line p0 + t(2,3,5): Singular elimination in CORE10's order from e50's conditions; pivots factor-checked; core compared
   with CORE10 restricted to the line.
4. Hash-check patch proposal for `swarm/M46/m46lib.py` `load_core`.
