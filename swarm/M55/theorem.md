Last updated 2026-11-19 19:49 by M55 (Claude Opus 5.5)

# M55: (AX0)(ii) at the simple zero, stage 10, exact over Q for every complex h

Setting: M34 `theorem.md` Sec. 3 ((AX0), Theorem A0). Jets: X29's (chi, u) jet model (`swarm/X29/inv_model.py`; real
invariant stage-L jets in normal form, M26 Definition 27) driven by M34's `ax0_par.py`: axis-type point with W(0) = 0,
second jet (a, h, k, r, t) = (0, h, 1, h, 2s - h), part (ii): s = 0, g_1 = [x^1] gamma != 0, stage <= 10. Targets (M34's
job AX0P2s10): ay = alpha_y, az = alpha_z, s1 = [x^1] varsigma, uy3 = d_x^3 u_y(0), uz3 = d_x^3 u_z(0).

**Theorem ((AX0)(ii) at stage 10).** Let h be any complex number, and let (chi, u) be a stage-10 jet of X29's model
with second jet (a, h, k, r, t) = (0, h, 1, h, -h) (that is, s = 0) and g_1 = [x^1] gamma != 0. Then

    alpha_y = alpha_z = 0,   [x^1] varsigma = 0,   d_x^3 u_y(0) = d_x^3 u_z(0) = 0.

Every identity used below lies in Q[h, x], so the statement holds for complex jets as well as real ones.

- **Hypotheses (trust base).** (1) The stage <= 10 conditions are those that X29's exporter and M34's driver
  (`ax0_par.py`, `parelim.lin_eliminate`) produce. Here they are run over Q by M53's copy `ax0_q.py`, which was checked
  against M34's unchanged original at 65521, 65519 and 32003 (Part A, step 1). (2) python-flint and Singular compute
  correctly. Each certificate is checked twice, by two independently written checkers (one on python-flint, one on
  Singular), with negative controls.
  (3) For link 1 (Part A, step 3) the two certificates exist only on the cluster. Git holds their content sha256 and
  the logs of both checks (evidence map below).
- **Evidence level: exact over Q, computer-assisted; not refereed.** In the terms of `rules/COMMON.md`, "proved" needs
  a referee. Before this lane the statement was a CLAIM: `[1]` mod 65521 and 32003 for h symbolic (M34, jobs
  29465281 / 29465278), and h = 0 mod 65521 at stage 9 (M34).
- **Scope.** This is part (ii) of (AX0) only. Theorem A0 (M34) needs (AX0) at stage 10 in both parts. Part (i)
  (s = 0 is forced) has two or three parameters and is still mod p (STATUS row (AX0)(i)). Stage 9 does not suffice for
  (ii): 1554 exceptional h mod 32003 (M34).

Status (19 Nov 19:44): complete. Part A covers h != 0, and its link 1 is the cluster answer L1CERT (19 Nov
19:14-19:36). Part B covers h = 0.

## Part A: h != 0

1. **Reduction (exact, over Q[h]).** `ax0_q.py --stage 10 --M 1 --h sym --s 0 --elim 1 --prime 0` is M53's Q-version
   of M34's exporter path with the output path changed (25 s). It produces the stage <= 10 conditions after X29's
   constant-pivot elimination, then runs M34's `lin_eliminate` with pivots in Q[h]: x = -r/c, numerators kept,
   contents divided out. All 102 pivots and removed contents are rational multiples of powers of h. They are recorded
   in the export under the key `raw_guards`, and the printed guard list is `h`; `targets_m1.py` (1) checks this again
   (`runs/targets_m1.txt`). So for h != 0 every jet gives a common zero of the 47 equations E_0..E_46 in the 12 unknowns
   k3v0, k3v1, k3v3, k4v0, k4v2, k4v4, k5v0, k5v1, k6v0, k6v2, k7v0, k7v1, with gM != 0 (gM = a power of h times g_1).
   Each target is a power of h times its exported polynomial. The export is `runs/m1q_L10.json.xz`, with content
   identical to M53's `swarm/M53/runs/ax0/m1q_L10.json.xz`.
   K57 check against M34's ORIGINAL `ax0_par.py`, run unchanged in a private fake root (`m34_orig.py`; sha256
   607e3d2c...). At 65521 and 65519 the exact export reduced mod p equals M34's output: the 47 equations as sets (up to
   scalars), gM, the guard product h and all five targets exactly (`runs/k57_65521.txt`, `runs/k57_65519.txt`). At
   32003 M34's script takes another pivot path (52 equations). There gM, the guard and the five targets are exactly
   equal, and the localised ideals (equations + T2 gM - 1) have equal reduced Groebner bases at 3 random h0 (Singular,
   own text; `runs/k57_32003.txt`).
2. **Targets (exact).** With gM = 64h^4 + 256h^2 k3v3 + 192h k3v0 + 128k3v3^2 - 16k3v3:
   ay = 8k3v3 - 64k3v3^2 - 64h^2 k3v3, az = 2k3v3, s1 = ay - 32h k3v1, uy3 = k4v2,
   uz3 = -(2/3)h^2 k3v3 - h k3v1 - (2/3)k3v3^2 + k3v3/12 - k4v4/3.
   So all five vanish when k3v3 = k4v4 = k3v1 = k4v2 = 0. `targets_m1.py` (2), (3) confirms that these formulas are
   exactly the exported gM and targets and that the targets vanish there. A negative control (a wrong formula and an
   extra guard) is detected (`runs/targets_m1.txt`).
3. **Chain of one-parameter certificates (membership form).** Take a coordinate c and the rows F: the equations with
   the earlier coordinates set to 0, plus T2 gM - 1. A certificate is an identity
   D(t) c = sum_i C_i(t, x) F_i(t, x) in Q[t, x] with t = h (`cert_line.py` with a monomial right-hand side; M53's
   form had T c - 1 and rhs 1). At a jet with h != 0 put T2 = 1/gM. Every F_i vanishes, so D(h) c = 0. Two
   certificates with gcd(D_1, D_2) = h^k give c = 0 for h != 0, because a common root of D_1 and D_2 is a root of
   their gcd (Bezout in Q[h]). Each later link uses the earlier coordinates = 0, which hold at the jet by the earlier
   links.

   | link | c | rows | zeroed | support | square | certificates: deg D = factors over Q (up to a constant) | gcd over Q |
   |---|---|---|---|---|---|---|---|
   | 1 | k3v3 | 43 equations without k7 (+ guard) | - | 7131 | 5460 | degasc: 1001 = h^13 (824h^2 - 21)(35978h^2 - 25) Q2^2 P4 P12 P964; rev: 1100 = h^14 P4 P6 P6' P22 P1048 | h^13 |
   | 2 | k4v4 | 47 (+ guard) | k3v3 | 18 / 47 | 18 / 46 | L2 nat: 20 = h^4 P16; L2c nat: 30 = h^4 P20 P6 | h^4 |
   | 3 | k3v1 | 47 (+ guard) | k3v3, k4v4 | 2 | 2 | nat (= rev): 1 = h | h |
   | 4 | k4v2 | 47 (+ guard) | k3v3, k4v4, k3v1 | 2 | 2 | nat (= rev): 3 = h^3 | h^3 |

   Notation: Pd and Pd' are irreducible over Q of degree d. The P4 of degasc and the P4 of rev are different
   polynomials, since the gcd is h^13. Q2 = 2323638922449785277173096 h^2 +
   50981803122257672311125 has purely imaginary roots. The real roots ±(21/824)^(1/2) and ±5/35978^(1/2) of D_degasc
   are not roots of D_rev. The cluster log prints factors of degree <= 2 explicitly and the others only by degree.

   **Link 1** (cluster request L1CERT, `cluster/README.md`; driver `cluster/l1cert.py`).
   - Line file `runs/L1_k3v3.json` (sha256 68b4a3493db1725fda74bc7c0939206280d1eae1c991b035b2d4249f7a655725). Its rows
     are the 43 equations of the export that do not contain k7v0, k7v1, plus T2 gM - 1; the rhs is k3v3; the
     unknowns are k3v0, k3v1, k3v3, k4v0, k4v2, k4v4, k5v0, k5v1, k6v0, k6v2, T2.
   - The support comes from one Singular lift mod p: 7131 unknowns in 16 cofactors. The pivot columns come from one
     RREF at a random t* in the two orders degasc and rev: `runs/L1_k3v3.degasc.struct.json` (sha256 fc3142f1...) and
     `runs/L1_k3v3.rev.struct.json` (sha256 5e4d0b18...), each a square system of size 5460.
   - Per order, 240 primes ran as 20 one-core array tasks of 12 primes (`pp_task.py`: power series at a random t0,
     Pade, per-prime solution). Every prime gave the same deg D, so none was dropped. Chinese remaindering used 239
     primes (modulus 7409 bits), followed by rational reconstruction (`recon_fast.py`). Every coefficient agrees with
     the 240th prime, 2147478649 (0 mismatches).

   | order | deg D | non-zero cofactor entries | rationals (cofactors + D) | max bits num + den | JSON size | content sha256 |
   |---|---|---|---|---|---|---|
   | degasc | 1001 | 2819 in 16 cofactors | 1384110 + 1002 = 1385112 | 10304 | 3107546537 bytes | 47e87056b560d3a8c8315b1ba94b8c8524e4e451d0c170d71e8849e847aa4436 |
   | rev | 1100 | 3510 in 16 cofactors | 1894453 + 1101 = 1895554 | 8893 | 4387273158 bytes | 97e0d85eaadf9235c27a792f4deda9db0a7e3ea3e93a9acf3cca42201448c804 |

   Both certificates were checked on the cluster on 19 Nov, 19:16-19:31:
   - `cert_line.py verify` (python-flint): IDENTITY VERIFIED for both. It also asserts that the certificate's system
     hash equals that of `runs/L1_k3v3.json` and that D is monic. A negative control (+1/7 at the t^1005, resp.
     t^1104, coefficient of one cofactor entry) was detected.
   - `verify2_sing.py`, written independently (own parser, integer scaling with L of 5740, resp. 5090, bits, Singular
     in characteristic 0): COFACTOR_TERMS 1384110, resp. 1894453, REMAINDER_TERMS 0, IDENTITY VERIFIED.
   - `cert_line.py gcd` (flint, over Q): gcd(D_degasc, D_rev) = h^13, "gcd IS a product of the guards". The
     factorisations in the table come from the same log.

   The result agrees with the local gate at the prime 2147483629 (`runs/gcd_probe_l1.txt`):
   - deg D, the numbers of non-zero entries and the numbers of cofactor coefficients equal the gate's exactly;
   - the gcd mod p was h^13 there too;
   - Q2 reduces mod 2147483629 to h^2 + 606588202 (up to a constant), the factor the gate found twice in D_degasc and
     never in D_rev.

   No trust in the reconstruction is needed: whatever `recon_fast.py` produced was checked exactly afterwards. Its loop
   was rewritten by the orchestrator during the run (`result.md`, Tools).

   Link 2: the support of one Singular lift (18 unknowns) is square, so every column order gives the same certificate:
   nat and rev agree as rationals, and their content hashes differ only by the order of the entries
   (`runs/local_checks.txt`). That certificate has D = h^4 P16 (P16 even and irreducible), and the Rabinowitsch form
   (`mkline_ax0.py`, L2r) gives the same D. At a root of P16 mod 2147483629, k4v4 is still in the ideal (a lift with
   another support), so P16 is an artefact. The support of that lift alone (`supp_root.py`, L2c, 47 unknowns) gives
   D = h^4 P20 P6, and gcd(D_L2, D_L2c) = h^4.
   Links 3 and 4: D itself is a power of h, so one certificate suffices (nat and rev agree as rationals).
   Every certificate of links 2-4 is checked as a polynomial identity by `cert_line.py verify` (python-flint, with a
   +1/7 control) and by `verify2_sing.py` (Singular, characteristic 0). The line files of links 1-4 were rebuilt from
   the export by independent code (`lines_check.py`: flint substitution, set equality). Files: `runs/L2*`, `L3*`,
   `L4*` (certificates in git, a few kB each).
4. **Conclusion for h != 0.** Fix h != 0 and a jet as in the theorem. By step 1 it is a common zero of E_0..E_46 with
   gM != 0. Link 1 gives D_degasc(h) k3v3 = D_rev(h) k3v3 = 0. Since gcd(D_degasc, D_rev) = h^13 and h != 0, the two
   values are not both 0, so k3v3 = 0. Then link 2 gives k4v4 = 0, link 3 gives k3v1 = 0 and link 4 gives k4v2 = 0.
   By step 2 all five targets vanish.

## Part B: h = 0 (exact)

Stage 9 suffices: the truncation of a stage-10 jet is a stage-9 jet with the same second jet, g_1 and targets. This is
the same step as M34's "decided locally at stage 9, hence at stage 10", which its referee accepted.
1. Export at h = 0, stage 9 (`ax0_q.py --stage 9 --M 1 --h 0 --s 0 --elim 1 --prime 0`): 48 equations in 17
   unknowns, no pivots (no guards); `runs/h0q_L9.json`. Targets: ay = -2k3v2, az = 2k3v3, s1 = 2k3v1 - 2k3v2,
   uy3 = k4v2, uz3 = -k4v4/3; gM = 4k3v2 - 12k3v0.
2. E_0 = -32k3v3^2 + 4k3v3 = 4k3v3(1 - 8k3v3), so k3v3 is 0 or 1/8.
3. Branch k3v3 = 1/8 is empty: 1 = sum C_i F_i with F = (E with k3v3 = 1/8, T2 gM - 1) (H0a; support 2465).
4. With k3v3 = 0: k4v4 = 0 (H0b, square 886); with k3v3 = k4v4 = 0: k3v1 = 0 (H0c), k3v2 = 0 (H0d), k4v2 = 0 (H0e).
   These are point certificates (no parameter): D = 1, so one certificate per step suffices. All are checked by
   flint (`runs/local_checks.txt`) and by Singular (`runs/verify2_local.txt`). H0b-H0e exist in two column orders.
   H0a exists in order nat: 1071 rationals of <= 1264 bits, reconstructed from 80 primes by `recon_fast.py`.
5. Hence all five targets vanish at h = 0.

## Controls and second engine

- Not vacuous (exact, `nonvacuous.py`, output in `runs/local_checks.txt`). With k3v1, k3v3, k4v2, k4v4, k5v1, k6v2,
  k7v1 = 0 all 47 equations vanish identically: V is the symmetric family, with k3v0 k4v0 k5v0 k6v0 k7v0 free, and
  gM = 64h^4 + 192h k3v0 there. At h = 0 (stage 9) the 48 equations vanish when the 13 u-coordinates are 0, and
  gM = -12 k3v0.
- Negative controls:
  - a coordinate that does not vanish on V (k4v0) gets no certificate (Singular: "2nd module does not lie in the
    first"; last block of `runs/local_checks.txt`);
  - every certificate: flint +1/7 at one coefficient is detected (`runs/local_checks.txt`; link 1: the cluster verify
    logs);
  - Singular +1 at a valid integer coefficient gives FAILED: L2c nat at coefficients 0 and 300, H0b nat at 0 and 300,
    and H0a nat at 500, with remainders of 18, 60, 14, 14 and 16 terms. An index beyond the coefficient count (777)
    injects nothing and verifies, as it should (`runs/verify2_local.txt`, fault controls).
- Second engine on a slice (K57; CLAIM level, mod p). M35's adapted-variable engine was run through M34's ORIGINAL
  `ax0_adapted.py` in the private root, with Singular std on text read by own code and linted inputs. At stage 10,
  M = 1, h = 3, mod 65521 and 65519: base ideal = (nr2, nr3, ni2, ni3, ni4, ni5, ni6, T2 a2 - c) (dim 5), and the five
  targets nr2, ni2, s1, nr3, ni3 all give the unit ideal (`runs/second_engine_h3.txt`).

## Evidence map

| step | statement | evidence | where |
|---|---|---|---|
| A1 | export over Q[h], guards h^k | exact; K57 at three primes | `runs/m1q_L10.json.xz` (`ax0_q.py`); `runs/k57_65521.txt`, `k57_65519.txt`, `k57_32003.txt` (`m34_orig.py`, `k57_check.py`); `runs/targets_m1.txt` (1) |
| A2 | targets in the ideal of k3v1, k3v3, k4v2, k4v4 | exact | `runs/targets_m1.txt` (`targets_m1.py`) |
| A3 | line files = export with zeroed coordinates | exact, independent code | `runs/L1_k3v3.json`, `L2_k4v4.json`, `L2c_k4v4.json`, `L3_k3v1.json`, `L4_k4v2.json` (`mkline_mem.py`); `runs/local_checks.txt` (`lines_check.py`) |
| A3, link 1 | k3v3 = 0 for h != 0 | exact: two certificates, each checked by flint and Singular; gcd h^13 | certificates on the cluster: `out/M55/L1CERT/<order>/L1.<order>.cert.json` (relative to the cluster checkout; content sha256 in the table above); logs in git: `rounds/R8/cluster_out/M55_L1CERT/` (`recon_degasc3.out`, `recon_rev3.out`, `verify_degasc.out`, `verify_rev.out`, `verify2_degasc.out`, `verify2_rev.out`, `gcd.out`); job rows: `rounds/R8/JOBS.md`, M55/L1CERT; inputs in git: `runs/L1_k3v3.json`, `runs/L1_k3v3.degasc.struct.json`, `runs/L1_k3v3.rev.struct.json` |
| A3, links 2-4 | k4v4, k3v1, k4v2 = 0 for h != 0 | exact | `runs/L2_k4v4.*.cert.json`, `L2c_k4v4.*.cert.json`, `L3_k3v1.*.cert.json`, `L4_k4v2.*.cert.json`; flint and gcd: `runs/local_checks.txt`; Singular: `runs/verify2_local.txt` |
| B | h = 0 | exact | `runs/h0q_L9.json`, `runs/H0*.json`, `runs/H0*.cert.json`; flint: `runs/local_checks.txt`; Singular: `runs/verify2_local.txt` |
| controls | not vacuous; faults detected | exact | `runs/local_checks.txt`, `runs/verify2_local.txt` |
| second engine | targets unit at h = 3 | CLAIM (mod 65521, 65519, slice) | `runs/second_engine_h3.txt` |

Not in git:
- the two link-1 certificates (3.1 and 4.4 GB; kept on the cluster);
- the per-prime files and per-task logs of the L1CERT array (not copied back; the recon logs report 240 primes per
  order, none dropped);
- the certificates' `stats` dictionaries (the recon and verify logs give the same counts).

## Reproduction

- `bash swarm/M55/run_all.sh` (about 15 min, < 2.5 GB) reruns the export, K57 at three primes, the line files, links
  2-4 and h = 0. `targets_m1.py` rechecks A1 (guards) and A2 on the committed export.
- Link 1: `cluster/README.md`, L1CERT steps 1-4. Per order 20 one-core array tasks of 12 primes, about 3 min per prime
  (187 s and 1.2 GB in the local test). Then recon (16 and 21 min, 12.6 and 17.5 GB), the checks (4-8 min each;
  Singular peaks 4.1 and 5.2 GB; the flint check's memory was not logged) and the gcd (6 min).
- The same pipeline reproduces M53's refereed largest certificate exactly (content sha256 74f4674a...c079), now from 28
  primes.

Trust base: X29's exporter and M34's driver (`ax0_par.py`, `parelim.lin_eliminate`), through M53's Q-copy `ax0_q.py`
(checked against the original at three primes); python-flint; Singular.
