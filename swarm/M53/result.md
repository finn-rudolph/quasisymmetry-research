Last updated 2026-11-19 09:47 by M53 (Claude Opus 5.5)

# M53 result: exact one-parameter certificates over Q (round 8 pilot)

Brief: `MISSION.md` (re-scoped by `PRIOR_ART.md`). Statements and proofs: `theorem.md`. Lab notebook: `NOTES.md`.

## Status

Done. The calibration line (Theorem 1) and one complete one-parameter statement (Theorem 2, (AX0_2)(ii)) are exact
over Q (unrefereed); both reproduce end to end from scripts (`calib_g6.sh` 2 min, `ax0_chain.sh` 25 min, identical
content hashes). The tool is reusable. No cluster request was made; none is pending.

## Results

| # | Statement | Evidence | Files |
|---|---|---|---|
| 1 | Tool `cert_line.py` (below): one-parameter Nullstellensatz certificates D(t) = sum C_i F_i in Q[t, x], fixed support, fixed pivot columns, two column orders, gcd of the denominators | tool; end-to-end reruns reproduce identical certificates (content hashes) | `cert_line.py`, `verify2_sing.py`, `singrun.py`, `order_probe.py`, converters `mkline_iia.py`, `mkline_x37.py`, `mkline_ax0.py` |
| 2 | **Theorem 1.** (AX)(ii-a), second target, on the line g0 = 6: for every complex h0, nr2 = 0 implies ni2 = 0 (stage 10) | **exact**, unrefereed: two certificates (pivot orders nat, rev; deg D 227 and 293; 15001 and 38914 rationals of at most 1277 / 1638 bits), gcd(D_1, D_2) = h0^4; each checked by flint and by the independent Singular verifier (rows rebuilt through X37's own generator path); faults injected; h0 = 0 by X37's ACCEPTED certificate, 16 h0 + 6 = 0 by the stage-5 row. Before: CLAIM mod two primes | `theorem.md`, `calib_g6.sh` (2 min), `runs/g6.*` |
| 3 | **Theorem 2.** (AX0_2)(ii) (W with a double zero on the line at the crossing, s = 0, stage 10): for every complex h != 0 the eleven targets of M34's AX0M2 vanish (s, U = O(X^4)); this is the part-(ii) hypothesis of Theorem A0^(2) (which assumes h(x0) != 0) | **exact**, unrefereed: exact export over Q[h] (M34's exporter path; guard h); the eleven targets lie in the ideal of six coordinates (exact); a chain of six one-parameter certificates (k4v4, k3v3, k4v2, k3v1, k5v1, k6v2; each later link with the earlier coordinates set to 0), two certificates per link, gcd a power of h every time; all twelve checked by flint and Singular. Before: CLAIM mod 65521, 32003 (cluster AX0M2) | `theorem.md`, `ax0_chain.sh` (25 min), `runs/ax0/` |

## What did not fit (measured)

| Candidate | Measurement | Reading |
|---|---|---|
| (AX0)(ii) (simple zero), stage 10, h symbolic | raw slice h = 3: Singular lift for target az 40402 terms (61 s, 0.7 GB); model-J core (M48's j48, s = 0, g1 promoted: 24 eqs in 6 unknowns) at h = 3, g1 an unknown: lift died at 2.4 GB after 228 s. Exact Q export (47 eqs, 12 unknowns, guard h): 7 vanishing coordinates; point lifts 7132 (k5v1), 7133 (k6v2), 14001, 15107, 71469, 73899 terms, k3v3 no answer in 90 s | the chain needs a first link of about 7000 unknowns (dense pivot system of several thousand): beyond 3 GB / one core locally; a cluster job is plausible but was not requested (see open ends) |
| (ii-a) first target on h0 = 0 (X37 first chart, t = g0; 34 rows in 12 unknowns) | Singular point lift: "no more memory" at 2.5 GB after 8 min | does not fit locally |
| (ii-b) on 16 h0 + g0 = 0 | measured only (the brief allows the lift only if M31 LDvD2, 29623469, fails; it was still running at 09:40): `mkline_m31.py` (M31's five polynomials + tt s1v - 1): support 907 unknowns, square 581, order degasc: deg D = 323, about 80k coefficients at one prime | fits: about 10 min per order locally; a ready independent second route (`runs/m31LD.*`) |
| Two-parameter chart B of (ii-a) | not attempted (PRIOR_ART: 1.8e6 coefficients, non-guard exceptional curves) | the one-parameter tool does not address it |

Stop rules of the brief: the reconstructed degrees converged (the same degrees for N = 600, 700 and 1500 and at every
prime; the exact identity checks confirm them). A non-guard common factor of two orders occurred twice (link 2:
8h^2 - 7, shared by the orders nat, rev, rand1; link 1: h^2 + 1, shared by five degree-ascending orders); each time
another column order removed it, so neither was an exceptional value.

## Method (how to apply `cert_line.py` to another line)

1. Write the line system: JSON `{"param": "t", "vars": [...], "polys": [{"label", "terms": [[k, [e...], "p/q"]]}]}`
   (F = sum c t^k x^e), guards as `g*tt - 1`, targets as `f*T - 1`. Converters: `mkline_iia.py` (chart B of (ii-a)
   from the plane file), `mkline_x37.py` (any X37 chart build and any affine line in its parameters), `mkline_ax0.py`
   (an `ax0/ax0_q.py` export, with `--zero` for chains).
2. `cert_line.py support SYS SUPP` (Singular lift(I, 1) at a random t0 mod 2147483629; `--npoints k` for a union).
3. `cert_line.py struct SYS SUPP STRUCT --order O` for two or more orders. Use `order_probe.py` first: it computes D
   mod one prime for several orders and its gcd with a reference D. Degree-ascending orders (`degasc`, `degasc_r<s>`,
   `degasc_lex`) gave 2-3x smaller certificates than `nat` on the large link (deg D 208 against 548).
4. `cert_line.py series SYS STRUCT PREFIX --primes 0:K --N N` with N > deg num + deg D + 12 (the per-prime
   reconstruction asserts it) and K primes, about 2 x (max coefficient bits) / 31; `recon` reports failures and asks for
   more primes. Point evaluation (`values`) is the slower alternative (identical results).
5. `cert_line.py recon`, then `cert_line.py verify SYS CERT --control` and `verify2_sing.py CERT --sys SYS` (add
   `--fault k` for fault injection), then `cert_line.py gcd CERT1 CERT2 --guards '...'` (guard polynomials by their
   coefficients from degree 0 up, separated by `;`).
6. If the gcd has a non-guard factor, try other orders (artefacts are order-dependent), or add a support point at a
   root of the factor (`support --npoints`), before suspecting a genuine exceptional value; check a suspected one by a
   point computation.
7. If several coordinates must vanish, certify them one at a time and set the proven ones to 0 in the later systems:
   in (AX0_2)(ii) the supports fell from 1295 to 120, 9, 3, 3, 3.

Costs measured here (one core): chart B on g0 = 6 (square system 210): 0.1-0.2 s per prime by series, about 100-155
primes, certificates of 15-39 thousand rationals; (AX0_2) link 1 (square 981): about 3 s per prime for N = 600,
169 primes, 65-92 thousand rationals of at most 1053 bits, reconstruction 45-70 s, flint check under 1 s, Singular
check under 1 s.

## Open ends

- **(AX0)(ii) (simple zero) by the same chain.** First link k5v1 (point lift 7132 terms) is cluster-sized: one
  dense inverse of a few-thousand square system per prime (a few GB), N in the low thousands, about 150-200 primes,
  i.e. an array of one-core tasks. Before a request: measure the struct size and the degree at one prime with
  16 GB, and check whether the later links collapse as for M = 2 (they did there after the first link).
- (ii-b) on 16 h0 + g0 = 0 if LDvD2 fails (or as an independent second route if it succeeds): the line file, support
  and a degasc structure are in `runs/m31LD.*`; run `cert_line.py series ... --N 700 --primes 0:170`, recon, verify,
  verify2, a second order (check it first with `order_probe.py`), gcd with guard t (h0).
- Two-parameter statements (chart B of (ii-a) on the plane, (AX0_2)(i)): this tool does not close them; PRIOR_ART's
  estimate stands.
- Referee: Theorems 1 and 2 (`theorem.md`); the k4v4 certificates of Theorem 2 and the rev certificate of Theorem 1
  are regenerated by the scripts (not in git; content hashes in `theorem.md`).

## Suggested STATUS changes (for the referee)

`rounds/R8/STATUS.md`, table "Finite statements":
- Row (AX)(ii-a), column "Exact over Q": add "second target on the line g0 = 6: nr2 = 0 => ni2 = 0 for ALL h0, stage 10
  (M53 Theorem 1: chart-B certificates in two pivot orders, gcd h0^4, with X37's h0 = 0)".
- Row (AX0_2), column "Exact over Q": replace "none" by "(ii) for all h != 0, stage 10 (M53 Theorem 2: chain of six
  one-parameter certificates over Q(h))"; column "Missing": "(i) ((h, s) symbolic, two parameters); h = 0 (outside
  Theorem A0^(2)); Q for (i)".
