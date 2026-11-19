Last updated 2026-11-19 10:59 by M55 (Claude Opus 5.5)

# M55 NOTES: (AX0)(ii) at the simple zero, stage 10, exact over Q for all h (M53's chain of line certificates)

**Status (10:59):** K57 check done (65521, 65519 set-equal; 32003 ideal-level). Chain found: k3v3 (big link 1) ->
k4v4 -> k3v1 -> k4v2 (tiny); links 2-4 CERTIFIED locally (gcds h^4, h, h^3). Link 1 (membership form, 10 unknowns,
43 eqs): support 7131, square 5460 x 5460 (struct locally, 87 s, 1.95 GB); its series at one prime (gate) running.
Earlier: started. Reading done; tools copied from M53 (`cert_line.py`, `verify2_sing.py`, `singrun.py`,
`order_probe.py`, `mkline_ax0.py`, `chain_link.sh`, `ax0_chain.sh`, `ax0_q.py`, `targets_check.py`, `vanish_q.py`).
Large files go to `swarm/M55/work/` (git-ignored; /tmp quota shared and nearly full: 5.5 of 6.2 GB at 10:28).

## Statement (M34 `theorem.md` Sec. 3; cluster AX0P2s10)
`ax0_par.py --stage 10 --h sym --s 0 --elim 1 --tests ay,az,s1,uy3,uz3` (M = 1): s = 0, g_1 = gM guarded (T2 gM - 1),
guard h (T5 h - 1); five targets ay, az, s1, uy3, uz3. Mod p: `[1]` at 65521 (ELIM 76 -> 47 eqs) and 32003 (76 -> 52 eqs!)
for all five (jobs 29465281 / 29465278). h = 0: decided locally mod p at stage 9 (M34 `runs/ax0_h0.txt`).

## Plan
1. Export over Q[h] (`ax0_q.py --M 1`), guard list = {h}; K57 check against M34's ORIGINAL `ax0_par.py` at two primes
   (run in a private fake root under `work/` so nothing is written into swarm/M34): equations, gM, five targets, guards.
2. Targets -> ideal of a few coordinates (exact). Vanishing coordinates (M53): k3v1 k3v3 k4v2 k4v4 k5v1 k6v2 k7v1.
3. Link sizes: point lifts (Rabinowitsch 1 and direct membership c in I), choose the chain; later links' sizes.
4. Gate: first link struct size + deg D at one prime + order probe (locally if memory-efficient code fits 3 GB, else
   the cluster gate job). Then one cluster request for the first link (array of one-core tasks).
5. h = 0 separately (point certificate).

## Log (workstation time)
- 10:28 read rules, MISSION, M53 REVIEW/result/theorem/NOTES/tools, M34 result/theorem Sec. 3-4/ax0_par/parelim,
  M49 cluster README/ocert, M52 cluster README, STATUS rows, K23/K40/K57/K65, bulletin tail.
- 10:33 export `runs/m1q_L10.json` (`ax0_q.py --stage 10 --M 1 --h sym --s 0 --elim 1 --prime 0 --tag m1q`, 25 s):
  47 equations, 19277 terms, unknowns k3v0 k3v1 k3v3 k4v0 k4v2 k4v4 k5v0 k5v1 k6v0 k6v2 k7v0 k7v1, GUARD h; all 102 raw
  pivots/contents are const*h^k (recorded in the export, key raw_guards). Content identical to M53's m1q_L10.json.xz.
- 10:35 the five targets (exact, read off the export): ay = 8 k3v3 - 64 k3v3^2 - 64 h^2 k3v3, az = 2 k3v3,
  s1 = ay - 32 h k3v1, uy3 = k4v2, uz3 = -(2/3) h^2 k3v3 - h k3v1 - (2/3) k3v3^2 + k3v3/12 - k4v4/3.
  So they lie in the ideal of FOUR coordinates k3v1, k3v3, k4v2, k4v4. gM = 64h^4 + 256h^2 k3v3 + 192h k3v0 + 128k3v3^2 - 16k3v3.
- 10:38 `subsys.py` (subsystems = equations whose unknowns lie in a growing set, random h mod 2147483629, Singular):
  S = {k3v0,k3v1,k3v3,k4v4}: 7 eqs, dim 3, nothing vanishes; +k4v0,k4v2: 15 eqs, dim 2, nothing; +k5v0: 22, dim 3,
  nothing; +k5v1: 30 eqs, dim 3, k3v1 k3v3 k4v4 k4v2 k5v1 vanish (!); full 47: dim 5, all 7 vanish.
- 10:40 point lifts (`lifts.py`, mem = lift(I, c) with I = (E, T2 gM - 1); rab = M53's Rabinowitsch lift of 1):
  full system: mem 7131 terms for EVERY coordinate (k5v1 k3v1 k4v2 k3v3 ...; 16 cofactors, deg <= 9, 17 s);
  rab: k5v1 7132, k3v1 14001, k4v2 15107, k3v3 no answer in 100 s. Subsystem S4 (30 eqs): mem 19656 (larger).
  After k5v1 = 0: mem 6829-6830 for k6v2 k3v1 k4v2 k3v3 k4v4 (k7v1 61686): the chain does NOT collapse after k5v1.
- 10:42 M34's ORIGINAL ax0_par.py run in a private fake root (`m34_orig.py`; work/m34root, symlinks; sha256 607e3d2c...):
  65521: ELIM 76 -> 47, 19277 terms, GUARD h; 32003: 76 -> 52 equations, 20492 terms, GUARD h (other pivot path).
- 10:45 K57 check (`k57_check.py`, outputs below): M34 ORIGINAL vs exact export: 65521 and 65519: base equations
  SET-EQUAL (47 = 47, up to scalars), gM EXACT, guard product h EXACT, all five targets EXACT. 32003 (M34 takes another
  pivot path: 52 equations): gM, guard, five targets EXACT; the localised ideals (base + T2 gM - 1) have equal reduced
  Groebner bases at 3 random h0 (Singular, own text; 8 elements: the 7 coordinates + guard), targets in both.
- 10:48 zero-set matrix (`runs/lifts_zero1.txt`, mem lifts): after k3v3 = 0 EVERYTHING collapses (k3v1 39, k4v4 18,
  k4v2 193, k5v1 185, k6v2 235, k7v1 1158 terms); after k3v3 = k4v4 = 0: k3v1 2, k4v2 9. Other first coordinates do
  not collapse the rest (k4v4: 4654; k3v1: 31935; k4v2: 3487; k5v1: 6829; k7v1: 7131). => chain k3v3 -> k4v4 -> k3v1
  -> k4v2; only link 1 is big. Subsystems for k3v3: S4 (30 eqs) 19656 terms, S5 25759, S6 (43 eqs, 10 unknowns, no k7)
  7131 = full. Link 1 uses S6.
- 10:50 tool changes (copies): `cert_line.py` membership form (system key 'rhs': D(t) * rhs = sum C_i F_i; support =
  Singular lift of rhs; struct/series/verify use rhs; verify asserts D != 0 and monic), lean series inverse (nmod_mat
  filled by non-zeros, row-wise extraction); `verify2_sing.py` membership form (S = L D RHS - sum ..., asserts D != 0);
  `mkline_mem.py` (membership line systems, --zero, --vars); `chain_link.sh` (M55 paths, deletes series files);
  `supp_root.py` (support at a root of a non-guard factor of D, M53 step 6).
- 10:52 link 1 `runs/L1_k3v3.json` (S6: 43 equations + T2 gM - 1, unknowns k3v0 k3v1 k3v3 k4v0 k4v2 k4v4 k5v0 k5v1
  k6v0 k6v2 T2, rhs k3v3, t-degree <= 20; sha256 68b4a349...): support 7131 unknowns in 16 cofactors (16 s);
  linear system 6467 rows x 7131 columns, 241707 non-zeros; struct degasc: rank 5460, square 5460 x 5460, entry
  t-degree <= 18 (87 s, 1.95 GB peak, locally).
- 10:55 links 2-4 (membership form, full 47 equations, earlier coordinates zeroed; `chain_link.sh`, 60-80 primes):
  L3 k3v1 (zero k3v3,k4v4): support 2; nat, rev: gcd = h. L4 k4v2 (zero k3v3,k4v4,k3v1): support 2; gcd = h^3.
  L2 k4v4 (zero k3v3): support 18 = square: nat and rev give the SAME certificate, D = h^4 P16 (P16 even); the
  Rabinowitsch form (`mkline_ax0.py`) gives the same D. `supp_root.py`: at a root of P16 mod 2147483629 k4v4 IS in the
  ideal (lift 47 terms, other support) => artefact; root-only support (L2c, 47 unknowns, rank 46): D = h^4 P20 P6;
  gcd(D_L2.nat, D_L2c.nat) = h^4. All six certificates: flint + Singular VERIFIED, flint controls detected.
