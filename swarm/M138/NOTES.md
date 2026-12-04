STATUS 22:20 | ENDED (user's decision) | since last: PLANESEQ D_P=41 (gap 5 over lines), so the dense route is NO-GO; WSCAN: no weighting fits at gap 0; HLINE57/23 L_H=30; HAFFW no answer at 184 GB; HPROBESEQ 31528139 still running, late referee; CERTH not built (decision) | next: none; result.md final

# M138 notes

Start 12:41 on 3 Dec 2026; limit 16:41 (cluster pauses do not count).

## Tools (all tested on the workstation, cores 4-7, 2 GB)
- `probe.py`: X69's probe_core.py (dense probe, dixon_abcd.c probe mode) + `--work`, `--json` (K_D basis), `--lin`
  (membership of products of linear forms L_i in K_D: restrictions of h0^a g0^b s0^c kappa^m), gcd/factors of K_D.
  Tested: line (3,5,7) D 36 parity 0: K_36 = the ten t^(36-2j) k^(2j) (27 s, 4 threads); a toy core (t u (3t+u) found).
- `elim.py`: brief/elim_probe.py with `-l 2` and `--expect` (input sha256 prefix).
- `corehash.py` (content hash of a core pickle), `gradings.py` (all Z/2 gradings), `kparity.py` (kappa-evenness),
  `sizes_even.py` (exact sizes of the kappa-even block), `strict.py` (strict transform on a line: divide each
  generator by t^e), `affline.py` (affine elimination on an affine line; over 2 GB here), `scale_scan.py`.
- `cluster/gen.sh`, `cluster/job.sh`, `cluster/README.md`: the requests. Inputs' sha256 pinned (README).

## Cluster jobs (submitted 13:00 from the pinned worktree ../mhd_m138 at cfe1ac0; HLPROBE later)
PLANE36 31490094, HLINE57 31490095, HLINE23 31490096, AFFW 31490097, PLANE37 31490098 (runs both blocks: submitted
before the even-only change), HAFFW 31490099, PLANEELIM 31490106, HELIM 31490107; HLPROBE (registered 13:27).

## Findings so far (mod 65521, internally checked)
1. **Every kappa-homogenised generator of every core is even in kappa** (`kparity.py`: core_all, plane, line, h0
   core). So kappa enters as kappa^2 (weight 2), J is generated in K[params, kappa^2], and the kappa-odd block at D
   is kappa times the even block at D - 1. Seen in the probes: (D, odd) has the columns and dim I_D of (D-1, even)
   (X69's line D 36 odd = D 35 even: 15348 columns, 7922; our h0-line runs). A probe needs the even block only; a
   certificate lives in the even block. The even block is the larger one: universal D 36 even block 760,872 columns,
   558,806 rows (r x c x 4 B = 1.58 TB before the triangular part; X69 REVIEW's 1.37 TB is after it);
   `sizes_even.py`, output in `runs/sizes_even.txt`.
2. Z/2 gradings: exactly two on every core (kappa; s1v, ni*, params). Their sum is the weighted degree mod 2: no
   further split.
3. **J_line = (t^18)_{>=36}**: the line ideal x^18 (x^2, k^2)^9 is exactly the degree >= 36 part of its saturation
   (t^18) (with kappa^2 of weight 2: x^18 times all monomials of weighted degree >= 18). Image multiplicity 18 at
   the origin, satiety 36.
4. **Every generator of the three-parameter core lies in m^e_j, m = (h0, g0, s0), e_j = 1..7, with no monomial
   factor**: all unknowns lie over the parameter origin (the whole unknown space is in V(I) at h0 = g0 = s0 = 0).
   Top AND bottom weighted-degree terms of every generator are pure parameter terms (`runs/gen_structure.txt`). This is
   the source of the multiplicity 18 on lines through the origin. The h0 = 0 core is different: 36 of 70 generators
   have parameter-free terms.
5. Strict transform on the line (3,5,7) (divide g_j by t^e_j, valid on t != 0): pure degree 31 (three forms at 31,
   seven monomials t^(14+2i) k^(18-2i) at 32), image multiplicity 14; msolve 2.3 s / 0.17 GB against 59 s / 1.51 GB.
   Scaling s1v -> t s1v as well: pure degree 37 (worse with fixed weights). Not a universal presentation (m^e has no
   monomial factor), so a side observation only.
6. **The line g0 = 0 of the plane (direction (1,0,-6)) has J = 0** (strict transform, 26 s, 1.46 GB): the brief
   writer's open item. So every pure form on the plane is divisible by h0 g0 s0 (as linear forms in t, u),
   consistent with the certificate shape h0^a g0^b s0^c kappa^m.
7. **(H) lower bound: on the h0 = 0 core's line (g0,s0) = x(5,7), K_D = 0 for D <= 26** (both blocks; dense probe,
   `runs/h0line57_probe_D18_26.txt`). So L_H >= 27 there. D 27 even block needs 1.79 GB (not run here).
8. Size thresholds (`sizes_even.py`): the universal even block fits a 1.5 TB node at D = 36 only (r x c 1.58 TB
   before triangular removal; 2.46 TB at 37). The h0 = 0 core's even block: min(r,c) x c x 4 B = 875 GB at D 34,
   1.37 TB at 35, 2.12 TB at 36: (H) fits only if D_H <= 35 (35 marginal).

9. **PLANE37 (31490098, mod 65521, one prime, exact linear algebra mod p): K_37 = 0 in both kappa-blocks** of the
   generic plane (even: 172,358 rows, 142,409 columns, dim I_D 57,677; odd: 135,374 x 122,414, dim 45,368; 28 min,
   77 GB; `rounds/R15/cluster_out/M138_PLANE37/`). Its odd block is exactly kappa times PLANE36's even block at 36
   (same 122,414 columns, 135,374 rows, 361 targets), so K_36 = 0 directly; and t^(37-D) K_D lies in K_37 for D <= 37.
   **Hence D_P >= 38 (gap >= 2 from the line degree 36), the universal degree is >= 38, and the dense route is a
   no-go**: the universal even block at 38 has 1,068,424 columns and 949,005 rows (3.8 TB at 32 bits for the probe as
   built; 2.5 TB already at 37). PLANE36 is redundant (cancel asked), PLANESEQ (D = 38, 39, ..) measures the gap.
10. **Rank is far below the matrix size at these degrees**: plane D 37 even block: dim I_D = 57,677 = 40 % of the
   columns, 33 % of the rows; dense rank 39,927 in a 154,608 x 124,659 dense block (26 % / 32 %). Line D 36: 54 % of
   the columns. A certificate's LU is (rank - triangular)^2; a rank-aware probe would store rank x columns. If the
   universal's ratio at 38 is like the plane's (heuristic), its certificate LU is about 0.6-1.3 TB (8 B) and a
   rank-aware probe about 1.2 TB: D = 38 would be marginal, D >= 40 (1.48 M columns) out of reach.
11. **M120 referee's idea (M112's presentation of (i), raw_i_m6.json, 24 variables) priced** (`price_m112.py`,
   `runs/price_m112.txt`; luprobe --sizes at D 18 exact: 203,708 rows x 429,760 columns per parity, 96,749
   triangular): universal per parity at D 20 (its line degree at stage 15): 1.12 M columns, 0.65 M rows; at 21: 1.76 M
   x 1.13 M; at 22: 2.76 M x 1.93 M. Sizes grow about 1.6x per degree (M60's core: 1.18x). So at gap 0 it is about
   M60's universal at 37-38; at gap >= 1 it is far worse. Its generic plane already needs 0.44 TB (D 20) and 1.16 TB
   (D 21) for a dense probe. Not a cheaper route for the dense method.

12. **AFFW (31490097): D_W = 37** on the plane's generic affine line (msolve elimination; 21 elements at 37, one at
   38, one at 40; 50 s, 3 GB). D_W <= D_P, so D_P >= 37 by a second engine: the no-go does not rest on the probe alone.
   PLANE36 (31490094) completed before the cancel: K_36 = 0 both blocks (even: dim I_D 45,368 = PLANE37's odd block).
13. **HLPROBE (31491651): h0 = 0 core, line x(5,7): line degree 30**; K_30 = t^14 k^6 (t^2, k^2)^5 (six monomials
   t^14 k^16 .. t^24 k^6; no t^26 k^4, t^28 k^2, t^30). D_H >= 30. (H) is measurable: HPROBESEQ (whole h0 core, even
   block, D = 30..33 on a 1 TB node) asked at 14:30; job.sh writes pivot columns for maccert from 9677a60 on.
14. **The exact h0 = 0 core exists with core60's twelve pivots** (`core60q.py`: core60 in fmpq_mpoly; 20 s, < 1 GB):
   70 integer polynomials, max 69-bit coefficients, 267,716 terms; equal to the mod-p core mod 65521 up to
   per-polynomial scalars (`runs/core_h0_exact.txt`, content sha256 7d0eb02c..). `maccert_core.py` runs M120's
   maccert on it (toy-tested: certificates verified at degrees 3, 4). So a "go" on (H) goes straight to a certificate
   job (README "CERTH"). Missing for an exact proof then: an independent checker of core-based certificates
   (certcheck.py reads raw JSON only) and a referee's look at the exact core's derivation.

## Dead ends
- Affine elimination (no kappa) on an affine line of the plane: over 2 GB (with and without Kummer weights).
- `--elim-drl 2`: worse than 0 on the line.
- A third Z/2 grading: none.

## RESUME HERE (first pause 13:18-13:50; resumed 13:50 with 3 h 23; paused again 14:00; time used about 47 min)

Waiting for: PLANE36 31490094, HLINE57 31490095, HLINE23 31490096, AFFW 31490097, PLANE37 31490098, HAFFW 31490099,
PLANEELIM 31490106, HELIM 31490107, HLPROBE 31491651, WSCAN (registered 13:16). Logs: `rounds/R15/cluster_out/M138_*`.
How to read each: `cluster/README.md`. What each answer changes:
- PLANE36 even block K_36 = 0: D_P >= 37, (P) no-go (universal even block at 37: 0.90 M columns, 2.46 TB r x c).
  Then PLANE37 measures the gap (and AFFW's D_W is a second engine). K_36 != 0: D_P = 36; read the gcd (expect
  h0 g0 s0 to divide), the products line; the universal probe at 36 (even block 0.76 M columns, 0.56 M rows) is
  the remaining test.
- HLINE57/23, HLPROBE: L_H. L_H >= 36: (H) no-go. L_H <= 35: (H) open; HELIM or a dense probe of the h0 core at
  L_H (even block sizes in `runs/sizes_even.txt`) next.
- WSCAN: does any weighting make the universal even block at its line degree much smaller than the Kummer one?
Then write `result.md` (go/no-go with the numbers; structure: findings 1-8 above; the gap if measured).

Second pause (14:00). Cancel asked: PLANE36, PLANEELIM, HELIM. Running/pending: HLINE57, HLINE23, HAFFW, WSCAN, AFFW,
HLPROBE, PLANESEQ (asked 13:55). On resume: read what ended; if HLINE gives L_H, decide HLPROBE (second engine) and
whether (H) can be priced at L_H (even-block sizes in `runs/sizes_even.txt`; rank caveat of finding 10). Then
result.md: (P) no-go by measurement (finding 9), (H) bound, structure (findings 1-8, 10), M112 pricing (11).

Third pause (14:52). Waiting: HPROBESEQ (asked 14:30, decides (H)), HLINE57, HLINE23, HAFFW, WSCAN, PLANESEQ.
- HPROBESEQ: D_H <= 33 with a pure monomial g0^a s0^b k^m in K_D: (H) go; ask CERTH (README). D_H with only
  non-monomial forms: read the gcd/factors. Stopped at 34: D_H >= 34, (H) beyond the probe as built.
- Then complete result.md (draft written: R1-R8, structure, failures).

## ENDED 22:20, 3 Dec (the user's decision)
The RESUME HERE sections above are void. result.md is final: dense route NO-GO (D_P = 41). HPROBESEQ (31528139) goes to a late referee; CERTH is not built.
