Last updated 2026-11-22 13:46 by M71 (Claude Opus 5.5)

# M71 notes

**Status (13:46):** item 3 main identity DONE (exact symbolic, 41 checks, 0.2 s). Next: dump (L13) to .txt + sha256;
item 2 write-up and the qexp-parametrisation / (1.1) series checks; items 1, 4 (necessity, then Fact E in full: scope
change 22 Nov), 5 (verdict table, split of 7a77245e into two statements).

Scope (orchestrator, 22 Nov, after launch): Fact E in full IS in scope (after the necessity direction); 7a77245e will
be split, item 5 gives the two statements; M35 (pressure) stays out of scope.

## Results (file, evidence)

- 13:40 **stage6_real.pkl regenerated** by M71's copy `regen/t13_stage6_m71.py` (only change: output path
  `swarm/M71/runs/stage6_real.pkl`; imports M25's tower/realvars read-only): byte-identical to M25's,
  sha256 d49b230d6ac3eaa654414075da7bddd9ab287b4112da5fc56f07cab2cd6a2828. Log `regen/t13_stage6_m71.txt`
  (stripped: R1 g0^1; T11 k0^2 g0^4; D11 k0^3 g0^4; constants; no (1 + a0^2); each part irreducible). The pkl is
  git-ignored (*.pkl under swarm/): to be dumped to .txt.
- 13:45 **(L13) and Lemma 3, symbolic, second engine** (`m71eng.py` + `symb_L13.py`, log `runs/symb_L13.txt`, ALL OK,
  41 checks). exact (symbolic identities in Q[30 jets of stage <= 7], general point, k0, a0, g0 free, c_1(0) = 1).
  Parametrised BY the line jets: c_1 = exp(int lambda), c_3 = gamma_3 c_1^2/conj(c_1) with gamma_3 from Lemma 3 (b),
  c_5, c_7 free. Checked: chi harmonic; B_y - iB_z = c_1; k, h, g (W = 2kg b^6), a (aW = B_z N_y - B_y N_z) recomputed
  from the geometric definitions = inputs (so the parametrisation is a section; with its stage-triangular inverse it
  is onto {c_1(0)=1, k0 g0 != 0}); Lemma 3 (a) u_c c_1 = 1 - ia (series), V00 = -2g0k0(a0+i), W(0) = 2k0g0;
  (c) r, t at 0 and (E0) as series to x^3; pivots n = 1 (A = 120 i V00 = -i aT) and n = 3 (840 i V00), no conjugates;
  T_{1,0}, [x]T_{1,0} affine in c_5(0), c_5'(0) with the block-triangular structure; R1 (Re E1 = 0, Im E1 = -g0 R1);
  (Delta T)_{1,0}, (Delta D)_{1,0} free of stage-7 jets; after c_5(0) = N0/A, c_5'(0) = N1/A^2 fraction-free:
  Re, Im of aT^3 conj(aT) i (Delta T)_{1,0} = -(240^4/2) k0^2 g0^4 T11_re, T11_im and
  Re, Im of aT^3 conj(aT) (Delta D)_{1,0} = 240^4 k0^3 g0^4 D11_re, D11_im, identically. Negative controls: one
  stored coefficient + 1 in each of R1, T11re/im, D11re/im: detected; `--bad-dict` (-5k^2 -> -4k^2 in gamma_3):
  every a-dependent identity FAILS (`runs/symb_L13_baddict.txt`).
- Finding (13:44): the MINIMAL fraction-free multiplier is A^2 conj(A) (monomials of (Delta T)_{1,0}, (Delta D)_{1,0} in
  (c5, conj c5, c5'): 1, c5, conj c5, c5', c5 conj c5); M25's elim5 uses the per-variable degree bound
  aT^(d0+2d1) conj(aT)^(e0+2e1) = aT^3 conj(aT), one extra complex factor aT = 240 g k (a + i). So the stored
  T11, D11 are Re, Im of (a + i) x (minimal numerator) up to real factors. Harmless for real a (a + i != 0); for
  complex parameters a = -i would be spurious. Lemma F and Theorem 1 use real a only.

## Dead ends

(none)

## Next steps

1. Dump the five stored polynomials to `runs/L13_polys.txt` (+ sha256), and make symb_L13 able to read the .txt.
2. Item 2: write Lemma 3 (b) hand proof (3-jet at a point; done on paper: G_y = -a0 g0, G_z = -g0 at c_1(0) = 1);
   qexp's (a, m, s) parametrisation and U = (1 - ia) m''/m as x-series identities.
3. Item 4 (Fact E), item 5, result.md.
