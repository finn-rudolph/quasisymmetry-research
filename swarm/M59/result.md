Last updated 2026-11-19 19:05 by M59 (Claude Opus 5.5)

# M59 result: (AX0_2)(i) at stage 10, exact over Q for all complex (h, s) with h s != 0

Brief: `MISSION.md` (corrected by `PRIOR_ART.md`). Statements and proofs: `theorem.md`. Lab notebook: `NOTES.md`.

## Status

DRAFT (final numbers of the degasc_r1 / degasc_r3 certificates and of the modular closure pending).

## Results

| # | Statement | Evidence | Files |
|---|---|---|---|
| 1 | Export over Q[h, s] (M53's path with s symbolic): 45 equations in 6 unknowns + T2 g_M - 1, guards h, s; equal mod 65521 and 32003 to M34's ORIGINAL ax0_par.py output (AX0M2i command), all 45 equations, g_M and guards | exact export; K57 check at two primes against the original script run verbatim | `ax0_q59.py`, `export_check.py`, `control/run_m34_original.py`, `runs/export_check*.txt`, `runs/m2iq_L10.json.xz` |
| 2 | Bivariate certificate degasc_rev: D_1 = sum N x^m F_i over Q, D_1 = c h^8 s^4 C7 A, A of degree 233 | exact: flint and Singular checkers VERIFIED; 6 faults caught | `theorem.md` Sec. 2 |
| 3 | C7 closed: lines 3h = 4s (gcd t^11), 4h + 3s = 0 (gcd t^12), quintic (gcd t^18 (t^2+1)^3 (16t^2+1)^11) | exact: six one-parameter certificates (M53's tool), flint + Singular each; gcds over Q | `theorem.md` Sec. 3, `runs/c7_gcd.txt` |
| 4 | Point certificate over Q(i) at (i/2, -i/3) (and conjugate) | exact (Singular lift; flint check mod I^2 + 1; fault caught) | `pointcert59.py`, `runs/pointcert_q5_i.txt` |
| 5 | Lemma C exact local bounds for (degasc_rev, degasc_r1): LB_0 = 1755 (origin 1719, s = 0 points 36), LB_inf = 12018 | exact, two independent checkers (flint/Python; Singular) | `lemmac59.py`, `lemmac59_check2.py` |
| 6 | Tools: engine 2.4x faster than M57's; streaming recon with validated ratrec; per-x-monomial checkers; lean line recon | tools | `biv59.py`, `recon59.py`, `verify59_*.py`, `recon_line59.py` |

## Open ends / corrections

- PRIOR_ART's K64 item ("the stage-9 D's share a degree-200 curve, the stage-10 D's are prime to it") is not a positive
  control: msolve shows that the stage-9 system has no solution with g_M s != 0 on two random lines (and dropping any
  single stage-10 equation changes nothing); the shared factor is an order artefact like C7.
