# Part 2: can entry A move to t = 0?

M164, 7 Dec 2026. **Verdict: no shortening.** Evidence: reading of ACCEPTED texts plus hand algebra (heuristic to
reading level). No computation was run for Part 2, and nothing here is a new exclusion. Timebox: 45 minutes, stopped
by the brief's stop rule.

## Setting and the natural prime

S is a surface with x algebraic over C(t), and y = f s + g with f = x_t/beta, g = (x^2 - h_F + beta^2 t^2 - 2 t x x_t)/(2 beta t). Also
s is transcendental over L = C(t, x), and F = C(S) is finite over L(s). Fix a place P of Gamma over t = 0. Its
Gauss extension to L(s) has s a unit with transcendental residue S. Let nu be an extension of it to F (a divisorial
prime of S over t = 0, the generic prime over P of the (t, s) projection). Normalize nu(t) = 1. Coordinates for the
logarithmic loss are t^(1/e) and s, as in `slope_projection.md`'s first paragraph with s in place of x. So the loss
is read from Dt/t = 2(s - x) and from Ds. Dx = x_t Dt is not a separate datum.

Two residues carry the transcendental S:
- L, the residue of l = -Dt/t = 2(x - s), equals 2(X - S);
- the residue of c + d = s is S.
The centre residue X is constant, or infinite when P is a pole of x.

## The case map at nu

| Case | Condition | Status | Cost |
|---|---|---|---|
| R_s | X finite, Ds bounded (D-regular) | closed by ACCEPTED text, see below | C8 section 1 re-imported (about 20 lines and 2 Groebner transcripts); nothing else |
| Lo_s | X finite, Ds has a pole | **open, new** | a weighted-layer analysis in the s-jets with at least 3 parameters (below) |
| T_inf | X infinite, pole of Dt/t > pole of Ds | closed: transverse saturation, [b400eeac], as in `slope_projection.md` l. 7 | 3 lines |
| III_s | X infinite, pole of Ds >= pole of Dt/t | **open, new** | the surface analogue of curve type (iii); no text exists |

Entry A after Part 1 has 4 closed leaves in about 55 lines: one-slope, constant ratio, conic (G), one transverse
layer. A t = 0 version has 2 open leaves, Lo_s and III_s, each at least as large as `slope_projection.md`'s Lo
section (about 40 lines with three regimes and a weighted rescaling). The stop rule applies.

### R_s closes, and does not bring back the constant-X nodes

The brief expected R_s to re-import C8 and the constant-X sub-wall: `stationary_wall.md`, `wall_exceptional.md` and
`bounded_speed_divisor.md`, about 210 lines. At this prime most of that is not needed. The faces force L or S to be
algebraic over C, but both are transcendental here. By the spin order w of z = 2y - beta t (units of 1/sqrt t):

- **w <= 0** (c, d bounded): X75's proposition (`regular_position_prime.md` l. 3-8) says the residue of c + d is
  constant. Here it is S. Contradiction.
- **0 < w < 1:** the spin-linear face -(L - 2X)(3L - 4X) of `subwall.md` (Lemma 1 and Step 1, first bullet) uses no
  transcendence of X. So L is constant. Contradiction. X78's remark that the leading equations are X75's gives the
  same.
- **w = 1:** C8 section 1, `stationary_wall.md` "Constant amplitude follows from tangency" (at X = h_F = 1 after
  scaling). D_0 B != 0 is excluded by its two Groebner branches. At D_0 B = 0, saturating the mixed rows at
  u = v = 0 gives L = 2. The exceptional amplitudes B = 1, 4 give L in {2, 4/3}. Every branch makes L constant, and L
  is transcendental. The transverse part of C8 (Taylor flow, `wall_exceptional.md`) is not needed.
- **1 < w <= 2:** X78 `logarithmic_unbounded.md` "Orders strictly greater than sqrt k" holds at every X, constant X
  and X = 0 included (its text: "forces X algebraic, therefore constant; at X^2 = h it equals -1110X^2/169";
  "excludes w = 2 at every h"). This text is already in the minimal route (M154's R.3).

From y = f s + g with x = X + a t^q + ..., the spin order is w = 2 when X^2 != h_F (here y ~ (X^2 - h_F)/(2 beta t)),
and w = 2(1 - q) when X^2 = h_F and q < 1. So all four sub-cases occur. The wall is q = 1/2: Gamma is ramified at P
and X^2 = h_F.

Structurally, the generic (t, s) prime mirrors the generic (t, x) prime. There X moves and the faces force S = 0
(M154 table, R-lead). Here S moves, X is frozen, and the same faces force S constant. So the constant-centre
re-import is mostly avoidable at this prime. The two non-D-regular cases are what make the t = 0 version long.

### What Lo_s and III_s would need

- **Lo_s.** Dt/t and Dx are bounded, so t y is bounded by level two, and y has order at least -1. The conditions of
  `slope_projection.md`'s local exclusion (v(y) = -1 - lambda, w = 1/(ty) of positive order) fail, so that
  argument does not transfer. With lambda the pole order of Ds and x = X + a t^q + ..., the jets compare as
  f D^j s ~ t^(q - 1 - j lambda), (D^j f) s ~ t^(q - 1 - (j-1) lambda) and D^j g ~ t^(-1 - (j-1) lambda). So the
  leading layers change at lambda = q. The brief's crossover at lambda = 1 is the unramified case q = 1. The split
  X^2 = h_F changes the order of g, and q < 1 makes f singular. A heuristic, not checked: suppose C3's quadratic
  highest-derivative part is 8t D^2 q (q = cd here), as at s = infinity. Inside it, -(f g/2) D^2 s dominates
  (Ds)^2 for every q > 0. At leading order that only makes the residue S_2 of t^(2 lambda) D^2 s vanish, which
  starts a cascade and is not a contradiction. The rows have not been computed in this regime.
- **III_s.** At x ~ X_- t^(-p), Dt/t has pole order p. f and g have poles of orders p + 1 and 2p + 1. This is a
  surface version of curve type (iii) (X75 `alt3.md`). Only its transverse sub-case is free.

## Why entry A is not a t = 0 phenomenon

1. **S1 is S4 for surfaces.** x is algebraic over C(t) if and only if no prime of S over t = 0 has a moving centre
   residue: at the generic (t, x) prime X is transcendental when t and x are independent, and every prime over
   t = 0 has X in C or X infinite when they are not. So S1 asks whether a moving-centre prime over t = 0 exists, and
   that is S4's split read on surfaces. The minimal route takes the moving-centre prime when one exists, and entry A
   otherwise. Removing S1 means doing S4's constant branch at t = 0 for surfaces.
2. **Information content.** At s = infinity over generic t, the residue field contains L itself, with
   delta = 2t d/dt != 0. The rows become ODEs in t for r = x_t/beta. Together with (G) they pin Gamma to the two
   explicit families, and one transverse layer kills those. This prime sees the whole curve Gamma. Over t = 0 the
   algebraicity of x collapses to "X is constant", plus the Puiseux exponent q of the germ at P. Every exclusion
   there is local, and it must also handle configurations the (t, x) chart never meets: a loss carried by Ds (Lo_s)
   and centre poles (III_s). Entry A is the global replacement for that local work, and on this evidence the
   cheaper one.
3. **The asymmetry is not an artifact of a chart.** Lo_s is surface-only, as Lo is. On a curve every place is
   transversal and no residue is transcendental. III_s is the surface analogue of a curve type that the (t, x)
   chart excludes by construction. A uniform "every surface prime over t = 0" table would therefore have more
   surface-only entries than today's, not fewer.

## If someone wants to pursue it

- Lo_s first. It decides the question. Compute the row layers of C3, W11, H30, W30, H40 at the generic (t, s) prime
  with symbolic lambda, q and the split X^2 = h_F, using X78's raw rows (as `slope_projection.md`'s
  `spin_certificate.py` does for Lo). If a single minimal layer per row forces a contradiction for all
  (lambda, q), Lo_s is about 30 lines and the t = 0 version becomes competitive. Estimate: 2-3 hours, one lane,
  workstation only.
- III_s next, by the same layer computation with x ~ t^(-p).
- Even then, entry A's (G) and transverse determinants would be traded for at least two new layer certificates and
  C8 section 1. That is a gain in uniformity, not in length.
