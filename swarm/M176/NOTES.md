STATUS 18:26 | FOR K2: germ forms needed (see K4_sheet.md 2.2-2.3: IsGerm, PlaceLeaf (PlaceCurve = its case kappa=C), G1 = CurvePoleCells cell (ii) for germs over alg. closed K, G2 = 2x0^2=h_F or germ CurveNoPoleII) | now: self-review, wrap-up | since last: K4_sheet.md (10 statements, corrected node list: add e7997b82, d5aef20e not needed, 5dc10038 weak form), result.md; second engines: Kovalevskaya (Fractions), Lemma I in jet form at true jets (41/24 C0 - 1/12 R1[-3] - 5 Da0 + 41/12 E[-1] = 2x0^2-hF) | next: final sync

# M176 notes

## Done
- 17:58-18:08 read brief, NPN §5, M152 lemma, X75 REVIEW addendum, M154 §1-2.4 and REVIEW v1,4-6, X84 slope_projection,
  M137 a_proof, X75 arclength, alt2 l.1-31, M174 Places.lean, CurveNoPoleII, PlaceCurve, CurvePoleCells.
- Route found for [b400eeac] in place form (to be written in `b400eeac_place.md`):
  1. Lemma T: at a place extending the generic t-adic valuation of C(t,x) with nu(Dx) > nu(ell), nu(ell)<0, D has exact
     shift k = nu(ell), dbar = 0, phi = -lc(ell)/nu(t) != 0 (only M152 Lemma 0 (a),(b) and existence of a shift).
  2. Lemma L (formal leaf): at a transversal place, v = D/Dz has v(O) in O, v z = 1; Psi(f) = sum_j res(v^j f) tau^j/j!
     is an order-preserving differential embedding (F', D) -> (kappa((tau)), V d/dtau), V = Psi(Dz), Psi f = res f mod tau.
  3. germ over K = alg. closure of kappa: M137 family B (d>0) => type (ii); arclength (no last paragraph) => canonical
     chart; alt2 l.27-31 / brief check => 2 x0^2 = h_F with x0 = X transcendental: contradiction.
- 18:05-18:18 wrote `b400eeac_place.md` (Theorem B_N with full proof; Theorem B general). Computation
  `scripts/chart_kovalevskaya.py` -> `.txt` (sha256 9658183055d4f87f…127934): chart field rescaled by (R2) weights at the
  type-(ii) balance (-1/4,1/2,1/2,0,-1,-1,0) has Kovalevskaya char. poly (l+1)(l-1)^3(l-2)(l-3)(l-4), constant-free.
  Brief's type_ii_check rerun identical (`scripts/type_ii_check_rerun.txt`, sha256 8e15abf5…bd15d).
- [0d12eb98] reading checked: X78 l.39-68 (sub-square-root, Taylor flow, Fuchs/continuation) off (N)'s route; (N) uses
  l.7-37 only (+ l.70's pointer to [a5f03b8f]); X83 wall.md takes "x, l bounded, Z unit" from 5(b) and is used at moving
  centre only. Confirmed.
- 18:18-18:26 `K4_sheet.md` and `result.md` written. Second engines: `scripts/kovalevskaya_fraction.py` (same matrix,
  same char. poly, 3 random constant draws); `scripts/type_ii_jetform.py` (jet form, true jets, own series class;
  N=4 and N=6 identical): R1[-4] = -60 v1 and 41/24 C[0] - 1/12 R1[-3] - 5 Da[0] + 41/12 E[-1] = 2 x0^2 - hF at v1=0.
- Dead end avoided: a direct derivation of cell (ii) for germs (M152 OQ1) would need a fan of ~160 cells (M158); not
  attempted in this lane, the transfer of M137/M158 is argued instead (all their decisions are exact over Q; grep found
  no float/numpy/mpmath in M137 or M158 fan code).

## Next (if continued)
- Referee for b400eeac_place.md (Lemma T, L line by line; transfer of cell (ii); rerun scripts; 3rd engine for the
  Kovalevskaya matrix from load.sing).
- K2 follow-up: IsGerm, PlaceLeaf, G1, G2 statements.
