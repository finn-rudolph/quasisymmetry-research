Last updated 2026-11-19 13:16 by M55 (Claude Opus 5.5)

# M55: (AX0)(ii) at the simple zero, stage 10, over Q

Setting: M34 `theorem.md` Sec. 3 ((AX0), Theorem A0): X29's (chi, u) jet model (`swarm/X29/inv_model.py`) driven by
M34's `ax0_par.py`: axis-type point with W(0) = 0, second jet (a, h, k, r, t) = (0, h, 1, h, 2s - h), part (ii): s = 0,
g_1 = [x^1] gamma != 0, stage <= 10. Targets (M34's job AX0P2s10): ay = alpha_y, az = alpha_z, s1 = [x^1] varsigma,
uy3 = d_x^3 u_y(0), uz3 = d_x^3 u_z(0). (AX0)(ii) at stage 10 is the part-(ii) hypothesis of Theorem A0 (STATUS:
Theorem A0 needs (AX0) at stage 10; stage 9 fails at 1554 exceptional h mod 32003).

**Theorem.** For every complex h, every stage-10 jet as above has ay = az = s1 = uy3 = uz3 = 0.

Status (11:44): h = 0 EXACT (Part B, unrefereed). h != 0: EXACT except link 1 of the chain, which is the cluster
request L1CERT (submitted 11:36: jobs 29656205-13, `cluster/README.md`); links 2-4, the reduction and the target step
are exact. Before: CLAIM, `[1]` mod 65521 and 32003 for h symbolic (jobs 29465281 / 29465278), h = 0 mod 65521 at
stage 9 (M34).

## Part A: h != 0

1. **Reduction (exact, over Q[h]).** `ax0_q.py --stage 10 --M 1 --h sym --s 0 --elim 1 --prime 0` (M53's Q-version of
   M34's exporter path, output path changed; 25 s): the stage <= 10 conditions after X29's constant-pivot
   elimination, then M34's `lin_eliminate` with pivots in Q[h] (x = -r/c, numerators kept, contents divided out). All
   102 pivots and removed contents are rational multiples of powers of h (recorded in the export, key `raw_guards`;
   printed guard list: `h`). So for h != 0 every jet gives a common zero of the 47 equations E_0..E_46 in the 12
   unknowns k3v0, k3v1, k3v3, k4v0, k4v2, k4v4, k5v0, k5v1, k6v0, k6v2, k7v0, k7v1 with gM != 0 (gM = h-power times
   g_1), and each target is a power of h times its exported polynomial. Export `runs/m1q_L10.json.xz` (content
   identical to M53's `runs/ax0/m1q_L10.json.xz`).
   K57 check against M34's ORIGINAL `ax0_par.py` (run unchanged in a private fake root, `m34_orig.py`; sha256 607e3d2c...):
   at 65521 and 65519 the exact export reduced mod p equals M34's output: the 47 equations as sets (up to scalars), gM,
   the guard product h and all five targets exactly (`runs/k57_65521.txt`, `runs/k57_65519.txt`). At 32003 M34's
   script takes another pivot path (52 equations); gM, the guard and the five targets are exactly equal, and the
   localised ideals (equations + T2 gM - 1) have equal reduced Groebner bases at 3 random h0 (Singular, own text;
   `runs/k57_32003.txt`).
2. **Targets (exact, read off the export).** With gM = 64h^4 + 256h^2 k3v3 + 192h k3v0 + 128k3v3^2 - 16k3v3:
   ay = 8k3v3 - 64k3v3^2 - 64h^2 k3v3, az = 2k3v3, s1 = ay - 32h k3v1, uy3 = k4v2,
   uz3 = -(2/3)h^2 k3v3 - h k3v1 - (2/3)k3v3^2 + k3v3/12 - k4v4/3.
   So all five vanish when k3v3 = k4v4 = k3v1 = k4v2 = 0.
3. **Chain of one-parameter certificates (membership form).** For a coordinate c and the rows F (equations with the
   earlier coordinates set to 0, and T2 gM - 1), a certificate is D(t) c = sum_i C_i(t, x) F_i(t, x) in Q[t, x],
   t = h (cert_line.py with a monomial right-hand side; M53's form had T c - 1 and rhs 1). At a jet with h != 0 put
   T2 = 1/gM: every F_i vanishes, so D(h) c = 0. Two certificates with gcd(D_1, D_2) = h^k give c = 0 for h != 0.
   Each later link uses the earlier coordinates = 0, which hold at the jet by the earlier links.

   | link | c | rows | zeroed | support | square | certificates (deg D, factors over Q) | gcd |
   |---|---|---|---|---|---|---|---|
   | 1 | k3v3 | 43 equations without k7 (+ guard) | - | 7131 | 5460 | degasc (1001 mod p), rev (1100 mod p): **cluster L1CERT** | h^13 mod p |
   | 2 | k4v4 | 47 (+ guard) | k3v3 | 18 / 47 | 18 / 46 | L2 nat: 20 = h^4 P16; L2c nat: 30 = h^4 P20 P6 | h^4 |
   | 3 | k3v1 | 47 (+ guard) | k3v3, k4v4 | 2 | 2 | nat, rev: 1 | h |
   | 4 | k4v2 | 47 (+ guard) | k3v3, k4v4, k3v1 | 2 | 2 | nat, rev: 3 | h^3 |

   Link 2: the support of one Singular lift (18 unknowns) is square, so every column order gives the same
   certificate, D = h^4 P16 (P16 even, irreducible); the Rabinowitsch form gives the same D. At a root of P16 mod
   2147483629, k4v4 is still in the ideal (lift with another support): an artefact. The support of that lift alone
   (`supp_root.py`, L2c, 47 unknowns) gives D = h^4 P20 P6, and gcd(D_L2, D_L2c) = h^4.
   Every certificate of links 2-4 is checked as a polynomial identity by `cert_line.py verify` (python-flint, with a
   +1/7 control) and by `verify2_sing.py` (independently written; Singular, characteristic 0). Line files: rebuilt
   from the export by independent code (`lines_check.py`: flint substitution, set equality). Files `runs/L2*`, `L3*`,
   `L4*` (certificates in git, a few kB each).
4. **Conclusion for h != 0** (once link 1 is in): k3v3 = 0 (link 1), k4v4 = 0, k3v1 = 0, k4v2 = 0, so the five
   targets vanish (step 2).

## Part B: h = 0 (exact)

Stage 9 suffices: the truncation of a stage-10 jet is a stage-9 jet with the same second jet, g_1 and targets (the same
step as M34's "decided locally at stage 9, hence at stage 10", accepted by its referee).
1. Export at h = 0, stage 9 (`ax0_q.py --stage 9 --M 1 --h 0 --s 0 --elim 1 --prime 0`): 48 equations in 17
   unknowns, no pivots (no guards); `runs/h0q_L9.json`. Targets: ay = -2k3v2, az = 2k3v3, s1 = 2k3v1 - 2k3v2,
   uy3 = k4v2, uz3 = -k4v4/3; gM = 4k3v2 - 12k3v0.
2. E_0 = -32k3v3^2 + 4k3v3 = 4k3v3(1 - 8k3v3), so k3v3 is 0 or 1/8.
3. Branch k3v3 = 1/8 is empty: 1 = sum C_i F_i with F = (E with k3v3 = 1/8, T2 gM - 1) (H0a; support 2465).
4. With k3v3 = 0: k4v4 = 0 (H0b, square 886); with k3v3 = k4v4 = 0: k3v1 = 0 (H0c), k3v2 = 0 (H0d), k4v2 = 0 (H0e).
   These are point certificates (no parameter): D = 1, so one certificate per step suffices. All checked by flint and
   by Singular (H0b-H0e in two column orders; H0a in order nat: 1071 rationals of <= 1264 bits, from 80 primes by
   `recon_fast.py`).
5. Hence all five targets vanish at h = 0.

## Controls and second engine

- Not vacuous (exact, `nonvacuous.py`): with k3v1, k3v3, k4v2, k4v4, k5v1, k6v2, k7v1 = 0 all 47 equations vanish
  identically (V is the symmetric family, k3v0 k4v0 k5v0 k6v0 k7v0 free) and gM = 64h^4 + 192h k3v0 there; at h = 0
  (stage 9) the 48 equations vanish when the 13 u-coordinates are 0, and gM = -12 k3v0.
- Negative controls: a coordinate that does not vanish on V (k4v0) gets no certificate (Singular: "2nd module does not
  lie in the first"); every certificate: flint +1/7 at one coefficient detected; Singular +1 at a valid integer
  coefficient (L2c nat, H0b nat, H0a: FAILED, remainders 60, 14, 16 terms).
- Second engine on a slice (K57; M35's adapted-variable engine through M34's ORIGINAL `ax0_adapted.py`, run in the
  private root; Singular std on text read by own code, inputs linted): stage 10, M = 1, h = 3, mod 65521 and 65519:
  base ideal = (nr2, nr3, ni2, ni3, ni4, ni5, ni6, T2 a2 - c) (dim 5), the five targets nr2, ni2, s1, nr3, ni3 all
  unit (`runs/second_engine_h3.txt`).

## Reproduction

`bash swarm/M55/run_all.sh` (about 15 min, < 2.5 GB): export, K57 at three primes, line files, links 2-4, h = 0.
Link 1: `cluster/README.md` (L1CERT); the same tools reproduce M53's refereed largest certificate exactly (content
sha256 74f4674a...c079 from 170 or from 45 primes), which validates `pp_task.py` + `recon_fast.py`.

Trust base: X29's exporter and M34's driver (`ax0_par.py`, `parelim.lin_eliminate`), through M53's Q-copy
`ax0_q.py` (checked against the original at three primes); python-flint; Singular.
