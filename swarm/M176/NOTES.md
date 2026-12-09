STATUS 18:08 | FOR K2: the place form of [b400eeac] needs the type-(ii) curve statements in GERM form: a C-algebra map psi: ChartRing -> LaurentSeries K (K any alg. closed field containing C, e.g. the closure of a residue field) with psi(J k) = 0, psi(D f) = V * derivative(psi f), V != 0, ord psi(t) > 0; from x bounded and ell unbounded conclude (a) the (ii) cell (2 ord ell + ord t = 0, ord(t ell^2 + 1) > 0, c - d bounded) and (b) 2 x0^2 = h_F (x0 = constant coeff of psi x), all h_F, delta != 0. Curve form = germ form + PlaceCurve. | now: writing the restated [b400eeac] with proof | next: 5(b3) check, K4 sheet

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
