Last updated 2026-11-19 13:35 by M55 (Claude Opus 5.5)

# M55 result: (AX0)(ii) at the simple zero, stage 10, over Q

Brief: `MISSION.md`. Statement and proof: `theorem.md`. Lab notebook: `NOTES.md`. Cluster request: `cluster/README.md`.

## Status

Lane stopped at 13:35 waiting for the cluster. The gate passed locally (no gate job was needed). (AX0)(ii) at stage 10
is exact over Q at h = 0 and, for h != 0, in every step except the first link of the chain, which is the one cluster
request L1CERT (submitted 11:36, jobs 29656205-29656213; no answer yet). Nothing is refereed. The second engine
(M35's adapted variables) agrees at h = 3 mod 65521 and 65519. To finish after the answer: `NOTES.md` status
paragraph.

## Results

| # | Statement | Evidence | Files |
|---|---|---|---|
| 1 | Exact export over Q[h] of (AX0)(ii), stage 10 (M34's exporter path): 47 equations in 12 unknowns, guard h (all 102 pivots and contents const * h^k) | exact; K57: equals M34's ORIGINAL `ax0_par.py` mod 65521 and 65519 in every polynomial (equations as sets, gM, guard, five targets); mod 32003 (other pivot path, 52 equations) gM, guard, targets equal and the localised ideals equal at 3 random h0 | `ax0_q.py`, `m34_orig.py`, `k57_check.py`, `runs/m1q_L10.json.xz`, `runs/k57_*.txt` |
| 2 | The five targets lie in the ideal of k3v1, k3v3, k4v2, k4v4 (explicit formulas) | exact (read off the export) | `theorem.md` A2 |
| 3 | Chain: after k3v3 = 0 everything collapses (point lifts 7131 -> 2-193 terms); links 2-4 (k4v4, k3v1, k4v2) certified for all h != 0 | exact: two certificates per link (gcd h^4, h, h^3), flint + Singular, controls; line files checked by independent code | `runs/L2*`, `L3*`, `L4*`, `lines_check.py` |
| 4 | Link 1 (k3v3): square system 5460, deg D 1001 (degasc) / 1100 (rev) mod p, gcd of the two D mod 2147483629 = h^13; about 1.4 + 1.9 million coefficients | gate measured locally (one prime); certificate: cluster L1CERT (pending) | `runs/probe_l1.txt`, `runs/gcd_probe_l1.txt`, `cluster/` |
| 5 | h = 0 (stage 9, hence stage 10): E_0 = 4 k3v3 (1 - 8 k3v3); the branch k3v3 = 1/8 is empty; then k4v4, k3v1, k3v2, k4v2 = 0 | exact: five point certificates (D = 1), flint + Singular | `runs/H0*`, `runs/h0q_L9.json` |
| 6 | Tools: membership-form certificates (D(t) c = sum C_i F_i), lean series, per-prime array task `pp_task.py`, fast CRT with common denominators `recon_fast.py` (M53's refereed largest certificate reproduced exactly from 170 and from 45 primes), `supp_root.py`, `lines_check.py` | tool, validated | see `NOTES.md` |

## Open ends

- L1CERT (cluster): two certificates for link 1, both checks, gcd. Then `theorem.md` Part A is complete and (AX0)(ii)
  at stage 10 is exact over Q for every complex h.
- Referee: the whole of `theorem.md`.
- (AX0)(i) stays mod p (two or three parameters; not this tool).

## Pending cluster requests

- L1CERT (`cluster/README.md`): degasc pp 29656205 (array 0-19) -> recon 29656206 -> verify 29656207 / verify2
  29656208; rev pp 29656209 -> recon 29656210 -> verify 29656211 / verify2 29656212; gcd 29656213. Since submission
  `verify2_sing.py` writes cofactors in chunks and `cert_line.py gcd` prints its RESULT before the factorisations (both
  committed; the cluster checkout should be pulled before those jobs start).
