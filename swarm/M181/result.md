# M181 result · rotation through one isodynamic torus

**Main result (CLAIM, internally checked): at an isodynamic torus of finite transverse order the rotation continues, for zero and for nonzero pairing.** This answers [19da6db2](../../knowledge/graph/19da6db2.md) with yes. It needs a referee before it changes the graph. Proof: [proof.md](proof.md).

**At infinite order** (L) is open. (R) is reduced to a band of azimuthal modes: every fixed mode is controlled for every order (Proposition B), a departure from the rotation must be beyond all orders in the variation of the strength along the tori (Proposition C), and (R) holds when the strength profile of the nearby tori, normalized by its maximum on each torus, has tangential derivatives that are bounded or grow at most like a small power of the inverse distance to the isodynamic torus (Theorem D, in outline). All CLAIMs, internally checked only. Details: [infinite.md](infinite.md).

## Results

| Result | Evidence | File |
|---|---|---|
| **Theorem 1.** $A(0)=0$: then $j=1$; the line is common (L) and $K=R$ on a collar (R). | CLAIM, internally checked. Uses X155 (ACCEPTED) with its one use of strength variation on the join replaced. | [proof.md §§2, 5](proof.md) |
| **Theorem 2.** $A(0)\ne0$, $j<\infty$: (L) and (R) hold. No condition on resonance, shear or special meridians. | CLAIM, internally checked. New: Propositions A and B. | [proof.md §§3–5](proof.md) |
| **Lemma 1.** X155's ratio is $F_*=\rho\,T\mathcal H/((1+\eta)N\mathcal H)$, $\mathcal H=p+\lvert B\rvert^2/2$: the slope of the level curves of $\mathcal H$ against the flux surfaces, and S6's binormal transversality. | exact on a Solov'ev family ([slope.py](slope.py)); derivation in proof.md §2 | [slope.txt](slope.txt) |
| **Lemma 2.** The leading flux coefficient $F_j$ of $F_*$ at an isodynamic torus is never constant on the meridian (any $A$, any $j<\infty$). | CLAIM (short proof) | proof.md §2 |
| **Proposition A.** $a_{21}$ of X155's angular polynomial has flux order exactly $2j$ at an isodynamic join, any $A(0)$. Leading term of the second factor: $3\dot G^2-2G\ddot G-(2\dot\pi_0+\pi_0^2)G^2$, $G=\dot F_j$, $\pi_0=(\log b^2)^{\cdot}$. | exact for the expansion and the degenerate solutions ([second_factor.py](second_factor.py)); CLAIM for the proposition | [second_factor.txt](second_factor.txt), proof.md §3 |
| **Proposition B.** $A(0)\ne0$, **every $j$, also $j=\infty$**: every fixed nonzero azimuthal mode of $K-R$ is $O(F^{3/2-\tau})$. No resonance condition. | CLAIM, internally checked. Row structure exact with $A$ free ([rows.py](rows.py), items 1–6). | [rows.txt](rows.txt), proof.md §4 |
| X155's determinant $\mathcal D(n)$ on exact jets: degree 21 and the Killing kernel on a Solov'ev equilibrium; $a_{21}$ of order $2j$ on a test reference of order $j=1,2$. | exact (rational arithmetic), independent of the leading-term analysis | [poly_jets.py](poly_jets.py), [poly_jets.txt](poly_jets.txt) |
| On isodynamic jets $\mathcal D(n)\equiv0$: rank 6, kernel the $(w,r)$ plane. Also with a flux factor $\lambda(\psi)$, $\lambda'\ne0$. | exact at three points of the isodynamic family, at one of them also with the flux factor | poly_jets.txt, [d6_general.txt](d6_general.txt) |
| The columns of $w$ and $r$ in the rows $\mathsf C_i$ are $(T+p_u)^iH$ and a combination of $H,\dots,T^{i-1}H$, for every reference. So $\mathcal D$ is bilinear in the tangential jets of $H=\rho\,T\lvert B_*\rvert^2/(2b^2)$. | exact (symbolic) for the entries of the recursion; the bilinear statement follows by expansion along two columns. Its quadratic scaling is confirmed in exact arithmetic on one reference with $H=O(\xi)$: all $a_i(\xi)/a_i(\xi/2)$, $i=3,\dots,21$, tend to 4 | [wr_columns.py](wr_columns.py), [wr_columns.txt](wr_columns.txt), [bilinear_check.py](bilinear_check.py), [bilinear_check.txt](bilinear_check.txt) |
| **Lemma 6.** For every reference $\mathcal D_6$ (rows $\mathsf C_0..\mathsf C_5$ on $y,d,u,e,s,h$) has degree at most 16 and top coefficient $J^2I'\det(\mathrm{fast})\,\mathsf K$, $\mathsf K$ the first factor of X155's $a_{21}$. So it has finite order at every point of an isodynamic join. | proved from X155's exact rows (weights, $\mathsf C^5M_1=0$); formula exact at three points, ratio 1 ([n6.py](n6.py)); degree 16 also on two more references ([d6_general.py](d6_general.py)) | [n6.txt](n6.txt), [d6_general.txt](d6_general.txt), [infinite.md §4](infinite.md) |
| X155's factorization, exactly: $a_{21}=\det(M_f)^3\,\mathsf K\,\det_{\rm slow}$ and $\det_{\rm slow}=\pm J^4I'^6\,\mathfrak d$, $\mathfrak d$ the closed form of second_factor.py part B. So $a_{21}=\pm a^{(6)}_{16}\det(M_f)^2J^2I'^5\,\mathfrak d$. | exact (ratio $\pm1$) on Solov'ev and on the test reference | [factor_check.py](factor_check.py), [factor_check.txt](factor_check.txt) |
| **Proposition C.** $j$ arbitrary, common line, $A(0)\ne0$: $\sup_{D_\epsilon}\lvert K-R\rvert\le C_N(\sup_{D_\epsilon}\lvert H\rvert)^N$ for every $N$. In particular $K=R$ where the rotational reference is isodynamic. | CLAIM, internally checked (uses Lemma 6, Proposition B and X155 continuation §4) | infinite.md §4 |
| Relative finite type (RFT) of the reference gives (R) at $j=\infty$. | CLAIM, conditional; (RFT) is not known | infinite.md §4 |
| **Lemma 5.** A periodic $\mathcal G$ that is not of one sign has $\sup\lvert3\dot{\mathcal G}^2-2\mathcal G\ddot{\mathcal G}-q\mathcal G^2\rvert\ge c_0\sup\lvert\mathcal G\rvert^2$. So the second factor of $a_{21}$ has a good point on every meridian, without finite type. | proved (elementary) | infinite.md §4 |
| **Proposition D, Theorem D.** $j=\infty$, common line, assumption (G) ($a^{(6)}_{16}$ without zero on the join). With $\mathsf R(\xi)$ the ratio of $\sum_{k\le7}\sup\lvert T^kH\rvert$ to $\sup\lvert H\rvert$ on the meridian $\xi$: the modes $\lvert n\rvert\ge C_1\mathsf R^2$ are negligible, and $\mathsf R(\xi)\le C\xi^{-1/3+\kappa}$ gives $K=R$; in particular when the profile has a regular shape, (RS). Open: the band $c\,\epsilon^{-2/3}\le\lvert n\rvert\le C_1\mathsf R(\epsilon)^2$. $\mathsf R$ is not a frequency (about $\nu^7$ for a profile of one frequency $\nu$), and both ends of the band are crude. | CLAIM in outline (Lemmas 7, 8; estimates stated, not written line by line) | infinite.md §4 |
| Isodynamic fields: $B\mapsto\lambda(\psi)B$ maps equilibria to equilibria. The brief's free profile is this symmetry. | exact (elementary; [defect.py](defect.py) part 3 for the profile ODEs) | [infinite.md §1](infinite.md) |
| Local axisymmetric isodynamic shells exist once one meridian closes. | CLAIM (Cauchy–Kovalevskaya; the closed meridian is numerical, from the brief's script) | infinite.md §1 |
| A rotational side isodynamic to all orders at $T_0$ exists. Its strength varies on every inner torus. | existence CLAIM (Nirenberg–Nishida, scale not written); variation heuristic (leading response exact, [defect.py](defect.py), remainder not estimated) | infinite.md §3 |

Checks run with `swarm/sw run M181 swarm/M181/<script>.py`. Each script exits 3 if a check fails; all eleven (`second_factor`, `rows`, `slope`, `defect`, `poly_jets`, `wr_columns`, `d6_general`, `n6`, `factor_check`, `bilinear_check`, `weights_check`) ended with status 0 and their `.txt` outputs are committed. `weights_check` is bookkeeping only: it recomputes the exponents of $\sqrt n$ in the remark on the dependence on $n$ from the degrees in rows.txt.

## What this says about the structure (heuristic unless marked)

* The obstruction to S6's Carleman estimate and the quantity that drives X155's polynomial are the same function, the slope $F_*$ of $\mathcal H$ against the flux surfaces (Lemma 1, exact). The estimate needs it nonzero. The polynomial needs only a finite order of vanishing, because flatness of $K-R$ pays any fixed power of the distance to the torus.
* The slope cannot degenerate at leading order on a closed meridian (Lemma 2). This is one line of periodicity, and it replaces the case analysis of X155 geometry §3.
* A fixed mode needs no order at all. On each meridian $u$ and $h$ are slaved to $(y,d,e,Pe)$ by one row taken at the maximum and at the minimum of $H$, and these four fields solve a closed linear system across the tori (Proposition B). Resonance of the join plays no role.
* X155's polynomial is exactly bilinear in the tangential jets of $H$. This is why it vanishes on isodynamic jets and has order $2j$ at finite order. Its first factor is the top coefficient of the six-variable determinant (Lemma 6, exact), which does not see $H$; the second factor carries the two unobserved fields $w,r$.
* With X162's theorem: isolated isodynamic tori of finite order do not stop a rotation. A non-rotational continuation must start at a torus whose jets are those of $\lambda(\psi)\times$ a unit-strength Palumbo field, at accumulating isodynamic tori, or on an isodynamic interval.

## What failed or was not done

* **(L) at $j=\infty$:** no method. Every combination of the joint Boozer angle fields satisfies the angular identities to infinite order on $T_0$.
* **(R) at $j=\infty$:** not proved in general. Shown to fail for the high modes in general: the Carleman transversality (flat); X155's polynomial, since $\mathcal D(n)\equiv0$ on isodynamic jets (exact); summing Proposition B over $n$ (its transverse Gronwall factor is $\exp(Cn^a\xi)$ and is real: the transverse rows act on the fast variables like a heat operator with both signs). My hope to use the top even coefficient $a_{20}$ is refuted by the same computation.
* Theorem D is an outline. Checked by hand only: the form of Lemma 5 for the exact second determinant, the transport Lemma 7 and the dependence on $n$ of Proposition B. Assumption (G) is not removed. The band $c\,\epsilon^{-2/3}\le|n|\le C_1\mathsf R(\epsilon)^2$ is open: neither the transverse Gronwall estimate nor the polynomial reaches it. The lower end was $\epsilon^{-1/3}$ until 12:50 and moved by weighting the fields with powers of $\sqrt n$ in the Gronwall step (proof.md §4, last remark; the exponents are recomputed from rows.txt by [weights_check.py](weights_check.py), the estimates (M1)–(M4) with their powers of $n$ are checked by hand only). The sharper upper end $C\mathsf N^6$ in terms of the frequency $\mathsf N$ of the profile is counted by hand and not checked.
* Proposition B is for $A(0)\ne0$ only; at $A(0)=0$ X155's own fixed-mode argument is used.
* An earlier version of Proposition B (commit `525f449`, a bootstrap in powers of $\xi$ with an interpolation inequality) needed $j<\infty$. It is replaced, not repaired; I did not find an error in it.
* The remainder estimate for the variation of the strength in infinite.md §3 is not written.

## Unfinished runs, cluster

None. No cluster request.

## Not pursued, and what I would do next

See [NOTES.md](NOTES.md), "Next steps".
