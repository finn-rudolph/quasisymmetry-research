# X143 referee review · 12 December 2026

**ACCEPTED for the two stated single-leaf regimes and for fixed-field accumulation.** In particular, on the specified analytic pressure branch, **one sufficiently small QS leaf forces axial symmetry of the field** for bounded analytic harmonic inputs in $|k|\le4$. The bound is uniform even when the inputs and the test pressure are chosen together. This is evidence against examples for [Question 2](../../OPEN_QUESTIONS.md), which remains open in general.

I reviewed the lane at `df48744`. The [independent derivations](review/audit.md) include the disk estimates, pressure correction, shift on the boundary circle and nonlinear argument. My [symbolic check](review/rows.py) uses both force components and direct volume and wedge expansions. It gives **3** at the critical control. No mathematical repair or cluster computation is needed for the lane's claims.

## Verdicts and proposed graph text

The following statements give the scope and evidence for copying. For the input results, use the following common hypotheses.

> In de Lacy–Sato field-line coordinates take the unit circular axis $X_0=e_R$, first jet $X_1=(a_1,-a_2,a_2)$ in the rotating frame, $\zeta=a_1+i a_2=e^{2it}(y_1+i y_2)$, $B\circ X=X_t$, $p(0)=0$ and $\det(X_{y_1},X_t,X_{y_2})=1$. Use Definition 2.2 with zero optional time and curl gauges, and planar harmonic columns $(1,i)c_{N,k,+} e^{ikt}\zeta^N$ and $(1,-i)c_{N,k,-}e^{ikt}\bar\zeta^N$, $N\ge2$, with conjugate pairing. Put $\|c\|_R=\sum_{N,k,\pm}R^N |c_{N,k,\pm}|$. A band limits the inputs only. Use exact nonconstant Boozer QS on the regular nested pressure branch from the axis, at $p=-2s^2$.

1. **Bounded inputs, one leaf — proved, ACCEPTED.** For every $R,M>0$, if $\|c\|_R\le M$ and $|k|\le4$, there is $s_*(R,M)>0$ such that QS at any one $0<s<s_*$ implies $c_{N,k,\pm}=0$ for every $k\ne0$. The field is axisymmetric about the circle's axis on the analytic branch. This includes all complex phases with reality pairing and all bounded axisymmetric controls. The level is the boundary of the inner pressure region with regular intermediate leaves, or a surrounding regular contour in the common small tube. No uniform negative-definiteness constant is required. Evidence in [band4.md](band4.md), [one_radius.md](one_radius.md) §§1–5 and the interpolation in §6, [analytic.md](analytic.md) and [calculation.md](calculation.md).

2. **Small inputs, any fixed finite band — proved, ACCEPTED.** For $R>0$ and fixed integer $K\ge1$ take $|k|\le K$ and omit $c_{N,-2(N+1),+}$ and conjugates. There are $\epsilon_*,s_*>0$ depending on $R,K$ for which $\|c\|_R\le\epsilon_*$ and QS on one $0<s<s_*$ give the same conclusion. The omitted columns are relabelings at their first order. Prolonging such a change may alter higher inputs and their sectors. The result does not assert that arbitrary data can be normalized into this band. Evidence in [one_radius.md](one_radius.md) and the same analytic and physical trace calculations.

3. **Linear estimate and exceptional rows — proved, ACCEPTED.** At the sector-zero background let $r$ be its radius matching the specified pressure. Here $S$ is the residual of verdict 6, $S'_k$ its linearization in sector $k$ with the sector factor removed, and $V_q=\|V\|_{H^q(\mathbb D)}$. For each allowed $k\ne0$ in result 2, the first variation $V$ on the scaled disk obeys
   \[
   \sqrt r\,(\|V\|_{H^p}+r\|V\|_{H^{p+1}})
   \le C\|S'_k\|_{H^{p-1/2}(S^1)},\qquad p>K+10\text{ an integer}.
   \]
   The low-input bound in (1) holds as well. For result 1 with bounded background this still applies for $0<|k|<4$. In $k=-4$, put $u=h_3=r^3 c_{3,-4,+}$ and write $E=\|S'_k\|$, $W_*=V_p+rV_{p+1}$. Then $r|u|\le C(E+r^2 V_p)$ and $W_*\le C(E/\sqrt r+|u|)$, with the reflected bounds for $+4$. In particular these linear maps are injective for sufficiently small $r$. For $\gamma=c_{2,0,-}$ the exceptional upper coefficient is $2-8\gamma$. The label-zero, time-$-4$ row after using both equations at time frequencies $\pm2$ has coefficient $-10+52\gamma$ on $ru$, giving $3$ at $\gamma=1/4$. This includes the full tail. Evidence in [one_radius.md](one_radius.md) (1)–(13), [band4.md](band4.md) (17)–(22) and [corner.py](corner.py).

4. **Analytic input estimate — proved, ACCEPTED.** For fixed $K,R,M$ the banded recursion converges on a common neighborhood with analytic dependence and uniform embedding there. With the resonant quadratic input sufficiently small it gives nested pressure tori on a common smaller tube. For a bounded sector-zero background and nonzero-sector perturbation, use $x=\sum (Ar)^N |c_N|$, and $x_0$ the part with $m=k\pm2N=0$, with $A$ sufficiently large as in [analytic.md](analytic.md). When $Y=x_0/r^2+x/r^{3/2}$ is sufficiently small the physical trace at the matching pressure has nonlinear remainder $O(x_0^2/r^3+x^2/r^2)$ in any fixed angular Sobolev order. The complex scaled majorization and contour estimates are in [analytic.md](analytic.md) §§1–2. The coefficient extraction and quadratic interpolation estimate (15) are in [one_radius.md](one_radius.md) §6.

5. **Accumulation for a fixed analytic germ — proved, ACCEPTED.** Keep the same axis, first jet, unit volume and magnetic-time coordinates, with negative definite quadratic pressure. Allow arbitrary higher analytic coefficients solving the equilibrium equations, without the input gauge, band or smallness restrictions. Regular QS pressure leaves accumulating at the axis force axial symmetry of the physical field. The same holds for accumulation at an interior regular leaf or a QS interval in a connected analytic continuation with regular pressure foliation. A single helicity along the sequence is unnecessary. Evidence in [germs.md](germs.md) and [calculation.md](calculation.md). The induction needs only finitely many analytic relabelings for each jet. The analytic identity on regular leaves transports the interior accumulation test back to the axis.

6. **Physical test and published example — proved, ACCEPTED.** In the original polar label, write $F=|X_t|^2$, $A=X_t\cdot X_\alpha$ on the moving graph, $J=r r_s/\langle r r_s\rangle_\alpha$, $f=1-p$. Near this axis the second time coefficient winds once. The transverse Boozer test reduces to $S=(F_\alpha+vF_t)/i=0$ with $v=((\langle A\rangle_{\alpha,t}-f/2)J-\langle A\rangle_t)/f$. This enforces the constant first-form evaluation as well. A parallel profile is isodynamic by the mean. For each fixed $0<\epsilon\le1$ in the published example, the ninth time coefficient $i\epsilon s^2 e^{2i\alpha}/4+O(s^3)$ violates the winding test at every sufficiently small positive $s$. This rules out even a periodic phase velocity transporting the profiles. Evidence in [calculation.md](calculation.md), [ninth.py](ninth.py), [ninth.txt](ninth.txt) and [BRIEF_REVIEW.md](BRIEF_REVIEW.md).

7. **Finite jets — exact, ACCEPTED.** In the four specified runs of [calculation.md](calculation.md) lines 68–85 the physical trace is evaluated through degree ten, pressure through eleven, and $R,J,v$ through nine. The linear run with both signs in $0,\pm2,\pm4$ gives 1,960 nonzero $S$ coefficients. The axisymmetric control gives $S=T=0$. The mixed and ellipse examples give 764 and 3,962 nonzero $S$ coefficients reaching time $\pm38$ and $\pm56$. I verified the stated first rows, including $4/3$ for the time-zero quadratic column, $2,-2N^2$ for the positive-sign columns at time frequency two, the mixed cancellation and $350/527$ for the ellipse. The additional checks give the input extraction on the tested jets, $4N-16\gamma$ in the next pressure for $2\le N\le8$ at the three controls, and zero trace through $N+1$ on the first-order harmonic relabelings for $2\le N\le6$ at the zero background. Evidence in [laurent.py](laurent.py), [trace.py](trace.py), [corner.py](corner.py) and the six saved outputs below. The exact jet comparisons are separate from the estimates in verdicts 1–5.

No proof obligation remains for these grades. Numerical thresholds, higher bands with large data and finite-radius exclusions would be stronger results.

## Reproduction and proof audit

I read the five proof and calculation files and the four result scripts. I checked the Jacobian orientation, primitive and pressure correction against [de Lacy and Sato, Lemma 2.1, Definition 2.2, Proposition 3.1 and Remark 3.2](https://arxiv.org/pdf/2611.16688#page=4), the coefficient norms against [§5](https://arxiv.org/pdf/2611.16688#page=10), and the quadratic field and cubic pressure against [Appendix A](https://arxiv.org/pdf/2611.16688#page=26). The paper's formal verification uses only zero divergence and curl of the free harmonics. Its example-specific convergence theorem alone would not justify changed inputs. I derived the surface test from the closed forms in [S5 §1](../../rounds/R21/strategy/strategy.tex) and checked the recommendations at lines 326–336, 823–850 and 877–878.

Run `swarm/sw run X143 swarm/X143/review/replay.py` from the root. It copies the four scripts to a temporary directory and checks stdout byte for byte. Two passes matched. The [last pass](review/replay.txt) took 79.36 seconds total on the assigned block.

| Copied command | Seconds | Matched file |
|---|---:|---|
| `ninth.py` | 0.66 | [ninth.txt](ninth.txt) |
| `corner.py` | 0.75 | [corner.txt](corner.txt) |
| `trace.py linear 10` | 15.61 | [linear.txt](linear.txt) |
| `trace.py control 10` | 0.17 | [control.txt](control.txt) |
| `trace.py mixed 10` | 6.31 | [mixed.txt](mixed.txt) |
| `trace.py ellipse 10` | 55.78 | [ellipse.txt](ellipse.txt) |

The key checks are the independent calculations in [review/audit.md](review/audit.md) and `swarm/sw run X143 swarm/X143/review/rows.py` (1.16 seconds, [output](review/rows.txt)). In particular I factored the linearized force into one total rotation derivative plus first derivatives, obtained $\Pi G$ directly from the mean strength, and combined the tangential equation before expanding it. This fixes the sign and direction of the shift $e_l\mapsto4rl e_{l+1}$ on both half-lines. The commutator provides the needed $\sqrt r$ bound in the full boundary norm. The interpolation loss occurs only in a square of the tail. In the bounded theorem $E=O(rW)$ first, then sector addition gives $E_4=O(r^{3/2}W)$, sufficient despite the extra factor of $r$ in (20).

`git ls-files --error-unmatch` confirmed the lane sources, saved results and cited repository context are tracked. My report and checks are left uncommitted for the orchestrator per the referee rules. No changes to the graph.

## Errors and overstatements

I found no error affecting a theorem. The following qualifications matter when quoting the results.

- [calculation.md:28](calculation.md#L28) should specify a monotone reparametrization of the **level** $s$. For a nonlinear change of the planar polar radius itself one must also transform the polar area factor. The code uses the original planar radius or a constant-determinant linear label change, both valid.
- [calculation.md:78](calculation.md#L78) includes inputs through $N=11$. The direct-row statement in the printed degree-ten test applies through $N=10$. All $N=11$ tags have zero displayed $S$ through ten, as [trace.py:145](trace.py#L145) checks. Their direct order-eleven response is outside the run.
- [result.md:3,10](result.md#L3) should travel with the inner-branch qualification of [band4.md:9](band4.md#L9) and the field-symmetry qualification of [result.md:26](result.md#L26). The shell exclusion concerns a field breaking axial symmetry on the connected analytic branch. Symmetric shells exist.

## Relation to the graph

- Verdicts 1–3 are new. The [M45 test](../M45/theorem.md) [4db99d57] uses normal derivatives of QS on the first neighborhood of a torus. Its Solov'ev and exceptional-torus records [1b4e9340, 076c6e13] do not conflict. Here only the surface trace is QS, while the interior solves equilibrium down to the axis. [0b1d2410] asks for rigidity from boundary closeness near equilibria with poloidal field. An input norm and prescribed leading data do not give that topology. Leave it open.
- Verdict 4 is new analytic input control for this recursion. Verdict 5 is new field rigidity for this prescribed analytic germ. [795c032a] concerns regular symmetric points and [121e6f10] a specific finite near-axis pressure hierarchy. Neither gives the single-leaf quantifiers or the induction on all physical jets.
- Verdict 6 agrees with the common-profile screen [91e264cc] and resonant isodynamicity [bde114cd]. The coframe and winding argument is already in S5 and the earlier brief review. The ninth harmonic adds checked evidence for a further family alongside [796115d9, 2e5d241d]. Keep the small-level qualification. The full input theorems use both phase equations and should not be recorded as general weak-QS exclusions.
- Verdict 7 is new finite evidence for the trace, gauges and low rows. Attach it to verdicts 1–3. No existing accepted graph statement needs correction.

## What it answers

The [brief](BRIEF.md) correctly asks for an axis-filling equilibrium, the actual moving level and both phase equations, with discrete rotations allowed. The result surpasses the requested paired even test. It excludes an adjustable one-leaf example in the stated regimes with a common analytic bound and a sufficiently small level. A two-radius continuation has no physical kernel to start from there. The fixed-field argument also excludes a shell or an interior accumulation in the analytic class of verdict 5, even if the smaller near-axis levels were not initially assumed QS. It leaves isolated levels away from the controlled tube, two such isolated levels in the same field, families losing a common analytic bound, other leading data and general smooth equilibria unresolved. Thus [R21](../../rounds/R21/aim.md) gains a class exclusion for 2 and 2.a, with the corresponding restriction on 2.b.

## Tools and techniques

The useful combination is the disk div–curl estimate, the positive commutator for the degree-raising boundary shift and analytic interpolation on the nonlinear remainder. The Taylor-adjusted Poisson inverse reads the low inputs exactly without requiring a Sobolev estimate for all jets. The fixed-field proof separately gives a way to discard gauge jets without assuming convergence of an infinite relabeling.

## Important

Merge verdicts 1–5 with the gauge, analytic bounds and pressure-branch restrictions intact. The critical control is covered. No accepted fact needs withdrawal. The next even sector has a different cancellation.

## Open questions and next steps

1. **Referee corollary, CLAIM for separate checking.** The bounded theorem extends to $|k|\le5$ by including $\pm5$ in the ordinary sectors. The proof at the end of [review/audit.md](review/audit.md) checks the resonances and quadratic products. This would give a common small-radius bound for all $0<\epsilon\le1$ of the published family. The extra band was not claimed by the lane.
2. **Referee calculation, exact, for separate checking.** At $k=-6$ with the degree-two harmonic gauge removed, $\lambda=3,N=4$. After eliminating the rows at time frequencies $\pm2$, the corresponding label-one coefficient of $r h_4$ is $108\gamma-27$, proportional to $2-8\gamma$. It vanishes at the critical control, unlike the coefficient $3$ in sector $-4$. See [review/rows.py](review/rows.py) and the derivation in [review/audit.md](review/audit.md). This gives no kernel. Compute the next label-zero, time-$-6$ row allowing the cubic background and ordinary modes, then check if the nonlinear remainder can be made smaller than the resulting linear bound.
3. Can one control growing sector number, especially the angular derivative estimate for $D^{-1}$ near $2n+k=0$? Can a nonaxisymmetric member have a QS torus at a regular radius outside the uniform small tube? Neither question follows from the finite sections.
