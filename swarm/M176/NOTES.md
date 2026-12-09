STATUS 18:18 | FOR K2: the place form of [b400eeac] needs the type-(ii) curve statements in GERM form: a C-algebra map psi: ChartRing -> LaurentSeries K (K alg. closed, e.g. closure of a residue field) with psi(J k)=0, psi(D f)=V*derivative(psi f), V!=0, ord psi(t)>0; needed: cell (ii) of CurvePoleCells for germs (x bounded, ell unbounded => 2ord ell+ord t=0, t ell^2 -> -1, c-d bounded). PlaceCurve is the case kappa=C of the new PlaceLeaf (Lemma L). | now: K4 statement sheet | since last: [b400eeac] restated + proved in place form (b400eeac_place.md): Lemma T, formal leaf Lemma L, chart arclength Lemma A (exact, spectrum -1,1,1,1,2,3,4), 2X^2=h_F | next: sheet, 0d12eb98 reading, result.md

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
