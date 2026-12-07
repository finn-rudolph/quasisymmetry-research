# M155: the remaining certificates of (N)'s algebraic core (M152-a)

Round 17's aim, agreed with the user, is a proof of (N) [2f15dd88] that is understandable, simpler and ready to
formalize. M152 (S2-5) wrote one place lemma (`swarm/M152/lemma.md`), one certificate format (`FORMAT.md`, "M152/1")
and one small checker (`check.py`), and regenerated a first set of leaves of (N)'s algebraic core
(`result.md` §2, coverage table). The referee accepted the lemma clause by clause, and the checker after two fix
rounds (`swarm/M152/REVIEW.md`, second addendum: "a PASS proves the certificate's conclusion at every place whose
chart has the given form, under the assumptions printed on the PASS line"). This lane regenerates the leaves M152 did
not reach, and closes the checker items its referee left open.

## The problem

Regenerate, in M152's format and checked by M152's checker (extended where needed, see below), the leaves of (N)'s
algebraic core that M152 did not reach. Each regenerated leaf is an exact derivation in the canonical chart, in
another chart and engine than its original. The leaves, in the order wanted:

| # | Leaf | Place | Original closing | Second engine today |
|---|---|---|---|---|
| 1 | [c398917b] alternative 1 at $h_F\ne0$ (X75 `alt1.md` up to its $h_F=0$ split): bounded spin $R=1,2$; square-root spin $R=4/3$; $R=2$ with $Z^2\notin\{1,4\}$, $Z^2=1$, $Z^2=4$ | curve, pole type (i) of [58f63063] | first-exponent tables, then unit ideals over $\mathbb Q$ (Gröbner basis $[1]$, no cofactors) | X75's referee, **modulo two primes** |
| 2 | [c398917b] alternative 3 (X75 `alt3.md`): residues $T=-9$, $583/5$ (zero spin), $-57904/3711$ (spinning end) | curve, pole type (iii) | indicial gcds over $\mathbb Q[\lambda]$, order-3 recursion, nonzero rational remainders | exact at the two zero-spin residues, **modulo primes** at the spinning end |
| 3 | [a5f03b8f] (X78 `regular_center.md`; M152 did level two and the first display) | $D$-regular prime, $c,d$ bounded | $t$-adic recursion to $n=3$ | X78 referee's Frenet engine (exact) |
| 4 | [1acb4528] (X83 `wall.md`) and [0d12eb98] 5(b) (X78 `logarithmic_unbounded.md`), **only where the residue of $x$ is transcendental** (see below) | $D$-regular prime, the square-root wall, moving centre | residue relations, faces with weights on an interval, a Taylor flow (5(b), $0<w<1$), resultants up to degree $(151,18)$ over $\mathbb Q(b)$, a $9\times9$ minor | X83 referee, X78 v5 engine (exact) |
| 5 | [58f63063] the normal forms of pole types (i) and (iii); type (ii) from the minimal hypothesis "$x$ bounded, $\ell$ unbounded" (M152 REVIEW, open question 1) | curve places with $\nu(t)$, $\nu(V)$, orders of $c\pm d$ unknown | X73's table; M137's parametric faces engine | M137 (exact), a third engine at 506 strata |
| 6 | [90f798f4] (X73 `constant_curvature.md`) | places over $x=\infty$ of a curve with $t$ constant | top forms, a resultant, a face coefficient, an augmented determinant | X73 referee `cc_indep.py` (exact) |
| 7 | [0e11e0c0] (i) the exclusion "carried by $Dx$", (iii) the first transverse layer, and the one-slope theorem; (ii)'s census of 2198 fibres stays as it is | surface: generic prime over $t=0$ of the $(t,x)$ projection; prime over $s=\infty$ | Newton polygon, $3\times3$ determinants | X84 referee's engine (exact) |
| 8 | [866bc8b6] (X89 `verify.py`) | Newton polygon in $(z,h)$ at a collision point | face polynomials, two resultants, stored lifts | X89 referee, two exact implementations |

Rows 1 and 2 (alt. 3 at its spinning end) are the only leaves of (N)'s core whose independent check is still
modular; they come first. Row 8 already has two exact implementations and its readable text is candidate X89-a; it
comes last.

**Checker items** (M152 REVIEW, second addendum, "For candidate M152-a"):
1. a genericity check of Laurent and congruence charts: every declared series enters the coordinates, and the
   leading Jacobian of the free coordinates with respect to the series is invertible;
2. the Laurent precision limit as a check: with the chart's data cut to an unknown tail at the field checks'
   verified precision, every declared coefficient stays within precision;
3. `define` aliases expanded before the `D(y)` scan (or `D(...)` of a defined name forbidden in a coordinate's
   definition).

**Format gaps the leaves above will meet** (from M152's coverage table, M153 REVIEW verdict 5 and this brief's first
test; the lane decides how to close them):
- **A first non-integral exponent.** Every curve leaf of rows 1, 2 and 5 rests on an argument "take the first
  Puiseux exponent outside the expected semigroup; its coefficients solve a linear system $M(\rho)a=0$; the
  polynomial in $\rho$ obtained from it has no root outside the semigroup". The format has no step for a symbolic
  exponent.
- **Leading coefficients of $c,d$ that are symbolic or zero.** A Laurent chart divides only by series with a numerical
  leading coefficient, so $u=D(c)/c-\sigma$ fails when $c$'s leading coefficient is a symbol (type (i), $R=1$) or
  zero ($R=2$, bounded spin: $c,d$ vanish at the place). Similarly the spinning end of row 2 ($\beta^2=S$).
- **Quotient symbols** $s=S/t$ in the congruence chart once $S\in t\mathcal O$ is shown (lemma R(iv); M152 `result.md`
  §6 item 4).
- **Weights on an interval** (5(b): "the interior layer is the intersection of the faces at both endpoints") and the
  **Taylor flow** (clause F, 5(b) for $0<w<1$).
- **Resultant and gcd steps over a function field** ($\mathbb Q(b)[\cdot]$ in X83) and **Bézout identities**. A
  modular step needs exact data (below).

## What is known that the problem needs

- **M152's lemma, format and checker:** `swarm/M152/lemma.md` (clauses E, S, G, C with Lemma C1, R(i)-(iv), F),
  `FORMAT.md` (header rules, steps, what is not checked, the two listed limits), `check.py`, `controls.py`,
  `cert/*.json`, `result.md` §1.1 (the type-(ii) certificate) and §3.3 (the closing pattern: eliminate what is linear
  with stored data, change to coordinates of low degree, split off common leading-coefficient factors before each
  resultant, finish with univariate gcds). Verdicts: M152 REVIEW verdicts 1-5 and both addenda.
- **The rows:** `swarm/M146/attach/rows/` (README; level-5 rows ACCEPTED with two symbolic derivations, M145 REVIEW).
  The rows in jet form (`rows_jet.txt`) are polynomials in $t^{\pm1},c,d,a,u,v$ and the jets $r_j,s_j$; they contain no
  $c^{-1},d^{-1}$.
- **True jets** (M152 REVIEW verdict 5). At $D$-regular places the rows must be evaluated at the true jets
  $r_{j+1}=Dr_j+ur_j$, $s_{j+1}=Ds_j+vs_j$, not in chart form; X75's cubic is then the lowest $t$-coefficient of
  $R_2-R_1/t$ modulo the first display, level two and their derivatives (`swarm/M152/review/cubic_truejets.sing`,
  exact, one engine).
- **Twisted jets** (this brief's first test). With $c_{[0]}=c$, $c_{[j+1]}=Dc_{[j]}-\sigma c_{[j]}$,
  $d_{[j+1]}=Dd_{[j]}+\sigma d_{[j]}$ one has $r_j=c_{[j]}/c$, $s_j=d_{[j]}/d$ ($r_j=Q^{(j)}/Q$). So
  $t^g\cdot R_i$ ($g\le4$) is a polynomial in $t,c,d,a$ and the $c_{[j]},d_{[j]}$, with no division by $c$ or $d$; the
  field residuals with true jets are C3 $=A-(r_2+s_2)/2$ (cleared by $cdt$), W11 $=D\eta-D_\eta$ with
  $\eta=(r_2-s_2)/2$ (cleared by $c^2d^2t^2$), and $Da-D_a$.
- **Which surface leaves (N) needs** (M153 REVIEW verdict 1 and Relation to the graph 3, accepted in outline).
  [1acb4528] is used only through [0e11e0c0](i), at the generic prime over $t=0$ of the $(t,x)$ projection, where
  the residue $X$ of $x$ is transcendental. So C8 (the constant-centre wall) is not needed, nor any branch of 5(a),
  5(b) with constant $X$. *Brief writer's reading, not refereed:* at transcendental $X$, bounded $c,d$ contradict
  [a5f03b8f] directly, so 5(a) is not needed as a leaf; but 5(b)'s interval $0<w<1$ at varying $X$ reuses 5(a)'s
  Taylor-flow faces and unit certificates (`logarithmic_unbounded.md`, end of "The sub-square-root interval"). Check
  this before you rely on it.
- **Modular steps** (M153 REVIEW verdict 4, ACCEPTED; `FORMAT.md` "Modular steps need exact data"). A gcd or unit ideal
  modulo a prime guarded only by support-based degree bounds is not a certificate; on alt. 2's hardest closing the
  bounds are not attained. M153 REVIEW "Tools": compare the modular resultant with true and with random coefficients
  on the same supports before designing a modular closing.
- **The closure of (N)** (M147 REVIEW prunings (a)-(c)): in [c398917b] only the $h_F\ne0$ part is needed (alt. 1 up
  to its $h_F=0$ split, alt. 2, alt. 3, the arclength lemma), in [58f63063] only the poles. The $h_F=0$ faces of
  alt. 1 serve (D), not (N). `statements/N_proof_nodes.md` Secs. 4-5 state the chart and the nodes (P1)-(P5).

## First test (brief writer; `swarm/M155/brief/`, transcript `first_test.txt`)

X75 alternative 1 with bounded spin (row 1, two of its six cases) in the canonical chart, own code (`curve_i.py`,
flint; `indicial_elim.py`, `finite_std.py`, `pivot_std.py`, Singular through `qslib.singular.run`). Chart: $t$ the
uniformizer, $D=-\ell\,t\,d/dt$, $x=1+x_1t+\dots$ (dilation), $\ell=R+\ell_1t+\dots$, $w=c-d=w_0+w_1t+\dots$,
$c+d=x-\ell/2$; twisted jets and clearing as above.
- **First-exponent step.** A dual part $t^\rho$ ($\rho$ symbolic) on $x,\ell,w$ gives, for each residual, the
  coefficient at $t^\rho$, linear in the three amplitudes. Its $3\times3$ minors together with the leading equations
  ($\delta\ne0$, $h_F=1$) eliminate all constants to $\rho(\rho-1)(2\rho+1)$ for $R=2$ ($w_0=0$) and to
  $(\rho-2)(35\rho^2+4)$ for $R=1$ ($w_0$ free). The only positive rational roots are integers, as X75's tables say
  (X75's $r$ is $2\rho$). Singular's lift of each polynomial in the leading generators and the minors (reduced
  modulo the leading ideal) has 132 and 160 characters, so this step needs little stored data.
- **Finite test** (integral exponents, coefficients through $t^3$): the unit ideal over $\mathbb Q$ for $R=2$, with
  $w_0=0$ and with $w_0$ free (Singular std, under a second each); through $t^4$ also the unit ideal (24-53 s). For
  $R=1$, 13 unit pivots leave 26 equations with 907k terms; std over $\mathbb Q$ gives the unit ideal in 8-20 s.
  Internally checked, one engine. The $R=1$ size shows that the closing pattern decides the certificate size.
- **Leading order with $R$ symbolic:** the $t^0$ equations do not restrict $R$; X73's values $\{1,4/3,2\}$ come
  from higher orders (row 5).

## What is wanted

1. **The checker.** Work on a copy, `swarm/M155/check.py`, with a new format version. Close the three checker
   items, and add what the leaves need (above). Every new rule gets negative controls, and M152's eleven certificates
   and M152's controls (`controls.py --exploits`) behave as before. The referee will re-check the changes.
2. **The lemma**, where the new steps need it (for example the first-exponent step as a clause, with its proof and
   the hypotheses a leaf must check), as an addendum to M152's lemma in your directory.
3. **Certificates**, in the order of the table, each with `case_split` stating the hand reasoning and the
   inputs it takes (which normal forms come from [58f63063] and are not regenerated).
4. **The coverage table**, M152 `result.md` §2 updated: clause, chart, closing step, size, check time, status, and
   for each leaf that is not done, why. Keep the counts for S2-6 (stored identities, recomputations, pivots).

A leaf that does not fit the canonical chart and the rows is a real finding: put it into your status line as URGENT.

## What we learn

- **If it works.** The curve half of (N)'s algebraic core rests on exact certificates in one chart, checked by one
  small program; the modular cross-checks of alt. 1 and alt. 3 are replaced by exact derivations independent of X75's
  engines. The format gains the steps every later certificate at $t=0$ needs (symbolic first exponents, vanishing
  leading coefficients, quotient symbols), including those of M154 if its single argument replaces today's nodes.
- **Where a counterexample could still live.** Nowhere new: (N) is proved, and the lane adds no mathematics. Trust
  would rest on the rows (two derivations), the hand steps (case splits, the normal forms of [58f63063] unless row 5
  regenerates them, chart choices), the lemma and the checker. Nothing changes for (D) or (T) at $h_F=0$
  [30ee138c]: their branches are outside this lane.
- **If it fails.** We learn which leaves do not fit one format and how large their certificates are (symbolic
  valuations, the Taylor flow, Bézout over a function field). Those are the hard parts of a formalization.

## Setup

- A development lane in the repository. Claude Opus, effort xhigh.
- Cores 6-11, memory 3 GB. Run everything through `swarm/sw run M155 ...`. The cluster is available.
- Time limit 4 h, from 2026-12-07 09:20 (orchestrator, at launch).
- Write only in `swarm/M155/`. Do not edit `swarm/M152/` (accepted artefacts) or `qslib/`; a shared helper worth
  adding goes into your result as a proposal.
- Beside you run M154 (cores 0-5; a single argument for curves and surfaces at $t=0$) and M156 (cores 12-13). Do not
  touch their files.

## Reading

- `swarm/M152/lemma.md`, `FORMAT.md`, `result.md` (§1.1, §1.3, §2, §3), `check.py`; `swarm/M152/REVIEW.md` verdicts 1
  and 5 and the second addendum.
- `swarm/M153/REVIEW.md` verdicts 1 and 4, "Relation to the graph" 2-3, "Tools and techniques".
- `statements/N_proof_nodes.md` Secs. 4-5; `swarm/M146/attach/rows/README.md`.
- X75 `alt1.md`, `alt3.md`, `arclength.md`; X73 `curvature_ends.md`; M137 `a_proof.md` (row 5).
- X78 `regular_center.md`, `logarithmic_unbounded.md`, `bounded_speed_divisor.md`; X83 `wall.md`;
  X84 `slope_projection.md`, `algebraic_centre.md`; X73 `constant_curvature.md`; X89 `verify.py`.
- This brief's first test: `swarm/M155/brief/`.
