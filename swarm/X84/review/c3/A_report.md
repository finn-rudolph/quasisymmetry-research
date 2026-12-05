Fork A (intermediate affine pair, p = 1) summary, as returned to the referee:

Reruns: 32 lane certificates IDENTICAL (A_rerun_log.txt; e.g. critical_refine 780 s, critical_graph 238 s,
half_rates 215 s, half_rate_curve 122 s, others 1-71 s). Not rerun: _lane transcripts of critical_equal
project/deep/double and half_rate_curve_lane. Singular std over Q on the lane's generator lists: refine (10 gens, vars
b,hF,lGG,omG,r) {1} (974 s wall incl. lane sympy), second factor (22 gens, lex eta,chi,r) {1} 19 s, half (5 gens,
vars b,hF,hFF,lGG,mFGG,omG,r) {1} 23 s. A_gb_singular first wrapper buggy (strings), superseded.
Own chart A_own.py on eng.py rows (own field substitution, pivots, (n,z) solve, renormalisation).
V1 free affine vanishing + determinant: ACCEPTED (on 16UV = U+V-F0). det_own = det_lane / r at 8 rates (1/r =
  d n_lane/dU = 16V - 1, normal choice); six rows vanish through q^4 at m = 1/3 general profile. Lane's Free chart drops
  h<0 table terms (C3 F, H32 F, H30 K0, H40) (A_hneg.py); own chart keeps them, same results.
V2 0<m<1/2, F0=0 ordinary r: ACCEPTED. AT coefficients of six rows = lane at 8 rates, m=1/3 general profile
  (profile-free, F-free); T^2 parts equal at r = 2, -3; own gcd (r+1)^3 both alternatives (A_gcd_lower.txt).
V3 1/2<m<1, F0=0: ACCEPTED. Cubic forms = lane at 5 rates (m=2/3, o=4, K0=0); own elimination gives the quartic and
  chi; transverse columns at m=3/4, r=2 equal after a chart shift sigma = -8(15c - 48d - 8 hF omG) (own fixes d's rate);
  AT entries at order 7 ratio 1 (order-6 run truncated, superseded); critical_transverse asserts dependence on
  profiles only through eta, chi. Rank argument at rational positions correct.
V4 m=1/2 F0=0 (sextic): ACCEPTED. Full physical weight-4 field of the lane = own at r = 2, -3 (all 12 rows, leading
  and next degree after sigma shift; 345 s, 323 s).
V5 r^2+4r+1: ACCEPTED. H_T, M_AT (8 rates), M_TT (2), radial A^2/T coefficients (T2 = -68 r^2/(3(r+1)^4)) equal;
  H30 A^3/T part = -(4/3)K0 sign included. Valuation logic checked. Not recomputed: augmented determinant and the
  denominator 192UV - 16(U+V) + 1 (lane only, both raw generators).
V6 F0 != 0 finiteness of rate pairs: accepted in outline (reruns identical, logic checked; no second engine for R or
  P; suggested check at (r,h) = (2,3): o = 68363/14492, R = -266500693257120/13126129).
V7 r = 1, F0 = 0: (i) bounded chart (o=4, K0=0, m >= 1/2): accepted in outline; (ii) unbounded simple roots:
  accepted in outline; (iii) double direction: CLAIM (identification, not exclusion); (iv) exact static base
  c' = 1/8 + kc, d' = 1/8 - kd: ACCEPTED (own check, all 13 eng rows zero, control 1/7 nonzero; A_base.txt).
  Missing: second engine for 3585/3525, Gamma, -64 X Z^2/3 (about 1 h).
Errors: none that change a statement.
Open loci at the node (h_F != 0):
 1. r = 1, F0 = 0, 0 < m < 1/2, any o, K0: not treated (determinant double zero). Weighted blow-up in (r-1, z, A, T)
    at one sample m; 2-3 h.
 2. r = 1, F0 = 0, 1/2 <= m < 2/3, K0 != 0 (o = 4): radial Laurent term survives; redo equal-rate charts with
    S = (4/3) K0 A^3/T as an extra column; 1-2 h.
 3. r = 1, F0 = 0, K0 = 0, m >= 1/2: the double direction near the exact exponential base (nonconstant rates
    r = 1 + 16kc): linearise all 13 rows about the family, first centre coefficient (Melnikov-type); 2-3 h, hardest.
 4. F0 != 0 ordinary chart: transverse layer at the finitely many rate pairs on P(13,13) and Phi; three-column
    rank at random F_p points, then the rank-drop points exactly; 3-5 h.
 5. F0 != 0, U = 0 or V = 0: stationary-affine chart; 1-2 h each.
 6. F0 != 0, normal factors 3hr-h-r-1, 4hr+h+r: augmented three-normal charts as at S2; 1-2 h each.
 Total 12-20 h; best first lane: 2, 5, 6 (+ 1 at one valuation); 3 and 4 need new ideas or heavy elimination.
