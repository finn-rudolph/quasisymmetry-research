Last updated 2026-11-24 15:31 by M85 (Claude Fable 5.2)

# M85 notes (memory of the lane; read with MISSION.md)

**Status (2026-11-24 14:57): the lane has stopped (context nearly used up; `result.md` is written). Four cluster requests are
still answering: CERTP, RADP, FRECON (nr2wt), FRECON2, FRECON3 (utT). `result.md` Sec. 6 says how to put the answers in; CERTP and
RADP decide item 3 for cut and cvt. Nothing is refereed.**

## The result so far, in one paragraph

M83 used Corollary T one arc at a time and paid with exceptional residue classes. Taken with t as a ring variable
(the *family form*, `theorem.md` Sec. 1), (T2) becomes: p is a nonzerodivisor on Z_(p)[t][x]/J_k. One Groebner
basis over Q with rational numbers as coefficients proves it at every t0 at once, so the (T2) classes disappear.
The only classes left come from (T1): the roots of the certificate polynomial D(t), and those go away when the
corner units take theta = the product of their boundary variables (D = 1 for the r-corner at two primes; the u- and
v-corner and Z2 are on the cluster). For the two units with finitely many boundary points (Bs, Bn) no basis in
Q[x, t] is needed: Singular's basis over Q(t) takes seconds, and Lemma E (`theorem.md` Sec. 3) turns it into
(T2) at every boundary point where the family is etale modulo p. The class t = 3 mod v needs no blow-up of the
base; it is as hard as a generic class. What is still open for it is listed under RESUME HERE.

## RESUME HERE

Read `result.md` (Sec. 0, the table of Sec. 2, Sec. 6) and `theorem.md` (Sec. 1 family form, Sec. 3 Lemma E, Sec. 4
Lemma R). Then, with the cluster answers (`swarm/sw jobs M85`; logs in `rounds/R10/cluster_out/M85_*/`):
- **CERTP** (utP, vtP at two primes, Z2P): "D of degree 0" or a D without the root 3 is what item 3 needs. rtP is in
  (D = 1 at both primes).
- **RADP** (utP, vtP, rtP; (R1) of Lemma R): "over t0 = 3: ... : 1" for utP and vtP closes cut and cvt at t = 3
  together with CERTP; "... : 0" is the obstruction of item 3; "no answer" is unfinished (then write the lighter
  test named in `result.md` Sec. 6).
- **FRECON** nr2wt, **FRECON2** nr3wt, a2vwt, Z2 and **FRECON3** utT (cut needs it for (R2) of Lemma R): the success line is "FRECON <unit> k=<k>: (T2) in family form
  HOLDS at 65521 and 65519"; "RECONSTRUCTION FAILED" means more primes (150 in the same scratch).
- Fill the status column of the table in `result.md` Sec. 2 and the first bullet on item 3 in its Sec. 0.
Cancelled at my request: FRECON rtP was not rerun (heights), FRECON utP, vtP, the hprof jobs; M83's RECON400 and
Z2U block-order jobs.

## Local runs

None is running. The last one, `work/queue_corners.sh`, ended at 15:30: vtT verified; utT reconstructed, its Singular
verification ran into the 3000 s limit (unfinished; cluster request FRECON3).

## What was done (chronological; times from the logs)

- 11:57 a3vwt, k = 1: full block-order basis (78 elements, t a variable) from M83's 28 pickles, 122-bit
  coefficients, validated at 65521, 65519, 1000003; Singular over Q: G1 1/1, G2 0 of 25 (3 s); (G'3) by Singular
  alone at both primes. `runs/frecon_a3vwt_k1.txt`. Tool `work/frecon.py`.
- 12:09 `runs/thick_t3.txt`, `runs/thick_roots.txt`, `runs/thick_Z2.txt` (`work/thick.py`: thickenings t = t0 + s,
  s^m = 0): with theta = T the corners of u~ and v~ have T in the ideal in the fibre over 3 and not for m >= 2; with
  theta = T U (T W, T Z) the product lies in it for m <= 4 at 3, 6, 27/5 and at 19300. Z2 at a root of
  42t^2 - 108t - 5: T, T U, T Y fail; T U Y passes.
- 12:21 Diagnosis of the failed Q(t) reconstructions of Bn, Bs (orchestrator's question): `runs/diag_recon_Bn.txt`,
  `runs/diag_recon_Bs.txt`. The families are one object at all 31 primes. Twenty of Bn's 21 minimal elements are
  block-order elements with t a variable whose tails have t-degree 143 (polynomial representatives modulo the big
  polynomials in t); their reconstructed terms stay flat at 1-30 of about 2870 from 4 to 28 primes. One element
  (leading coefficient of degree 131) has ordinary heights. More primes do not help. The right object over Q(t) is
  the reduced basis, which Singular computes directly from the exact rows: Bs in 6 s (`runs/qt_std_Bs.txt`, 15
  elements, vdim 20, coefficients of degree <= 101 in t); Bn gave no answer in 600 s (unfinished; not needed).
- 12:28 Bn in degrevlex with t a variable: 424 elements, 279044 terms, 7 % of a sample reconstructed at 59 primes
  (`runs/hprofile_Bn_drl.txt`): out of reach as a basis in Q[x, t]; replaced by Lemma E.
- 12:32 `runs/jump_65521.txt` (`work/jump.py`; the log's "dim" is the fibre dimension minus 1, see its note):
  t0 = 3 is a jump of J_1 in the family mod p for a3vwt, utT, vtT, utP, vtP (fibre dimension 2 instead of 1), not for
  rtT, Bs, Bn. (T2f) of a3vwt holds all the same.
- 12:36 Told the orchestrator which old-style jobs to cancel (RECON400 Bs, qtT; Z2U fams, recon, t1fam) and to keep
  (RECON72 utT, T1HIGH nr2wt t1fam, QTT cert).
- 12:44 crt with theta = T Z: D = 1 locally (`runs/cert_rtP_k1_65521.txt`); the cluster repeated it at 65521
  (30365376) and 65519 (30365380).
- 12:47 rtT (theta = T): (T2f) verified with 72 primes, 529 bits, Singular 54 s (`runs/frecon_rtT_k1.txt`).
- 12:37 a2vwt k = 4 and nr3wt k = 5: full block bases reconstruct from 28 primes (`runs/fstruct_block.txt`). The
  Singular verification of nr3wt did not finish in an hour and was stopped at 13:39 (unfinished; the limit for local
  runs became one hour at 13:10); a2vwt was stopped right after its start. Both are in FRECON2.
- 13:20 Lemma E written (`theorem.md` Sec. 3). 13:41 Bs: `runs/etale_ms_Bs.txt` (`work/etale_ms.py`): G over Q(t)
  is a Groebner basis and contains J_1 (Singular, 6 s); (G1), (G2a) at both primes; at t0 = 3 the fibre has 18
  simple points, all on sheets (18/18/18); the same at 6, 27/5 (19/19/19) and at every F_p-rational root of the
  leading coefficients of G (14 at 65521). Not tested: the roots of the seven factors of degree 2, 2, 2, 6, 6, 9, 11.
  The residue called -98/129 is special at 65521 (19 points) and not at 65519 (20): it is not a rational number of
  characteristic 0, only the name of a residue.
- 13:42 Bn: its boundary points with mp != 0 lie in Bs; those with mp = 0 exist only over the roots of a polynomial
  e(t) of degree 12 (65521: the residue 2163 = "270/91" and a factor of degree 11; `runs/bn_mp0.txt`, msolve, and
  Singular at t0 = 3, 6, 27/5, 12345: unit ideal). So Bn is void over t0 = 3.
- 13:47 Z2: its triple corner point (U, Y, R, V) = (0, 0, 0, -2/(3t)) is a zero of J_1 over Q(t) (exact,
  `runs/z2_corner.txt`), but the Jacobian there has rank 3 (2 at t0 = 3), not 4: it is not an isolated simple point
  of the boundary, so Lemma E does not apply and Z2 needs the Groebner basis (FRECON2).
- 13:56 vtT (theta = T): (T2f) verified, 223 elements, 28 primes, 391 bits (`runs/frecon_vtT_k1.txt`). 14:43 utT:
  172 elements, 72 primes, 634 bits, reconstruction without failures (`runs/frecon_utT_k1.txt`; its verification:
  `result.md` Sec. 2, note).
- 13:57 `runs/cert_65519.txt`: M83's cheap certificates at 65519: a2vwt (localised), a3vwt, Bn: D = 1; crt with
  theta = T: D of degree 8 with the roots 6, 27/5 (double), two residues and a cubic; 3 is not a root.
- 13:53 `runs/jump2_65521.txt`, `runs/jump2_65519.txt`: the table of `result.md` Sec. 3 (which values change the
  boundary families, at two primes).
- 14:20 The cluster's FRECON rtP failed at 72 primes (94 % of 552503 terms). The product-theta ideals contain the
  e-divisor's curve; no more primes. Lemma R written (`theorem.md` Sec. 4), `work/radp.py`, request RADP (14:29).
  Locally the radical of rtP mod p gave no answer in 165 s (unfinished).
- 14:25 `runs/satfib2_Bs.txt`: Bs at residues of degree > 1: stopped after 21 min in Singular (unfinished).
- M83's cluster results received in this session: RECON400 Bn failed (diagnosed above); QTT cert 30349464: D of
  degree 18 for the q~ corner with theta = T, with 3 among its roots (cqt is a fallback and is not used); RECON72 utT
  30350455 and T1HIGH 30349424 had not answered when this was written.

## Mistakes of mine, corrected

- Script headers carried times I had typed; all headers in `work/` and `cluster/job.sh` were reset from `date` at
  13:51.
- The first form of the second-engine check for (G'3) (Singular std with the block order mod p) ran 20 min without
  an answer; replaced by three cheap Singular checks (`work/frecon.py`).
- `work/etale_unit.py` (Singular alone, with cleardenom and a standard basis over F_p(t)) was too slow and is
  superseded by `work/etale_ms.py`; it is kept, its log `runs/etale_Bs.txt` is an unfinished run.
- One wait loop used `pgrep -f` on a string of its own command line and ran into its timeout (no harm).
