# M181 brief notes

**Closest earlier work.**

* [X162](../X162/result.md), accepted. Its [geometry §5](../X162/geometry.md#L144) carries a rotation through the angular interval. It needs $d_SF\ne0$ on the joining torus when $A\ne0$. Open question 2 and the last paragraph of its [review](../X162/REVIEW.md#L164) pose this problem, now graph question [19da6db2](../../knowledge/graph/19da6db2.md).
* [S6 App. A](../../rounds/R22/strategy/strategy.tex#L553) with [Q5 §5c](../../rounds/R22/strategy/REVIEW.md#L122) is the $A\ne0$ step. It is a Carleman estimate that needs the binormal transverse to the torus.
* [X155](../X155/REVIEW.md) is the $A=0$ step: modes, a degree-21 angular polynomial and finite order of its top coefficient. That step uses strength variation on the join once: [geometry.md l. 62](../X155/geometry.md#L62), and the same line in the [review, l. 87](../X155/REVIEW.md#L87).

**What is new.** One leaf where the angular hypothesis fails because $|B|$ is constant there. Nothing in the graph or the R23 lanes treats it. A side remark: by [bde114cd](../../knowledge/graph/bde114cd.md), a resonant QS torus with $\nabla p\ne0$ is isodynamic, so such leaves are natural. Next to a rotational side they are not resonant, since $w(0)\ne0$; see (a).

## First test

All claims below are the brief writer's own: internally checked, **CLAIM**.

**(a) Zero pairing is nearly closed.**

* *The order is $j=1$.* Write the rotational side by Grad–Shafranov. If $|B|^2=\Phi(\psi)+O(\xi^2)$ at $T_0$, then on $T_0$ we have $\nabla(p+F/2)=\Pi'\nabla\psi$ with $\Pi=p+\Phi/2$. The $Z$ component of $\nabla_BB=\nabla(p+F/2)$ then gives a first integral along the meridian:
  $$\psi_\rho/\rho+\rho^2\Pi'/2=\mathcal K.$$
  With $|\nabla\psi|^2=\rho^2\Phi-A^2$, the meridian satisfies
  $$\sin\theta=\frac{\rho(\mathcal K-\rho^2\Pi'/2)}{\sqrt{\rho^2\Phi-A^2}}.$$
  At $A(\psi_0)=0$ this is curvature $\propto\rho$. No closed meridian has that, by the area argument of [X155 geometry l. 49](../X155/geometry.md#L49). Hence $j=1$, and line persistence (L) holds.
* *Also $w(0)\ne0$.* This holds at any isodynamic torus of a rotational side. Otherwise $|B|=|A|/\rho$, which is nonconstant on a torus of revolution.
* *Repair of X155.* Line 62 assumes $C_0\ne0$. At an isodynamic join with $A=0$, $g=T\log b=0$, so $F_0\equiv0$ and $C_0=0$. If $F_1=C_1$ were constant, (23) would give $Ng=bC_1k$. Equation (22) with $g\equiv0$ on the join gives $Ng=Tk-tk$. Hence
  $$T(k/\rho)=bC_1\,(k/\rho),$$
  which is linear on the closed meridian. So $k\ne0$ everywhere and $C_1\oint b=0$, giving $k=c\rho$. That is excluded by l. 49. So $F_1$ is nonconstant, $j=1$ and $G=\dot F_1$, and §§3–4 run unchanged. The low modes are even simpler, since $H=0$ on the join and (7) gives $Pe=inku$.
* *Net:* (L) and (R) hold at every isodynamic torus with $A(0)=0$, subject to the lane's check.

**(b) Candidates for high and infinite order with nonzero pairing.** The script is [isodynamic_jets.py](brief/isodynamic_jets.py) and the transcript [isodynamic_jets.txt](brief/isodynamic_jets.txt). Their sha256 are `5c74c08a…a2fe3ef` and `8d14aca8…be114367`.

* *Reduction.* For $|B|^2=\Phi(\psi)$ to all orders, GS plus the eikonal equation gives
  $$\psi_\rho=\rho(\mathcal K-\rho^2P/2),\qquad \psi_Z^2=c(\rho^2),\qquad P=\Pi'.$$
  Here $c$ is a cubic. Integrability is a polynomial in $\rho^2$ whose three coefficients are three profile ODEs (E0)–(E2) for $\Phi,A^2,P,\mathcal K$. This was checked symbolically. Closure of the up–down symmetric level curves is $I=\mathcal K E_0-\tfrac P2E_1=0$, with $E_k=\int x^k\,dx/\sqrt c$.
* *Numerical meridians.* With $\Phi=A^2=1$ the grid produced 24 candidates for closed $j\ge2$ meridians. One example is $\mathcal K=1.9$, $P=1.0627$, $\rho\in[1.48,2.30]$.
* *Proposed propagation of closure.* The writer conjectures that $dI/d\psi=0$ identically along (E0)–(E2). Numerical values were close to zero even off the closure set. Check the following proposed argument. Integrability gives $\partial_\psi(f/g)=-\partial_\rho(1/g)$, and the finite-part integral between the simple roots vanishes. So $\Phi(\psi)$ stays free.
* *Candidate local isodynamic shells.* With $\Phi'=0.3$, the finite-difference checks at $h=10^{-3},5\cdot10^{-4},2.5\cdot10^{-4}$ give absolute Grad–Shafranov residuals of $3.5\cdot10^{-6},8.7\cdot10^{-7},2.2\cdot10^{-7}$ and absolute $F-\Phi(\psi)$ residuals of $1.24\cdot10^{-6},3.10\cdot10^{-7},7.76\cdot10^{-8}$, respectively. This is consistent with second-order convergence. Exact existence still needs a proof, including closure and the behavior at the turning points. That bears on the local version of [5057053f](../../knowledge/graph/5057053f.md). They cannot reach a regular axis ([bde114cd](../../knowledge/graph/bde114cd.md)). I did not check the literature: Palumbo-type shells may be known.
* *What the test shows.* $j=\infty$ appears formally plausible on the rotational side when $A\ne0$. It is not known whether a side can be flat isodynamic at $T_0$ while $F$ varies on every inner torus. That is an elliptic Cauchy problem with flat profile changes. A Fourier heuristic on a thin collar suggests yes.

**Likely failure point.** The case $A(0)\ne0$, $j<\infty$. S6's estimate is characteristic at $T_0$. Extending X155 needs new fixed-mode limits, since $m\ne A'I'$ and the $u$ terms in $Pe$ and $Ps_0$ survive. It also needs the finite flux order of both factors of $a_{21}$ with $A\ne0$ and $F_*=O(\xi^j)$. The extra $O(1)$ terms in (20) can cancel the Wronskian $3\dot G^2-2G\ddot G$ on special meridians. [X155's review](../X155/REVIEW.md#L171) notes total degeneration for a local nonperiodic germ. A complete $A\ne0$ version of X155 in 4 h is ambitious; X155 itself was a 5 h lane for $A=0$. A sharp conditional result or obstruction is the realistic floor.

**Recommendation: launch.**

* *Why.* The user asked for it. The problem is well posed and not solved elsewhere. It marks the exact scope of X162's theorem, which fits R23's "broader context" aim.
* *Changes against the problem as given.*
  * The pairing split is made first-class. Graph question 19da6db2 assumes nonzero pairing. X155 assumes nonconstant strength at the join. Removing that hypothesis at zero pairing requires a new argument.
  * $j=\infty$ has numerical motivation and needs a separate assessment.
  * The brief points to $F_*\propto T\log|B|^2$ in X155 as where $j$ enters.
  * X162's suggested Carleman test is kept as one route, not prescribed.
* *If the lane succeeds.* Counterexamples can live only at $j=\infty$: a flatly glued non-rotational QS shell, i.e. the interior-shell question [3899a3d5](../../knowledge/graph/3899a3d5.md). They can also live among accumulating isodynamic tori. Neither is new ground.

**Environment.** The initial attempt with `swarm/sw run` failed in the writer’s sandbox because `.venv/bin/python` links into `~/.local/share/uv`, which the sandbox hides. I ran the test with the system `python3` (3.14) and the venv's pure-Python mpmath and sympy, pinned with `taskset -c 12-15`, capped by `prlimit --as=2 GB` and `timeout`. Command:

```sh
PYTHONNOUSERSITE=1 PYTHONPATH=$PWD/.venv/lib/python3.12/site-packages taskset -c 12-15 prlimit --as=2147483648 python3 swarm/M181/brief/isodynamic_jets.py
```

ORCH subsequently installed and tested a sandbox-local copy of the project interpreter. The lane should use `swarm/sw run` normally.
