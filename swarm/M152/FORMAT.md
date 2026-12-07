# Leaf certificate format "M152/1"

A certificate is one JSON file in `cert/` (plus, optionally, one JSON file of cofactors next to it). The checker
`check.py` reads only the canonical rows (`swarm/M146/attach/rows/`, verified by sha256) and the certificate. It shares
no code with the generators in `gen/`: its own parser of the row files, its own truncated-series arithmetic with
precision tracking, its own substitution and identity code. It does no search. Every comparison that fails, every
unknown name, every malformed entry and every other error stops the run with `FAIL` (exit status 1). A branch marked
`open` makes the certificate `INCOMPLETE` (also a failure). The header rules below were added after the review
(`REVIEW.md`, verdict 2). The negative controls (`controls.py --exploits`) are wrong certificates that the checker must
reject.

## Header rules (checked)

- `ring.constants` must be exactly the 14 constants `dl hF hFF hFFF hFFFF omF omG lFF lFG lGG mFFF mFFG mFGG mGGG`.
  They have $D=0$; a `coefficient_derivation` may not give one an image.
- **Residuals** come from a whitelist: a sum $\sum_i m_iB_i$.
  - Each $B_i$ is a canonical row `R0_Xi`…`R7_H40`, or a field residual `D(y) - D_y` for a coordinate
    $y\in\{t,c,d,a,u,v,e\}$ written as a complete summand.
  - Each multiplier $m_i$ is built from numbers, ring variables, constants and (in Laurent and congruence charts)
    chart names, with `+ - * / ^`. It contains no row, no `D(...)` and no other canonical name.
  - A basic residual may not be divided by, raised to a power, multiplied by another one, or added to a multiplier.
  - So every residual lies in the ideal of $S$ times functions.
- **Field components.** In Laurent and congruence charts, each of the seven field components $D_y$ must be either a
  `field_check` (exactly `D(y) - D_y`, verified to vanish to the computed precision) or a basic residual in some
  residual.
- **Chart series.** A series coefficient is a number or a single ring variable. That variable is not a constant, and
  it is used only once.
- **Static substitution.** Every coordinate and every inverse-pair symbol is substituted, and the images of an inverse
  pair multiply to 1. The seven coordinate images involve exactly seven non-constant ring variables. Their Jacobian
  determinant is a nonzero number (with $d(y_i)/dy=-y_i^2$ for inverse pairs).
- **Inverse symbols** (top-level `nonzero`, `split` `zero_nonzero`, `nonzero_divisor`) must satisfy all of:
  - a ring variable;
  - distinct from every inverse symbol in use;
  - not a constant and not a chart symbol;
  - fresh: in no equation and no hypothesis polynomial.

  The one exception is the chart's own Laurent inverse of a variable hypothesis (`"t": "ti"` with the inverse pair
  $(t,t_i)$). `define`, `pivot`, `normalize` and the dilation split may not use an inverse symbol in use.
  For `normalize` and the dilation split there is one more rule. An inverse symbol that occurs in an equation must
  have weight $-\mathrm{wt}(h)$ for its hypothesis $h$, because the dilation rescales it as $1/h$.

What stays a hand step: the chart itself (the normal form of the place), `case_split`, `ramification`, `D_form`,
`conclusion`.

## Top-level keys

| Key | Content |
|---|---|
| `format` | `"M152/1"` |
| `id`, `node` | the leaf and the graph node it serves |
| `stratum` | what the certificate excludes (text) |
| `case_split` | the hand reasoning that says the strata of this node are covered, and which splits inside the certificate are machine-checked (text; recorded, not checked) |
| `lemma_clause` | the clauses of `lemma.md` used (E, S, G, C, R, F) |
| `input` | `dir` (relative to the certificate) and `sha256` of each canonical file read |
| `ring` | `vars`: all polynomial variables (unknown coefficients, constants, inverse symbols, variables introduced by `define`); `constants`: the 14 constants of (R2), exactly (checked) |
| `nonzero` | hypotheses $f\ne0$: name (a polynomial in the ring) -> its fresh inverse symbol; they enter closing identities as generators $f\cdot i_f-1$ |
| `chart` | the place: see below |
| `residuals` | the polynomials whose vanishing is used: name, expression in canonical names and chart quantities, and either `orders` (Laurent coefficients taken) or `weights` with `top_weight` (static leading forms) |
| `steps` | the closing argument: a list of operations, a tree through `split` |

## Charts

- `kind: "static"` (clause S). `substitution`: each chart coordinate as a polynomial in the ring (e.g. $u=(s+m)/2$),
  in order; an entry may use canonical names, evaluated at the substitution made so far (M148 Prop. 3:
  $\eta=\rho-A$ after $t,\dots,v$); `inverse_pairs` for the Laurent variables ($t\cdot t_i=1$). A residual is an
  expression in canonical names and ring polynomials (e.g. $R_1\,\mathrm{cof}_0-R_0\,\mathrm{cof}_1$); with `weights`
  it is replaced by its weighted leading form, which the checker computes and whose weight it compares with
  `top_weight`.
- `kind: "laurent"` (clauses E, C). `uniformizer` $p$; `series`: the unknown series (valuation, list of coefficient
  polynomials; the tail beyond the list is unknown, so the series has finite precision); `D_uniformizer`: $D(p)$;
  `define`: the chart, as an ordered list of assignments in the language below (this is the substitution from the
  canonical chart, e.g. $t=-p^2/4$, $c=(V/p+x+w)/2$, $u=D(c)/c-\sigma$, the jets $r_{j+1}=D(r_j)+u\,r_j$);
  `field_check`: field equations that hold by construction, verified to the computed precision;
  `ramification`, `D_form`: the hand normalizations (text).
- `kind: "congruence"` (clause R; pilot `cert/dreg_a5f03b8f_first.json`): as `laurent`, with the uniformizer slot
  holding an element $T\in\mathfrak m$ (here $T=t$), `D_uniformizer` $=T\Lambda$, exact series (`"tail": "exact"`)
  for the bounded symbols, `coefficient_derivation` giving $D$ on the coefficient symbols ($c_j\mapsto c_{j+1}$, and
  every non-constant symbol must have an image, else FAIL), and `inverse_pairs` for inverse symbols
  ($c_0c_0^{-1}=1$; coefficients are kept Laurent-normalized). A residual must be a multiple
  $c^\alpha d^\beta t^\gamma\cdot(\dots)$ in which **no coefficient** contains an inverse symbol (it then lies in
  $A[T^{-1}]$), and only its lowest coefficient may be used (`orders` $[m,m]$, all lower coefficients verified zero):
  lemma R(iii).

Expression language: numbers, ring variables, chart names, canonical names (rows, field components, `A`), `+ - * /`,
integer powers `^`, parentheses and `D(...)`. Division is by a series with a nonzero *numerical* leading coefficient, or
by a nonzero rational. The precision of every series is tracked (lemma, Lemma C1); asking for a coefficient beyond it
fails.

## Steps

Each step is marked by its type; the counts go into the checker's summary line (`identities`, `pivots`,
`recomputations`, `splits`).

| `op` | What the checker does | Type |
|---|---|---|
| `expect` | compares an equation with a stored polynomial (the leading forms are stored this way) | comparison |
| `pivot` | `eq` $=c\,m\,x+r$ with $c\in\mathbb Q^\times$, $m$ a monomial in declared units (default 1): every equation $f$ of degree $d$ in $x$ becomes $m^df(x=-r/(cm))$; `strip_units` then divides each equation by its largest unit monomial | substitution (identity) |
| `define` | adds $m\cdot X-\text{expr}$ for a fresh variable $X$ ($m$ a unit or 1) | substitution |
| `nonzero_divisor` | from a hypothesis $f\ne0$ and $g\mid f$ (checked) adds $g\ne0$ | identity |
| `normalize` | dilation: checks that every equation and hypothesis is weighted homogeneous for the given weights and that the variable is a unit of nonzero weight; sets it to 1 | machine-checked case reduction |
| `lincomb` | adds $\sum_i a_i\,\text{eq}_i$ with stored multipliers | identity |
| `divide` | divides an equation by a monomial in declared units, or (`by_nonzero`: [[hypothesis, power], ...]) by a product of powers of hypothesis polynomials of the branch; exactness checked | identity |
| `reduce` | replaces $f$ by a stored $r$ after checking that $h$ divides $f-r$ | identity |
| `split` | `zero_nonzero` ($f=0$ / $f\ne0$, exhaustive by construction), `factors` (an equation equals a constant times $\prod h_i^{m_i}$, one branch per factor), `dilation` | machine-checked split |
| `resultant`, `gcd` | deterministic recomputation (flint), marked in the count; `gcd` only of polynomials in one common variable | recomputation |
| `unit` | $\sum_i a_i g_i=1$ with stored cofactors $a_i$ (inline or in a cofactor file) over equations and hypothesis generators; closes the branch | identity with stored cofactors |
| `identity` | the same with a stored target instead of 1 (a static conclusion such as M148's $-8m^5t^3cd(c+d)$) | identity with stored cofactors |
| `keep` | keeps only the listed equations (dropping equations is always sound) | — |
| `open` | marks a branch that is not closed (the certificate is then INCOMPLETE); the checker prints each remaining equation's size, variables and the sha256 of its printed form, so the open problem is pinned down; `scope` is the generator's note | — |

A branch ends with `unit`, `identity`, `open` or `split`. A certificate PASSes when every branch is closed.

## What the checker does not check

- The hand steps: that the strata cover the node (`case_split`), the normalizations of the chart (`ramification`,
  `D_form`: e.g. that a type-(ii) place has $t=-p^2/4$ and $V(0)=1$ for a suitable uniformizer), and the conclusion
  of a static identity (`conclusion`).
- The lemma itself (`lemma.md`).
- Python, python-flint and the canonical rows (they are input).

## Negative controls

`python check.py --mutate-row NAME:TERM CERT.json` adds a monomial to one canonical polynomial in memory; a correct
certificate must then FAIL. `controls.py CERT.json ... NAME:TERM ... [--incomplete=CERT.json]` runs, per certificate:
as it is (PASS, or INCOMPLETE if so declared), one perturbed row (the i-th NAME:TERM; must FAIL), and one perturbed
certificate per kind of stored datum (first `expect` value, `lincomb` multiplier, `reduce` remainder, inline cofactor,
each $+1$; must FAIL). The row term should have the row's (R2) weight, else a weighted-homogeneity check catches it
trivially. With `--exploits` it also runs 17 wrong certificates and one rule probe.
- Eleven are the referee's (`review/exploits.py`), rebuilt in `controls.py`.
- Six are mine: freshness inside the step tree, a malformed field check, a non-invertible static substitution, and a
  residual divided by a row.
- The rule probe: an inverse symbol in a dilation with the wrong weight.

Each must FAIL. Transcript: `controls.txt`.
