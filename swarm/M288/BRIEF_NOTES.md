# M288 brief notes

**Closest earlier work.**
- M280 (REVIEWING): [E1b](../M280/proofs/B4.5_E1b.md) states R.1–R.6 and proves E1b from them,
  "complete given R.1–R.6". [Expansions §9](../M280/proofs/B4.5_expansions.md#9-what-a-follow-up-mathematics-lane-must-still-expand)
  names the rows as the one open expansion apart from the shear referee.
- X186's referee: [rows.py](../X186/review/rows.py) and [check §3](../X186/review/check.md), the only
  source of the identities. They are exact, with free coefficient derivatives, but there is no step
  list, and $M_0$, $C_4$, $c_s$, $c_w$ exist only inside the script.
- 34's Lean proof: `ZeroJoinHighSystem`/`ZeroJoinHighSlow`, the zero-pairing rows in an abstract
  commutative ring. The style carries over. The content does not (M280, expansions §10).

**What is new.** No mathematics. The lane makes implicit objects explicit, writes step lists, and
writes the hypothesis list of sub-companion R.

**First test** ([brief/sizes.py](brief/sizes.py), [transcript](brief/sizes.txt), 9 s, cores 18-19,
1 GB). It reruns rows.py unchanged (all five assertion blocks pass) and measures every object it
asserts on. After clearing denominators the largest are the constraint (6), 351 terms; the slow
identity, 306; $Pw$, 224; $Pe$, $Xe$, $Ps$, 40–52. The denominators are $\rho^i b^j$ only, plus
$A^2+b^2\rho^2$ (that is, $1+\eta$) in the fast row. Coefficient derivatives have order at most 3.
By hand I also checked E1b Step 3's determinant
$\det(\mathbf r,\mathbf rM_f^2)=\beta((1+\eta)r_d^2+\rho^{-2}r_u^2)$ from rows.py's $M_1$: correct.
So size is no obstacle to `ring`; the cost is in the explicit forms and the bookkeeping.

**Likely failure point.** The conventions, not the algebra. rows.py lets $P$ act on coefficients as
$T$, sets $TA=Tp'=0$, and uses $Td=e-\omega Dd$ and $Xu=s+cB_0Dd$ as definitions, together with the
coordinate metric $\mathrm{diag}(a^2,\rho^2,\ell^2)$ with $\ell=1/(b\rho)$. Each of these must be
matched to what B4.5 supplies. A secondary risk is the $\lambda^{-1}$ bookkeeping in R.1 and R.4
($M_-$, $C_-$): rows.py asserts only degree bounds there.

**Recommendation.** Launch. It is the last unexpanded algebraic input of B4.5 (expansions §9). It
unblocks the statement of sub-companion R and E1b's abstract lemma, so it serves the aim of
formalizing the X186 extension. Changes against the problem as given:
- I added the setting (hypothesis list) as a deliverable, because Lean-ready identities need it.
- I listed the other rows.py-dependent and hand-checked inputs as "on the way" ((4)–(6), (15)–(16),
  transverse degrees, pivots, Step 3, $j_1$). The only other gap in §9 is J2, which needs a referee,
  so it is out of scope.
- I asked for a program independent of rows.py's code path where possible, so that the check is
  not only a rerun.
- I flagged the row-order mismatch between B4.5.md R ($5,\dots,10$) and E1b ($5,\dots,9$).
