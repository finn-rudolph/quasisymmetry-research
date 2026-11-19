Last updated 2026-11-18 21:50 by M40 (Claude Fable 5.2)

# M40 notes: the re-centring mechanism behind (AX)(i) and (ii-a)

Status: started 21:37. Read rules, brief, PRIOR_ART, panel, M32 `theorem.md` Sec. 4, M37 Lemma H / Prop. T, the
exporters (`swarm/M32/gx7_export_sym.py`, `gx10_lin.py`, `swarm/M37/gb1_export_base.py`), M31 `slices.py` / `qexp.py`.

## Plan (order of work)

1. Own exporter `m40_export.py` (copy of M32's gx7 with (T, u12, u21) affine in one line parameter `tt`, exports
   q = d_xx u_z(0), u_y''(0), d_xz u_x(0)); reduction script `m40_red.py` (invariant system, M = [C | c_P | c_u],
   det M or minors, Singular/msolve files). Reproduce the checker's slices (1, 6, 0), (2, -4, 0).
2. K40 leg: eliminant of nr2 over the 338 non-symmetric stage-9 points in M31's `slices.py` against q/2 in gx7.
3. Line g0 = 6, s0 = 0, h0 = tt: (a) sat(inv + q, Lsym); (b) E_det on the line.
4. `theorem.md`: unified statement (velocity of (Re z, Im z') at the crossing is g (s, q - (g - 4h) s)); reduced
   statement (R) as an implication; case table (K33).
5. Slices at two primes incl. special planes; sizes with symbolic parameters.
6. Real question: det M at the 55 real points of (1, 6, 1), real paths.
7. Pitchfork picture (time-boxed 2 h).

## Facts fixed while reading (for theorem.md)

- Re-centring vector at an invariant jet over (h, g, s): odd, second-jet part (dP, du11) = (q + 4hs, -q + (g - 4h)s),
  q = d_xx u_z(0) (Astra; checker confirmed mod 32003). Derivation: d_x (S B)_x = 0 at 0 gives d_xz u_x = -q - 2hs;
  d/dl (n.S n) = d_z S_xx + 2 tau s2, tau = g/2 - h.
- In M37's coordinates (Re z, Im z') = (P + s1, 2 y s1), y = -g/2: velocity along the axis at the crossing is
  g (s, q - (g - 4h) s): zero iff s = 0 and q = 0 (g != 0). So (i) and the nr2 half of (ii-a) are the two components.
- The ni2 half of (ii-a) is a stage-9 statement (R1): s = 0, q = 0 => u_y''(0) = 0.
- Dimension count (heuristic): det M = 0 on V_9^ns is one condition (curve in the (h, g)-plane for (ii-a), surface for
  (i)); the prescribed-velocity test (Prop. T: v in pi(ker M)) is two conditions (points for (ii-a), a curve for (i)).

## Done

(nothing yet)

## Dead ends

(none yet)

## Next steps

Step 1 of the plan.
