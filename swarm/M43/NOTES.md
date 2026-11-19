Last updated 2026-11-19 00:58 by M43 (Claude Opus 5.5)

# M43 notes (memory; a fresh agent continues from MISSION.md + this file)

Status (00:58): step 1 DONE (exact certificate at p0, two checkers). Next: step 2/3 (infinity over p0, stage 9), step 4 (O*).

## Plan (MISSION.md order)
1. Exact certificate: stage-<=10 system at p0 = (1,-2,3/2) (M31 exporter, M42 slice core: 5 core + 13 stage-10 polys
   in s1v,s2v,nr2,nr3,ni2) has no solution over C. Route K23(a): minimal subset unit mod p, Singular lift over Q,
   two independent checkers (flint + Singular), raw-to-slice link checked.
2. Stage 9: closure of X9 = V(F_sym) has no point at infinity over p0 (local residual arguments, p symbolic).
3. All six components at infinity, not only O*.
4. O* with p symbolic (moving frame), two levels max.
5./6. Theorem, assembly.

## Log
- 00:25 `subsets.py 32003 scan|greedy`: mod 32003 the 13 stage-10 polys ALONE are unit (1.2 s); core5 + g_j unit for
  j in {5,6,7,8,11,13,16}; g9,g10,g12,g14,g15,g17 lie in the stage-9 ideal mod p. Minimal unit subset (greedy, big
  first): [2,7,10,11,12,15] (removing any one leaves 408-656 points).
- 00:31 `qstd.py G13`: Singular std over Q of the 13 stage-10 polys: no answer in 600 s (degree 14, 223 MB). DEAD route.
- 00:38 cluster request CORE10 written (cluster/README.md, script cluster/core10_sym.py, tested at L = 9: reproduces
  M42's core) and registered (`swarm/sw ask`).
- 00:44 `cert_slice.py 32003 all` (70 s): EXACT certificate 1 = sum a_i g_i over Q for the 18 slice polys at p0.
  Supports from Singular lift mod 32003 (deg(a_i g_i) <= 15, 3071 terms), restricted linear system 2913 x 3071, rank
  2528 mod p, square subsystem solved over Q by flint (Dixon), identity verified by flint. 10 nonzero cofactors
  (g2 = core f2 and stage-10 polys 7..13, 15, 16), 2494 terms, coefficients up to 10343 digits (num+den).
  Files: runs/cert_p0_recipe.json (unknowns, equations, sha256 of the cofactor text; in git),
  runs/cert_p0_cof.out (25 MB cofactor text) and runs/cert_p0_full.json.gz.out (12 MB): LOCAL ONLY (> 2 MB),
  regenerate with cert_slice.py (deterministic; sha256 d6a338b9...0da3f).
- 00:52 checker A `check_cert_flint.py` (6 s): raw stage-<=10 conditions at p0 from the exporter (53 rows, 24
  unknowns), own re-implementation of M31's substitution rule with row labels -> 18 polys identical to M42's slice
  polys; identity verified; fault injection (--fault) -> False. Pivots in runs/cert_p0_pivots.json.
- 00:56 checker B `check_cert_singular.py` (70 s): Singular redoes the substitutions from text (pivot rows checked
  linear with constant coefficient), derived rows proportional to g_i, sum a_i g_i - 1 == 0: VERIFIED; with --fault:
  IDENTITY_OK 0, NOT verified. => Lemma 1 hypothesis (a) EXACT in this model (K40: checker B off python-flint/qslib).
