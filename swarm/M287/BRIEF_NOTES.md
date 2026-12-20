# M287 · brief notes

**Closest earlier work.**
* M181 (ACCEPTED): Proposition A, proof §3, for both pairings, written against X155's degree-21
  polynomial; [second_factor.py](../M181/second_factor.py) is the exact expansion (A1).
* M280 (ended, referee running): [B4.4 §5](../M280/proofs/B4.4.md#5-outline-of-b44b-and-b44c-with-the-reuse-of-34)
  maps M181 onto 34's files and estimates 3,000–6,000 lines for "the coefficient tests at nonzero
  pairing". It does not say what those tests are in 34's route. This lane is its follow-up item 2.
* 34's Lean proof (`ZeroJoinHigh*.lean`, 7,208 lines): high modes by failure sequences. Everything
  specific to the join enters through `Uniform.tests`: four coefficients (`J`, `Δ`, `quad`, `obs`)
  `Visible` at every point of the join.

**What is new.** M181 states Proposition A for $a_{21}$; the Lean route needs it as four separate
`Visible` tests, in the jet domain at a point. At zero pairing with varying strength 34 needs only
tangential jets (`View`). At an isodynamic join `H`, and with it `obs`, vanish on the join, so the
lane needs the flux order in the jet domain and analyticity along the join of a leading flux
coefficient. 34's `Join.Trace` is closed under `along T`, not under `along X`. The brief turns
"Proposition A at nonzero pairing" into these four tests plus the setting and the audit of the rest.

**First test.** [brief/obs_order.py](brief/obs_order.py), [output](brief/obs_order.txt), 53 s,
115 MB on cores 18-19. I transcribed 34's `Data.obs` (block, `Row.next`, `Row.minor`) by hand and
evaluated it in exact rational arithmetic. I put $H=\varepsilon h$ and every other coefficient as
$g_0(\ell)+\varepsilon g_1(\ell)$ (random polynomials), took $A_0=3/2$ and, as a control, $A_0=0$,
with two seeds each. All checks passed:
1. the $\varepsilon^0$ and $\varepsilon^1$ coefficients of `obs` vanish, so `obs` has flux order at
   least $2j$;
2. the $\varepsilon^2$ coefficient does not change when all $g_1$ are set to zero, so only the
   join values of the other coefficients enter;
3. the $\varepsilon^2$ coefficient vanishes when $h/J_0$ is constant and is nonzero otherwise, so it
   depends on $h$ through $F_j'$, as M181's $G=\dot F_j$ does.

So 34's `obs` has the structure Proposition A needs at nonzero pairing. Not tested: that its
leading coefficient equals M181's bracket (A1), including the $\pi_0$ term, up to a factor that does
not vanish identically. The data were random and did not satisfy `Data.Identities` or the
isodynamic relations. The comment in `ZeroJoinHighSlow` ("differs from the four-row determinant by
factors that have finite order") was checked only at zero pairing. This identification is the
lane's first task.

**Likely failure point.**
1. The factor between 34's minor and the four-row determinant could vanish identically, or have
   flux order of its own, at nonzero pairing.
2. Analyticity of the leading flux coefficient $\lambda_j$ (or $H_j$) along the join in Lean. X155
   geometry l. 20 gives it by induction with $[X,T]=\ell kT$ and (22), but 34 has no such lemma.
   `MagneticTimeAnalytic` gives only the line and the first derivative of the flow.

The two pivot tests and the first factor look cheap. On the join $\widehat S=-2t(1+\eta)$, and `t`
is a nonflat trace (`Join.turns`). $\beta$ is nonflat because $b^2\beta=N\mathcal H$ and the lines
on the join are not straight (`ZeroJoinHighCurve`).

**Recommendation.** Launch. B4.4c cannot be formalized without it, and the first test removes the
main doubt about reusing 34's route: `obs` has the right flux order and dependence at $A\ne0$. It
serves the round's aim (formalize the extension of X186) and avoids building the degree-21
polynomial in Lean. Against the problem as given, the brief does two things:
* it names the concrete target: `Uniform.tests`, four `Visible` coefficients;
* it adds an audit of the rest of 34's route for $A$-dependence, because M280's claim that it is
  ring-level is from grep.

The lane needs no cluster. M280's referee report did not exist when this brief was written; the
brief tells the lane to read it if present.
