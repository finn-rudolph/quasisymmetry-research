Last updated 2026-11-22 14:15 by M71 (Claude Opus 5.5)

# M71 notes

**Status (14:15): DONE (stop criterion met: items 1-5 done).** `result.md` (verdicts, table, graph proposal with the
two statements of the split), `theorem.md` (proofs), `rerun.sh` (all checks, ~2 min, ALL OK at 14:13). Optional
Props. 4-5 checks also done (`runs/props45.txt`). Nothing left for a successor except the suggestions in result.md
Sec. 8 (I-a pressure case, I-b Count, I-c engine for pjet2, I-d general points).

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

- 13:50 **(L13) text dump** `runs/L13_polys.txt` (sha256 d01b2f37ca44c992bc3e4bbe8fdcea33604523e55a1705539ed34b46901afa87,
  244 KB; reader `l13io.py`; writer `dump_L13.py`, log `runs/dump_L13.txt`: round trip exact for all five). symb_L13.py
  now reads the .txt by default (41 checks ALL OK; also ALL OK from M25's original pkl).
- 13:56 **Item 2 series checks** (`series_dict.py`, log `runs/series_dict_sym13.txt`, ALL OK, 18 checks):
  A1 M25 Sec. 2.2's V00, Om00 with gamma_3 from (b) = -2gk(a+i), 2ikg (algebra; realvars' images), control;
  A2 U := c_1 (u_c)'' = -ia'' + 2i lambda a' + (lambda^2 - lambda')(1 - ia) and U m = (1-ia) m'', m'/m = -ia'/(1-ia) - lambda
  (M27 (1.1)), jets symbolic; A3 Sec. 2.2's V00, Om00 with gamma_3 FREE = Cartesian F_x(G_y + iG_z), iW at c_1(0) = 1;
  B qexp's recipe (own implementation from M31 Sec. 1.1) -> chi -> geometric (c_1, a, u_c = m, W = 2kgb^6, strain s):
  exact rationals to x^10 (s to x^9), 3 seeds, axis-type and general point; SYMBOLIC in all 52 qexp variables
  (h0, g0, s0, a_2..a_13, s_1..s_13, nr/ni_2..13) to x^9 (s to x^8) = every jet a stage-10 export uses; negative
  controls (E0: -4ks -> -3ks; gamma_3: -5 -> -4) fail as they should. NXS = 14 (x^10): MemoryError at 3 GB.

- 14:01 **Fact E, per call** (`factE_calls.py`, log `runs/factE_calls.txt`, ALL OK, 31 s): qexp (sha256 8c026667,
  imported read-only; dumps into swarm/M71/runs/ then deleted) rerun for the 7 calls behind the exact facts (M62 v4
  table + CORE10): fresh dumps byte-identical to the certified files (d098f96d, e33a5917, 71df1c96, bccb797f, 0a93ee55,
  589e1d85; M43's point call has no stored file), pending [] at every stage, EVERY pivot candidate examined is exactly
  rational x g0^1 (rational x h0 on g0 = -16 h0; rational at numeric g0), no non-unit coefficient ever met, and each
  condition = rational x unit^e x (row after elimination), e in {-3..2}: only powers of the unit stripped. exact.
- 14:02 **Fact E in full, the two inputs** (`factE_symbol.py`, log `runs/factE_symbol.txt`, ALL OK, 21 checks):
  (S1) symbolic, general point, M71 engine: the stage-5, 6, 7 unknowns enter [T]_{w-4}, [D]_{w-4} linearly with
  d/dq = 2W0 (u0.grad)(B0.grad)^3 dchi/dq and 2W0 (u0.grad)((B0 x gradF0).grad)(B0.grad)^2 dchi/dq (W0 = 2k0g0,
  B0 = e_y, u0 = e_y - a0 e_z, gradF0 = 2k0 e_x); control (symbol/2) detected. (S2) rank of the T-part = number of real
  top unknowns at every stage 5..15, at a0 = 0, 3/7, -5/2. Proof for all w: holomorphic components triangular in m
  with diagonal (1/2) m(m-1)(m-2)(m-3) (hand, theorem.md).

## Dead ends

(none)

- 14:07-14:12 **write-up**: `theorem.md` (Lemma A, Lemma B, Lemma 3 + hand proof of (b), Prop. L13, Prop. N, Lemmas S,
  R, Prop. E); `result.md` (items 1-5, table, Sec. 5.1 graph proposal: split of 7a77245e into "the part Theorem 1 uses"
  (proved) and "the rest" (in outline); c288533e and 8da8c3b8 upgrade proposals).
- 14:11 **Props. 4-5 (optional)** (`props45.py`, `runs/props45.txt`, ALL OK, 18 checks): Prop. 4 (a) R1 = -2(2k^2 g s' -
  S1) with the displayed 48-term S1; Prop. 4 (b) identity; Prop. 5 (a)-(c) factorisations (CA irreducible, 911 terms;
  derivative factors as stated; M25's normalisation has one more power of k in (a), (c)). exact relative to (L13).
- 14:13 `rerun.sh`: every cited check reruns in 1 min 41 s, ALL OK (the --bad-dict control prints FAILED as required).

## Next steps

None in scope. Suggestions: result.md Sec. 8.
