# Levels 3 and 4 as polynomials (for checking only)

Exact polynomials over Q(i), produced by one exact near-axis engine and confirmed term by term by an independent
derivation; all of them vanish identically on exact helically symmetric vacuum fields. Use them to check your own
formulas, not as a method. `ring.py` loads them into sympy (`python ring.py` runs a self-check in seconds).

**Conventions.** |B| = 1 on the axis. s is arclength, (T, e1, e2) a positively oriented parallel (Bishop) frame,
x = gamma(s) + y1 e1 + y2 e2, zeta = y1 + i y2. A normal vector v = v1 e1 + v2 e2 is written v1 + i v2. Then
K = k (the curvature vector T'), g = Dk with D = nabla + M as in the brief, and M v = 2 Q conj(v), where
chi = s + chi_2 + chi_3 + ..., chi_n homogeneous of degree n in zeta, harmonic part of chi_n =
(c_n conj(zeta)^n + conj(c_n) zeta^n)/2, Q = c_2 (so chi_2 = (Q conj(zeta)^2 + conj(Q) zeta^2)/2), C = c_3, O = c_4.

**Variables.** K0 = K, Kb0 = conj(K), g0 = g, gb0 = conj(g), u0 = 1/K, ub0 = 1/conj(K), Qj = d^jQ/ds^j,
Qbj = its conjugate, I = i. Derivation along the axis (level 2): K' = g - 2 conj(K) Q, g' = hF K - 2 conj(g) Q.
Constants: hF, hFF, hFFF (derivatives of h in F at (1,0)); omF, omG (first derivatives of log w); lFF, lFG, lGG
(second derivatives of log w). The other derivatives of h follow from (D):
h_G = 0, h_FG = hF omG, h_GG = omF, h_FFG = hFF omG + 2 hF lFG, h_FGG = lFF + h_FG omG + hF lGG,
h_GGG = 2 lFG + h_GG omG.

**Files.** Subscripts are degrees in zeta, conj(zeta) of the Taylor parts along the axis.
- `w0.txt`: W on the axis, 2i(K conj(g) - conj(K) g) = 4 Im(conj(K) g).
- `c.txt`: conj(K)^2 C (the sextupole, from the conj(zeta) coefficient of (W - w(F,G))_1 = 0).
- `C3.txt`: level 3. After C is eliminated, (H - h(F,G))_2 = C3 (zeta^2/(2K^2) + zeta conj(zeta)/|K|^2 +
  conj(zeta)^2/(2 conj(K)^2)); C3 is real; level 3 <=> C3 = 0.
- `O.txt`: the octupole O (from the conj(zeta)^2 coefficient of (W - w(F,G))_2 = 0, coefficient -24 i conj(K)^2).
- `w11.txt`: the zeta conj(zeta) coefficient of (W - w(F,G))_2.
- `e03.txt`, `e12.txt`: the conj(zeta)^3 and zeta conj(zeta)^2 coefficients of (H - h(F,G))_3, with C and O eliminated.

Levels <= 4 hold iff (L2), C3 = 0, w11 = 0, e03 = 0, e12 = 0 (with conjugates). Here
w(F,G) = w0 exp(omF (F-1) + omG G + lFF (F-1)^2/2 + lFG (F-1) G + lGG G^2/2 + ...).
