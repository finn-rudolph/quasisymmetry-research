# M181 result · rotation through one isodynamic torus

**Main result (CLAIM, internally checked): at an isodynamic torus of finite transverse order the rotation continues, for zero and for nonzero pairing.** This answers [19da6db2](../../knowledge/graph/19da6db2.md) with yes. It needs a referee before it changes the graph. Proof: [proof.md](proof.md).

## Results

| Result | Evidence | File |
|---|---|---|
| **Theorem 1.** $A(0)=0$: then $j=1$; the line is common (L) and $K=R$ on a collar (R). | CLAIM, internally checked. Uses X155 (ACCEPTED) with its one use of strength variation on the join replaced. | [proof.md §§2, 5](proof.md) |
| **Theorem 2.** $A(0)\ne0$, $j<\infty$: (L) and (R) hold. No condition on resonance, shear or special meridians. | CLAIM, internally checked. New: Propositions A and B. | [proof.md §§3–5](proof.md) |
| **Lemma 1.** X155's ratio is $F_*=\rho\,T\mathcal H/((1+\eta)N\mathcal H)$, $\mathcal H=p+\lvert B\rvert^2/2$: the slope of the level curves of $\mathcal H$ against the flux surfaces, and S6's binormal transversality. | exact on a Solov'ev family ([slope.py](slope.py)); derivation in proof.md §2 | [slope.txt](slope.txt) |
| **Lemma 2.** The leading flux coefficient $F_j$ of $F_*$ at an isodynamic torus is never constant on the meridian (any $A$, any $j<\infty$). | CLAIM (short proof) | proof.md §2 |
| **Proposition A.** $a_{21}$ of X155's angular polynomial has flux order exactly $2j$ at an isodynamic join, any $A(0)$. Leading term of the second factor: $3\dot G^2-2G\ddot G-(2\dot\pi_0+\pi_0^2)G^2$, $G=\dot F_j$, $\pi_0=(\log b^2)^{\cdot}$. | exact for the expansion and the degenerate solutions ([second_factor.py](second_factor.py)); CLAIM for the proposition | [second_factor.txt](second_factor.txt), proof.md §3 |
| **Proposition B.** $A(0)\ne0$, $j<\infty$: every fixed nonzero azimuthal mode of the linearized system is $O(F^{3/2})$. | CLAIM. Row structure exact with $A$ free ([rows.py](rows.py)). | [rows.txt](rows.txt), proof.md §4 |
| X155's determinant $\mathcal D(n)$ on exact jets: degree 21 and the Killing kernel on a Solov'ev equilibrium; $a_{21}$ of order $2j$ on a test reference of order $j=1,2$. | exact (rational arithmetic), independent of the leading-term analysis | [poly_jets.py](poly_jets.py), [poly_jets.txt](poly_jets.txt) |
| On isodynamic jets $\mathcal D(n)\equiv0$: rank 6, kernel the $(w,r)$ plane. The six-variable determinant $\mathcal D_6$ has degree 16 and nonzero top coefficient. | exact at three points of the isodynamic family | poly_jets.txt, [infinite.md §4](infinite.md) |
| Isodynamic fields: $B\mapsto\lambda(\psi)B$ maps equilibria to equilibria. The brief's free profile is this symmetry. | exact (elementary; [defect.py](defect.py) part 3 for the profile ODEs) | [infinite.md §1](infinite.md) |
| Local axisymmetric isodynamic shells exist once one meridian closes. | CLAIM (Cauchy–Kovalevskaya; the closed meridian is numerical, from the brief's script) | infinite.md §1 |
| A rotational side isodynamic to all orders at $T_0$ exists. Its strength varies on every inner torus. | existence CLAIM (Nirenberg–Nishida, scale not written); variation heuristic (leading response exact, [defect.py](defect.py), remainder not estimated) | infinite.md §3 |

Checks run with `swarm/sw run M181 swarm/M181/<script>.py`; each prints `all checks passed`.

## What this says about the structure (heuristic unless marked)

* The obstruction to S6's Carleman estimate and the quantity that drives X155's polynomial are the same function, the slope $F_*$ of $\mathcal H$ against the flux surfaces (Lemma 1, exact). The estimate needs it nonzero. The mode method needs only a finite order of vanishing, because flatness of $K-R$ pays any fixed power of the distance to the torus.
* The slope cannot degenerate at leading order on a closed meridian (Lemma 2). This is one line of periodicity, and it replaces the case analysis of X155 geometry §3.
* In a fixed mode the linearized system has no nonzero solution with zero data on the join when $A(0)\ne0$ and $j<\infty$. Resonance of the join plays no role: the two-point argument (B5) compares the transport of $u$ and of $Xu$ along the meridian with the nonconstant factor $\kappa_j$.
* With X162's theorem: isolated isodynamic tori of finite order do not stop a rotation. A non-rotational continuation must start at a torus whose jets are those of $\lambda(\psi)\times$ a unit-strength Palumbo field, at accumulating isodynamic tori, or on an isodynamic interval.

## What failed or was not done

* Nothing in the lane reaches $j=\infty$. Shown to fail there: the Carleman transversality (flat); X155's polynomial, all of whose coefficients are flat, since $\mathcal D(n)\equiv0$ on isodynamic jets (exact); and (B5) of Proposition B (flat coefficient). (L) is also open there. My hope to use the top even coefficient $a_{20}$ is refuted by the same computation.
* What might still work at $j=\infty$ (heuristic, [infinite.md §4](infinite.md)): the six-variable polynomial $\mathcal D_6$ is nondegenerate on isodynamic jets and should force $\sup|K-R|$ to be beyond all orders in the variation of the strength. The remaining gap is a uniform finite type of the normalized strength profile on $T_s$ as $s\to0^+$, and the resonant modes $n=\pm1$.
* Proposition B is proved for $A(0)\ne0$ only; at $A(0)=0$ X155's own fixed-mode argument is used.
* The remainder estimate for the variation of the strength in infinite.md §3 is not written.

## Unfinished runs, cluster

None. No cluster request.

## Not pursued, and what I would do next

See NOTES.md, "Next steps".
