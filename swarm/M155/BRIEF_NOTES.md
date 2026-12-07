# M155 brief notes

## Closest earlier work

- **M152** (S2-5; `swarm/M152/`). Lemma (clauses E, S, G, C, R, F), format "M152/1", checker, eleven certificates:
  [c398917b] alt. 2 at all constants with $\delta\ne0$ (given the type-(ii) normal form), M148 Props. 2-3, M146 §6.4,
  the first step of [a5f03b8f]. Lemma ACCEPTED; checker ACCEPTED after two fix rounds (REVIEW, second addendum), with
  three leftovers for this lane. Coverage table in `result.md` §2.
- **M153** (`swarm/M153/REVIEW.md`). A modular closing guarded only by support-based bounds is not a certificate
  (verdict 4, ACCEPTED). C8 is not in (N)'s closure, and [1acb4528] is used only at a transcendental residue of $x$
  (verdict 1; Relation 3, accepted in outline).
- **The originals:** X75 `alt1.md`, `alt3.md` (exact over $\mathbb Q$; second engines modulo primes, except alt. 3 at
  the two zero-spin residues); M137 (exact parametric recomputation of [58f63063]); X73 `cc_indep.py`, X78, X83,
  X84 (each with an exact second engine); X89 `verify.py`.

## What is new

- The first exact derivations of alt. 1 ($h_F\ne0$) and of alt. 3's spinning residue that do not depend on X75's
  engines.
- Format steps that every later certificate at $t=0$ will need: a symbolic first exponent, Laurent charts in which
  $c,d$ have symbolic or zero leading coefficients, quotient symbols in the congruence chart; plus the referee's
  three checker items.
- Restricting the $D$-regular leaves to a transcendental residue of $x$ (M153), and with it (my reading, to be
  confirmed) dropping 5(a) as a separate leaf.

## First test

Files in `swarm/M155/brief/`; command in `first_test.sh`, transcript `first_test.txt` (about 4 min on cores 6-11).
Own code: `curve_i.py` (flint series with absolute precision and a dual part $t^\rho$), `indicial_elim.py`,
`finite_std.py`, `pivot_std.py` (Singular through `qslib.singular.run`). It covers row 1 of the brief, X75 alt. 1
with bounded spin ($R=1,2$), in the canonical chart.

- **Rows without division.** With twisted jets ($c_{[j+1]}=Dc_{[j]}-\sigma c_{[j]}$, $r_j=c_{[j]}/c$) the eight jet
  rows become polynomials after a factor $t^g$ ($g\le4$); C3 needs $cdt$, W11 $c^2d^2t^2$. So charts where $c,d$
  vanish at the place ($R=2$) work without dividing by $c$ or $d$.
- **First exponent.** The first variation at $t^\rho$ and the leading equations eliminate to $\rho(\rho-1)(2\rho+1)$
  ($R=2$, $w_0=0$; 0.7 s) and $(\rho-2)(35\rho^2+4)$ ($R=1$, $w_0$ free; 11 s). No positive non-integral root, as in
  X75's tables ($r=2\rho$). Singular's lift of these polynomials in the leading generators and the reduced minors is
  132 and 160 characters; reducing the minors modulo the leading ideal is extra data.
- **Finite test** (integral exponents, through $t^3$, $\delta\ne0$): the unit ideal over $\mathbb Q$ for $R=2$, with
  $w_0=0$ and with $w_0$ free (under 1 s each); through $t^4$ too (24-53 s). For $R=1$, 13 unit pivots leave 26
  equations with 907k terms, and std over $\mathbb Q$ gives the unit ideal in 8-20 s.
- **R symbolic:** the $t^0$ equations do not restrict $R$. X73's $\{1,4/3,2\}$ come from higher orders, so the normal
  forms (row 5) need more than leading forms.
- **Reading.** The curve leaves move to the canonical chart in seconds, and the first-exponent step is a small
  extension of M152's series class (a dual part over $\mathbb Q[\rho]$) with small stored data. The two format gaps
  are real: M152's Laurent chart cannot express these charts as it stands (it would divide by $c$ with a symbolic or
  zero leading coefficient), and it has no step for a symbolic exponent. Internally checked, one engine.
  Not tested: the square-root-spin cases (ramified, $t=p^4$ and $t=p^{10}$ in the canonical chart, 20 orders in $p$
  for $Z^2=4$), alt. 3, and the surface leaves.

## Likely failure point

1. **Time on the checker.** Each new rule needs negative controls, and M152 needed two fix rounds for its header
   rules. If the extensions are not kept minimal, they will take half the lane.
2. **Closing sizes.** The $R=1$ pivots already give 907k terms. The square-root-spin cases ($Z^2=1,4$: ramified
   charts, up to 20 orders) and alt. 3's spinning end ($\beta^2=S$) are the likely size problems; M152's closing
   pattern (§3.3) and M153's rule against support-only modular guards apply.
3. **The surface leaves (row 4).** 5(b) at $0<w<1$ uses the Taylor flow (clause F), and X83 needs resultant and gcd
   steps over $\mathbb Q(b)$ plus weights on an interval. These are new formats. I expect rows 1-3 and the checker
   items in 4 h, with rows 4-8 as a pilot at most, recorded in the coverage table.
4. **Row 5** needs symbolic valuations ($\nu(t)$, $\nu(V)$, orders of $c\pm d$); this is a format of its own
   (M137's parametric faces). It already has an exact second engine, so it ranks below rows 1-3.

## Recommendation

**Launch, after the changes made in the brief.** Setup as given: Opus xhigh, cores 6-11, 3 GB, 4 h, in the repository.

Changes against the problem as given:
- **Order by what is still modular.** Alt. 1 ($h_F\ne0$) and alt. 3 first: their only independent checks are modular.
  Then [a5f03b8f] at true jets, then the surface leaves, then the normal forms (they already have M137's exact
  engine), [90f798f4], [0e11e0c0], and [866bc8b6] last (two exact implementations already; candidate X89-a writes
  its text).
- **Narrower surface scope.** Only what (N) uses: [1acb4528] and 5(b) at a transcendental residue of $x$; no C8 and no
  constant-centre branch (M153). 5(a) as a separate leaf is flagged as probably unnecessary (my reading, for the lane
  to confirm). The $h_F=0$ branches of alt. 1 are out of scope: they serve (D), not (N).
- **The format gaps are named** (first exponent, symbolic or zero leading coefficients of $c,d$, quotient symbols,
  interval weights, the Taylor flow, function-field resultants), so that the lane does not rediscover them.
- **The checker is a copy** in `swarm/M155/`. The accepted `swarm/M152/check.py` stays untouched, and M152's
  certificates and controls must still behave as before.

On M154: if M154's single argument at $t=0$ replaces the curve and surface nodes, rows 1-7 lose their place in (N)'s
proof. The format extensions remain what M154's own leaves would need. A side observation for M154: at a type-(i)
pole the C3 leading equation is $h_{FF}+\omega_F+2\omega_G=6+\tfrac32R$ (at $h_F=1$), which is 9 at $R=2$. That is the
profile relation of X78's stationary wall at $B=0$, and of 5(b)'s varying-centre case at $h=1$
(`logarithmic_unbounded.md`: "$h_{FF}=5=9-\omega_F-2\omega_G$"). The curve pole and the $D$-regular surface prime meet
the same C3 face, which favours one argument at $t=0$.
