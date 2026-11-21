Last updated 2026-11-20 22:51 by the reproduction agent (Claude Opus 5.5)

# M57 review (round 8): (AX)(ii-a), second target, exact over Q on the whole (h0, g0)-plane

Read in full: MISSION.md, PRIOR_ART.md, result.md, theorem.md, NOTES.md, rerun.sh, runs/manifest.json, `verify_flint.py`,
`verify_sing.py`, `closure_check.py`, `res_modp.py` (resultant and interpolation), `exact_geom.py`, `origin_exact.py`,
`lemma_c_check2.py`, `factor_modp.py`, `control/k57_point.py`; X37 `second_chart_proof.md`, `generate.py` (chart B,
`imag` form), `REVIEW.md`; M53 `REVIEW.md`; STATUS row (AX)(ii-a); K40, K43, K57, K64, K65.
Runs: cores 8-11, every process < 1.1 GB, all finished; my scripts (not in git) in the scratchpad `ref_M57/scripts/`:
`refeval.py` (identity by evaluation), `refgeom.py` (local data, sympy + own hull code), `refres.py` (own modular part),
`reffactor.py`. Large scratch files deleted; nothing written into `swarm/M57/work/`.

## Verdicts

1. **The three certificates** D_k = sum N x^m F_i in Z[h0, g0, a6v, s1v, s2v, s5v, nr3, tt] (degasc, nat, degasc_rev;
   F_1..F_21 = rows of M53 `runs/planeB_Q.json`, sha256 9630d264... checked; F_22 = h0 g0 (16h0 + g0) s1v tt - 1).
   **ACCEPTED (exact).**
   - File sha256 of `work/cert_*.json` = manifest; content sha256 recomputed by my code = theorem.md's table.
   - `verify_flint.py`: VERIFIED, 2.8 / 6.4 / 8.5 s. `verify_sing.py` (scratch copy): VERIFIED, 4.5 / 10.0 / 14.0 s,
     peak 0.20 / 0.51 / 0.72 GB. My `refeval.py` (own parser; identity at 3 random points mod random 61-bit primes):
     holds for all three.
   - Structure (my code): row indices 0..21, all exponents >= 0 (so N x^m are polynomials and evaluation at any point
     is a ring map), D != 0. Rows used: degasc 10 rows, nat 9 rows, neither the guard row; degasc_rev 11 rows incl. the
     guard (dropping the -1 of F_22 breaks degasc_rev only, as it must).
   - My faults: an exponent shift (g-exponent +2 in one numerator term) and a changed row index: FAILED in flint
     (15 / 31 x-monomials) and in Singular (202 / 172,257 remainder terms); in `refeval.py` +1 coefficient, exponent
     shift, sign of a D coefficient: FAILED.
2. **Theorem 1** (chart B empty where h0 g0 (16h0 + g0) D'_1 != 0; D'_1 of total degree 161, irreducible over Q).
   **ACCEPTED (exact, computer-assisted).** From verdict 1 by evaluation. Irreducible: also mod 2147483629 and 65521
   (degree kept), and flint factors D'_1 over Z as 24 times one irreducible factor of degree 161.
3. **Lemma C** (A = D'_1, B = D'_2, C = D'_3 have no common zero in C^2 with g0 != 0). **ACCEPTED (exact,
   computer-assisted).** Proof read line by line; it is correct as written.
   - What is counted. No global intersection count is used. The pair (A, B) only fixes ord_g and deg of the ONE
     resultant S = Res_h(A, B) in Z[g] exactly: (F1) + exact local lower bounds give ord_g S >= 2409 + 4 * 4 = 2425
     (origin, four roots of q4 on g0 = 0); (F2) + the bound at [0:1:0] give deg S <= 161 * 223 - 4368 = 31535.
     Specialisation mod p can only raise ord_g and lower deg, so ord_g S-bar = 2425 and deg S-bar = 31535 give
     equality over Q and p divides neither the g^2425-coefficient nor lc(S). The directions are right. The third curve
     enters only through gcd(S-bar, Res_h(A, C)-bar) = g^2389 and Gauss's lemma (step 3): the minimal polynomial m of a
     common g0 != 0 keeps its degree mod p (lc(m) | lc(S)), divides S*-bar (prime to g) and the gcd: impossible.
     Res_h commutes with reduction because the h-leading coefficients are integer constants prime to p (checked).
   - Classical inputs: (F1), (F2), (W) are proved in 3.1 and correct; (M) is Fulton. (N): I checked the sketch (Newton
     polygon of a branch = segment [(m, 0), (0, n)], Minkowski additivity of MV, l_G = MV with a segment, lift of the
     branches to the strict transform at (0, tau)); only lower bounds are used, so any missed excess only weakens the
     bound and would have shown up as a mismatch with the mod-p values.
   - Exact data, re-derived by my own code (sympy, own monotone-chain hull, MV by covolume of the Minkowski hull of
     vertex sums): deg_h = total degree 161 / 223 / 217 with constant h-leading coefficient; Newton polygons as in 3.2;
     MV 2407 / 2369 / 3715; common face roots: only tau = 64/3 on k = 3 for (A, B) (gcds over Q on k = 1, 2, 5 are
     constants), simple in both faces; strict transforms at (0, 64/3) with [h^0 s^0] = [h^1 s^0] = 0, [s^1], [h^2] != 0
     (local MV 2); q4^2 | A(h, 0), B(h, 0), q4 | [g^1]A, [g^1]B (q4 has 4 distinct non-zero roots); weighted orders
     at [0:1:0] 78 / 112 / 108. All three D' are odd under (h, g) -> (-h, -g) (K55), which explains [h^1 s^0] = 0.
     `lemma_c_check2.py` rerun: output identical to `runs/lemma_c_check2.txt` (0.7 s).
   - Modular part: `closure_check.py` at 2147483647 rerun (11 s): same numbers. Independently (`refres.py`, prime
     2013265921, evaluation at all 2^16-th roots of unity, own inverse NTT, interpolant checked against direct
     resultants at 3 random points, flint's univariate resultant checked by my own Euclid at 3 points; 46 s, 0.6 GB):
     deg S12 = 31535, ord_g S12 = 2425, deg S13 = 30725, ord_g S13 = 2389, gcd(S12, S13) = g^2389, and an xgcd
     certificate U (S12 / g^2425) + V S13 = const != 0 checked by my own evaluation at 4 random points.
4. **Theorem 2** (every invariant vacuum stage-10 jet, k0 = 1, s0 = 0, with nr2 = 0 has ni2 = 0, for every complex
   (h0, g0) with g0 != 0). **ACCEPTED (exact, computer-assisted).**
   - Case split complete. 16h0 + g0 = 0: I printed D[0,0,1] from M31's export (`swarm/M31/runs/iia_L10.json`); on
     nr2 = 0 it is exactly (16h0 + g0)(s1 + ni2) + g0 ni2, so g0 ni2 = 0. h0 = 0: X37's certificate (ACCEPTED).
     Otherwise ni2 != 0 gives B = s1 + ni2 != 0, hence a zero of F_1..F_22 (chart B, guard h0 g0 (16h0 + g0) B), hence
     D_k = 0, hence (h0 g0 != 0) A = B = C = 0: excluded by Lemma C. Stripped guard factors: only h0^4 and g0^b; h0 = 0
     is X37's case, g0 = 0 is outside (AX); 16h0 + g0 divides no D and is not needed.
   - System: the plane file is byte-identical to the one under M53's ACCEPTED Theorem 1 (its restriction to g0 = 6),
     built by X37's chart-B code (`imag_h`: pivots allowed in g0, h0, B). Trust base as for X37's h0 = 0 certificate
     and M53 Theorem 1: M31's `qexp` and X37's construction. K57: M50's e50 and qexp give equal ideals on nr2 = 0 at
     stage <= 9 and <= 10 at the lane's two points and at mine, (101, -37) mod 2147483629 (AGREE, 1.4 s).
5. **Tool** (`biv_cert.py`, `recon_biv.py`): **accepted as a tool.** Only the exact checks carry the proof; the
   engine, pivots, support, CRT only propose candidates. Determinism and stability under fewer primes not rerun
   (`rerun.sh`, 1.5-2 h, beyond my limit).
6. **Controls.** K57: CLAIM-level control (mod p, three points), passed. K64 (stage-9 plane: E_q divides D9 on
   g0 = 6, mod 2147483587): positive control as measured, not rerun (about 30 min).

## Errors and overstatements

1. theorem.md l. 26, "Chart B (X37, ACCEPTED reduction ...)": the wording M53's referee corrected (M53 REVIEW
   Error 4). X37's verdict 1 is CLAIM (two primes); its "Formulation" paragraph read the reduction, which is the trust
   base of X37's ACCEPTED h0 = 0 certificate and of M53 Theorem 1. Say that.
2. theorem.md l. 66 cites irreducibility mod 2147483647, 2147483629 and 1000003; `runs/factor_modp.txt` has only
   2147483647 and 1000003. The statement is true (verdict 2).
3. theorem.md l. 57 and result.md row 1, "faults ... a deleted term ... fail in both": the deleted term was run in
   flint only. My exponent and row faults fail in both, so the claim holds in substance.
4. theorem.md l. 20, result.md l. 10, 18, 82: "unrefereed" -> ACCEPTED (this review).
5. Not an error in the proof: the origin mistake ("tangent cones coprime", PRIOR_ART's 37 * 57 = 2109; the "154" of
   `closure_modp.py`) stayed in the mod-p exploration; Lemma C uses only the Newton-polygon bound 2409.

## STATUS changes

`rounds/R8/STATUS.md`, Finite statements, row (AX)(ii-a):
- Column "Exact over Q", replace the whole cell by: `second target (chart nr2 = 0): nr2 = 0 => ni2 = 0 for ALL complex
  (h0, g0) with g0 != 0, stage 10 (M57 Theorem 2, ACCEPTED, computer-assisted: three chart-B certificates over
  Z[h0, g0], flint + Singular, referee's evaluation check and faults; Lemma C: the three stripped denominators have no
  common zero with g0 != 0, by exact local intersection bounds and Res_h mod p, re-derived by the referee at a fourth
  prime; h0 = 0 by X37's certificate, 16 h0 + g0 = 0 by the stage-5 row; subsumes X37's h0 = 0 and M53's g0 = 6);
  off the explicit irreducible curve D'_1 = 0 (degree 161) by one certificate (M57 Theorem 1); g0 = -8 h0 != 0:
  nr2 = nr3 = 0 => ni2 = 0, stage 9 (X37)`.
- Column "mod p / numerical": delete the leading item `second target: nr2 = 0 => ni2 = 0 for ALL (h0, g0), g0 != 0,
  stage 10, two primes (X37; referee reran both primes, M35 engine on two slices and on h0 = 0); `; keep the rest.
- Column "Missing", replace by: `first target nr2 (no jet with nr2 != 0) for all (h0, g0): mod p pending (X37 AX11R,
  stage 11, h0 g0 != 0, job 29607521; M52 IIA10, stage 10, h0 g0 (8 h0 + g0) != 0, jobs 29648036/29648037); on h0 = 0:
  decided mod two primes by two engines (M41 CEN3; AXP2h had no answer in 7.8 h); over Q open (exact only on M31's
  slices). With AX11R, (ii-a) holds at nominal stage <= 11`.

Main implications, row Theorem 1 (elliptic axis), column Status: `implication proved in outline (M25 line ODEs in
outline); of its hypothesis (AX) (stage 10), part (ii-b) is exact over Q for all g0 != 0 (M31 + M54, refereed), and so
is the second target of (ii-a), nr2 = 0 => ni2 = 0 (M57, refereed); (i) and the first target of (ii-a) (no jet with
nr2 != 0) are open over Q`.

Q2: replace `as do the guard loci and (ii-a); (ii-b) is exact over Q for all g0 != 0 at stage 10 (M31 Theorem 1 + M54,
refereed);` by `as do the guard loci and the first target of (ii-a); (ii-b) and the second target of (ii-a)
(nr2 = 0 => ni2 = 0) are exact over Q for all g0 != 0 at stage 10 (M31 Theorem 1 + M54; M57 Theorem 2; refereed);`.

## KNOWLEDGE entries

    ### K67. Two-parameter statements over Q: bivariate certificates, closed by local bounds plus one resultant mod p
    - Lesson: a plane statement that is `[1]` mod p lifts to Q as in K65, with series on vertical lines, Pade, one
      horizontal line for the scale and interpolation in h0 (`swarm/M57/biv_cert.py`, `recon_biv.py`): 0.3-0.9e6
      coefficients of <= 750 bits, 40-90 primes, about 1 core-h per column order, exact checks in seconds. Each
      certificate leaves a curve D'_k = 0; three orders with no common zero off the boundary mod p close the plane
      without exact resultants over Z:
      - bound the local intersection numbers of ONE pair from below exactly at the shared boundary points
        (multiplicities, weighted orders at infinity, Newton polygons, one toric chart at a common rational face root);
      - if the bounds equal ord_g and Bezout minus deg of Res_h mod p, they fix ord_g and deg over Q (reduction raises
        the order and lowers the degree; the exact bounds go the other way);
      - then gcd(Res_h(A, B), Res_h(A, C)) mod p = power of g excludes every other common zero (Gauss's lemma; the
        h-leading coefficients must be constants prime to p).
      - Pitfall: tangent cones compared after dehomogenising miss a common tangent along an axis; use Newton polygons.
        Parity (K55) makes face roots degenerate (strict transforms even in h).
    - Scope: (AX)(ii-a) chart B, stage 10 (210 x 210 pivot systems); shared points: the origin, four points on
      g0 = 0, [0:1:0]. Two orders were not enough (29,110 common points mod p).
    - Evidence: exact (M57 Theorems 1, 2, Lemma C; refereed). Source: `swarm/M57/theorem.md`, `REVIEW.md`; added
      2026-11-19 by the referee of M57

K65, last sentence of Scope: replace "Two parameters are not addressed: ..." by "Two parameters: K67."

## Open ends

- (ii-a) over Q now needs only the FIRST target (no jet with nr2 != 0). Mod p it is pending (AX11R; M52's IIA10). Once
  a plane chart is `[1]` mod p with a pivot system of K65 size, K67 applies; measure D mod p for M52's chart B (L' = 0)
  first (its lines are decided mod p); M52's chart AN does not fit in 3 GB.
- The certificates (37-162 MB) are not in git; the proof reruns from `rerun.sh` (1.5-2 h, hashes in the manifest).
  Commit the three D_k (JSON 0.7 / 1.8 / 1.7 MB; xz 0.3 / 0.8 / 0.7 MB, measured) so that Theorem 1's curve and Lemma C's input are in
  the repository; keep the full certificates compressed outside git.
- Wording fixes: Errors 1-4. No cluster request is pending for M57.

## Addendum 2026-11-20: reproduction from git

- The three D_k are in git (committed with this review): `runs/D_degasc.json.xz`, `D_nat.json.xz`,
  `D_degasc_rev.json.xz` (xz 311 / 778 / 722 kB). Checked against the certificates still in `work/`: their file sha256
  and recomputed content sha256 equal `runs/manifest.json`; D equal term by term; h^4 g^9 / h^4 g^10 / h^4 g^8 times D'
  of total degree 161 / 223 / 217, deg_g 122 / 167 / 163, 5473 / 10102 / 9581 terms, as in theorem.md. No regeneration
  was needed. New: `runs/D_manifest.json` (sha256 of each file, compressed and uncompressed; degrees; the certificates'
  hashes). The open end "Commit the three D_k" is closed.
- `rerun.sh` read files that no step creates. Fixed (nothing else changed): K57's `control/k57_point.py` reads M31's
  export `swarm/M31/runs/iia_L10.json` (3.8 MB, not in git). If it is missing, the script now regenerates it with
  `swarm/M41/mkexport.py iia` and checks sha256 589e1d85... K64's `control/build_plane.py 9` needs the git-ignored
  stage-9 export `swarm/X37/runs/iia_L9.raw.json`; if it is missing, X37's `generate.raw_export(9)` now writes it.
  `mkdir -p swarm/M57/work`: `verify_sing.py` and `control/res_xcheck.py` write there whatever W is.
- Test: a fresh `git worktree` of c850a50 plus these files, cores 16-19, default memory, run in parallel with M59's
  test. 24 min wall, exit 0. Every step after the certificate loop ran. For the Lemma C steps the committed D_k replaced
  the certificates (those scripts read only "D"). The stage-10 files at 2147483587 that k64_check needs came from
  `biv_cert.py --primes 2:3` (34 / 62 / 60 s). The elimination ran in the background from the start.
  - Lemma C (1 min): outputs equal `runs/exact_geom.txt`, `origin_exact.txt` (pair degasc/nat), `lemma_c_check2.txt`,
    `closure_check.txt` (three primes) and `res_xcheck.txt`, up to timings. `factor_modp.py`: D'_1 is irreducible of
    degree 161 mod 2147483647, 2147483629 and 1000003, which settles Error 2.
  - K57: the export was regenerated in 12 s, sha256 OK. AGREE at both points, equal to `control/k57_point_*.txt`.
  - K64: the stage-9 export was regenerated byte-identical to the workstation's copy (sha256 d39979c1...) and the plane
    cmp passed. D9 mod 2147483587 has bidegree (466, 349) with 41,598 terms (681 s). The elimination (Singular, 1456 s,
    0.49 GB) gives degree 336. Output equal to `control/k64_check.txt`. The stage-10 per-prime files, D9 and the
    eliminant are bit-identical to the lane's files in `work/`.
- Untested from git: the certificate loop, i.e. biv_cert/recon_biv over 64 / 80 / 90 primes, the flint and Singular
  identities, the faults and `manifest.py` (1.5-2 h). So the certificates' content hashes were not re-derived from a
  clean checkout. At the one prime run, the engine reproduced the lane's per-prime files exactly.
