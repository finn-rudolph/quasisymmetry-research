# Format "M155/1": what changes against "M152/1"

`swarm/M155/check.py` is a copy of M152's accepted checker (`swarm/M152/check.py`, format "M152/1",
`swarm/M152/FORMAT.md`). It reads both formats. Every rule of "M152/1" stays; the M152 certificates are checked
unchanged (transcript `work/controls_m152_final.txt`: as is, row and certificate perturbations, 36 exploits). This file lists only the differences.

## 1. New header rules (both formats): the three checker items of M152 REVIEW, second addendum

| Item | Rule | Where in `check.py` |
|---|---|---|
| 1. genericity | Laurent, congruence and first-exponent charts: the free coordinates are $t,c,d,a$ minus those defined from the uniformizer, numbers and constants alone (and minus $t$ in a congruence chart). Their number must equal the number of declared series (inverse series excluded); every series must enter them; and the Jacobian determinant $\partial(\text{free})/\partial(\text{series})$, computed by forward differentiation through the definitions (class `JSer`), must have a nonzero **numerical** leading coefficient. A free coordinate may not depend on `D(...)` or a canonical name. | `Checker.genericity` |
| 2. precision cut | Laurent and first-exponent charts: every exact coordinate with a field check (in practice $t$) is cut to an unknown tail at $K=\max(P-v(D(p))+1,\ \nu(t)+1)$, $P$ the field check's verified precision, and all residuals are computed in the cut chart (a second pass). Every declared coefficient must stay within precision. Reason: an error $\varepsilon p^K$ in $t$ ($K>\nu(t)$) changes $D(t)-D_t$ first at $p^{K-1+v(D(p))}$ with coefficient $(K-\nu(t))\,\varepsilon\,\mathrm{lc}(D(p))\neq0$; the leading coefficient of $t$ is the Hensel normalization of the uniformizer (hand, clause E). | `Checker.run`, "precision cut" |
| 3. aliases | In every definition on which a coordinate depends (transitively), `D(...)` may be applied only to a coordinate name. So `cc = c; u = D(cc)/cc - sigma` and derivatives of series inside coordinates fail; the scan for given $D(y)$ is then complete. | `Checker.define_rules` |

Observed effect on the existing certificates: all eleven M152 certificates pass the three rules unchanged, and so do
the ten new ones; the cut rule is enforced in each (second pass), so limit (a) of M152's `FORMAT.md` is now a check
per certificate instead of a stated limit. (In alt. 2 the cut leaves $t+O(p^{10})$; I did not compare the
precisions with and without the cut coefficient by coefficient.)

## 2. Twisted jets (clause T of `lemma_addendum.md`): `chart.jets = "twisted"`

- Laurent or first-exponent charts. The chart's `define` list must define $t,c,d,a$ and may not define
  $u,v,e,t_i,c_i,d_i,\sigma$, $r_j,s_j$, `T1`, `A1`, `C1..C7`, `E1..E7`; no canonical names in definitions.
- The checker builds $T_1=Dt$, $A_1=Da$, $c_{[j]}$, $d_{[j]}$ ($\sigma=\delta t+2(c-d)$), on demand.
- `field_check` must contain `D(t) - D_t`, `D(c) - D_c`, `D(d) - D_d` (the given $D(y)$ are $t,c,d$; $u$ is no longer
  one: $D(u)-D_u=-C_3$ is an equation of $S$). The last two are identically zero in the twisted ring and printed so.
- Residuals are structured: `{"name", "basic", "clear": [m, n, g], "scale", "orders"}`, the residual being
  `scale` $\cdot c^md^nt^g\cdot$ `basic`, `basic` a canonical row or `D(y) - D_y` ($y\in\{u,v,e,a\}$). The checker
  converts `basic` from the canonical files (`twisted_of_terms`, `tw_basic`) and fails if $c^md^nt^g$ leaves a negative
  exponent (`tw_clear`). Then as in "M152/1": declared coefficients, lower ones verified zero, coverage of $u,v,e,a$.

## 3. First-exponent charts (clause P): `chart.kind = "first_exponent"` (needs `jets: "twisted"`)

- `series`: `{name: {"jets": [J0, ..., Jn], "leading": S(0)}}`; $J_j$ are fresh ring variables standing for
  $\theta^jS$; `leading` a number or a single symbol (not a jet, amplitude or exponent), printed with the PASS line.
  A symbolic leading value must not be one of the constants and must not be shared with another series (M155-a,
  review X3/X4).
  The series value is the exact constant $J_0$; optional `precision` truncates all series (Lemma C1).
- `D_uniformizer` must evaluate to $p^{1+k}\Phi$ ($k$ = `D_shift`, below) with $\Phi$ a polynomial in the $J_0$'s and constants; the checker then
  sets the coefficient derivation $J_j\mapsto\Phi J_{j+1}$ (the last declared jet may not be differentiated; no
  `coefficient_derivation` or `inverse_pairs` keys).
- `D_shift` $k$ (integer, default 0): `D_uniformizer` must evaluate to $p^{1+k}\Phi$; the coefficient derivation
  carries $p^k$ ($J_j\mapsto p^k\Phi J_{j+1}$; `Ser.cshift`, reset to 0 in every other chart). Type (iii) uses $k=-1$.
- `exponent` ($\rho$) and `amplitudes` (one fresh symbol per series).
- Each residual must declare `orders` $[m^*,m^*]$, its exact formal order (the first nonzero coefficient, a polynomial
  in the jets). It yields `name[m*]` (equation (i): the coefficient at the leading data) and `name[rho]` (form (ii)).
  Coverage of $u,v,e,a$ is not required in these charts (printed).
- Step `minors`: `{"rows": [...name[rho]...], "amplitudes": [all], "prefix"}`; every row must be linear homogeneous in
  the amplitudes; all nonzero $k\times k$ minors are added (named `prefix:i,j,k`), the `[rho]` forms are dropped;
  counted as one recomputation.
- Closing step `exponent_identity`: `{"target": g, "cofactors": {...}, "semigroup": ["1", ...]}` (default `["1"]`):
  $g=\sum$ cofactor $\cdot$ generator, $g\ne0$ univariate in $\rho$, and every positive rational root of $g$ (flint
  factorization over $\mathbb Q$) lies in the semigroup generated by the list, which must contain 1.
- Branch ends (M155-a, review X2): in a first-exponent chart a branch ends only with `exponent_identity`, `unit` or
  `open`; `identity` (a stored target with no exponent test) is rejected.
- Dilations (M155-a, review X1): the `normalize` step and the `dilation`/`normalize` splits are allowed in a
  first-exponent chart only if the exponent $\rho$ has weight 0. A dilation that moves $\rho$ rescales it, and the
  roots of $g$ would then be those of the rescaled exponent.
- Why every step of "M152/1" stays sound in these charts: each equation of a branch (the `[m*]` equations, the
  `[rho]` forms, the minors, hypotheses $h\,i_h-1$, and everything derived by `lincomb`, `pivot`, `reduce`,
  `resultant`, `gcd`, `divide`) vanishes at the actual point (leading data, $\rho$, amplitudes $a\ne0$, inverses).
  `normalize` and the `dilation` split do not keep this: they replace the point by a rescaled one. They are sound
  here only because the checker requires weight 0 for $\rho$, so $\rho$ (and every root of $g$) is unchanged; the
  other symbols of the leading data may be rescaled, which the conclusion about $\rho$ does not see. `keep`,
  `drop_zero` and splits only remove generators or add a vanishing one.
  So `exponent_identity` proves $g(\rho)=0$ at the true first exponent whatever generators it uses; the minors add
  generators that vanish because $a\ne0$ is a kernel vector (a pivot that removes an amplitude leaves a zero
  column, whose minors are 0 and are dropped).

## 4. Other changes

- `pivot` (M172, both formats, as in M152's `FORMAT.md`): with a unit $m\ne1$ no hypothesis may contain the pivot
  variable, because a transformed hypothesis keeps its inverse symbol (X93 `REVIEW.md`, item 1). This is what makes
  "everything derived by `pivot`" in §3 vanish at the actual point.
- `JSer`, `_jm`: forward derivatives; a product with an **exact** zero is an exact zero (the M152 `Ser` product keeps
  the other factor's precision; unchanged for `Ser` itself).
- `M155_DUMP=file` (environment): at an `open` step the branch's equations are written to `file` (a generator aid; an
  open branch is INCOMPLETE anyway).
- The PASS line also prints `jets: twisted` and, for first-exponent charts, the clause-P assumption and the semigroup
  proved on each branch (`proved: exponents in <1, 3/5> on root/W^2 - 1=0; ...`), so the hand link to the next
  chart can be read off.

## 5. What stays a hand step

As in "M152/1" (case split, normal form, `ramification`, `D_form`, conclusions), plus for clause P the Puiseux normal
form ($S_k\in\mathbb C[[p^{1/N}]]$, $t=p^e$, the leading values) and the link from a first-exponent certificate to the
chart of the next certificate (the semigroup it proves).
