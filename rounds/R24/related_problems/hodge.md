# Hodge and the pole method

**Assessment.** The project suggests a useful exclusion test in a known approach to Hodge. I see no way to obtain the existence step required by the conjecture.

## Two kinds of rigidity

For a smooth complex projective $X$ and $\alpha\in H^{2p}(X,\mathbb Q)\cap H^{p,p}(X)$, the [Clay problem, Deligne §1](https://www.claymath.org/wp-content/uploads/2022/06/hodge.pdf) asks for a rational combination of codimension-$p$ algebraic cycles with class $\alpha$.

In a smooth projective family over a smooth complex algebraic base, a rational class can be transported locally as a flat section. Requiring it to keep Hodge type imposes analytic conditions on the parameters. [Cattani–Deligne–Kaplan](https://arxiv.org/abs/alg-geom/9402009) prove that the irreducible components of the Hodge locus are algebraic. This controls **where** a class keeps its type. What we still need is a cycle **in the fiber**. Even an isolated locus gives no such construction. Conversely, the class can stay Hodge everywhere. If $b=b_2(X)$, the determinant line $\bigwedge^b H^2(X,\mathbb Q)$ inside $H^{2b}(X^b,\mathbb Q)$ has type $(b,b)$ by Hodge symmetry. Integral monodromy acts on this line by $\pm1$, so a generator is flat after a cover of degree at most two. This is an example of the gap between the two tasks, discussed by [Claire Voisin](https://terrytao.wordpress.com/2026/09/12/the-status-of-the-hodge-conjecture/). Applying differential tests to persistence of its Hodge type imposes no further conditions.

## The closest exact reformulation

Take $\dim X=2p$, a very ample line bundle $L$, and a nonzero primitive middle Hodge class with integral coefficients and nonzero rational image. Clearing denominators is harmless. On the open subset parametrizing smooth sections in the linear system $|L^d|$, the class defines an admissible normal function via Deligne cohomology. Roughly, this is a varying intermediate-Jacobian point attached to the smooth divisors.

The Green–Griffiths approach asks whether for **some** $d$ there must be a boundary point with nonzero rational singularity. For all such data this is equivalent to the rational Hodge conjecture. See [Brosnan–Fang–Nie–Pearlstein, Conjecture 1.2 and Theorem 1.3](https://arxiv.org/pdf/0711.0964#page=2).

The singularity is a local cohomology class measuring whether an extension of local systems splits. It can survive only as a compatibility failure across several directions. Its pullback to **every** one-parameter test disk vanishes over $\mathbb Q$ by [Brosnan–Pearlstein, Theorems 110 and 113](https://arxiv.org/pdf/1701.05527#page=27). This statement concerns the class itself. Asymptotic heights compared across directions can still detect it, as in their [Corollary 13 and §1.1](https://arxiv.org/pdf/1701.05527#page=4).

Here is the linear algebra in a model with two commuting unipotent monodromies. Let their logarithms on $\mathbb Q e+\mathbb Q f$ both be $N$, where $Nf=e$ and $Ne=0$. On a lift $v$ of the quotient generator let the two logarithms take values $e$ and $0$. One shift of $v$ cannot kill both. Along a disk with contact orders $a,b>0$, the combined logarithm kills $v-a f/(a+b)$. Thus each disk splits rationally and the pair does not. This illustration alone makes no geometric realization claim.

The project can retain several independent parameters [at a place](../../../swarm/X162/fields.md) and compare [successive logarithmic terms](../../../swarm/X165/projection.md). In Hodge theory the multi-parameter test itself is already known. A pole of a coordinate, or a logarithm in a period, does not force a nonzero class modulo changes of lift.

## A concrete test on nodal sections

A particularly useful target would be a nodal $Y\in|L^d|$ with $\alpha|_Y\ne0$. A necessary condition is a relation among its vanishing cycles in a nearby smoothing. One must also pair the class from a relation nontrivially with $\alpha$, by [M. Saito, Theorem 1](https://arxiv.org/pdf/0806.1461#page=3). This leads to an exact test that can **discard** candidate degenerations.

Suppose the nodes are $x_1,\ldots,x_m$. In a smoothing $f_t=0$ take the periods around the vanishing spheres of the meromorphic top form

$$
 \frac{\omega}{f_t^p},\qquad
 \omega\in H^0(X,K_X\otimes L^{pd}).
$$

More precisely integrate over small tubes in the complement. At one node in a local trivialization the parameter-dependent Morse lemma gives $f_t=\sum_{j=1}^{2p} z_j^2-s(t)$, with $s(t)\to0$. Set $z=\sqrt{s(t)}\,w$. The numerator volume and denominator both contribute $s(t)^p$. The integral tends to a nonzero constant times the evaluation of $\omega$ at the node, including its coordinate Jacobian. Indeed for unit numerator the simple-pole integral at a smoothing value $u$ is proportional to $u^{p-1}$ by radial scaling on the real sphere. Taking $p-1$ derivatives in $u$ gives the order-$p$ integral times $(p-1)!$, nonzero. This can be done on a fixed tube near $u=1$. Thus a homology relation forces a relation among the point evaluations, with nonzero weights on the same support. This is the easy direction of the nodal defect criterion in [Green–Griffiths, §4.2.4](https://publications.ias.edu/sites/default/files/acycles1%28609%29.pdf#page=18).

Two consequences illustrate the limitations of treating deformation parameters as free.

* For $p\ge2$ and $d$ large, $K_X\otimes L^{(p-1)d}$ is globally generated. If the first-order smoothing parameters of all the nodes are independent in $|L^d|$, evaluation of $L^d$ at the nodes is onto. Multiply by a section of $K_X\otimes L^{(p-1)d}$ nonzero at all those points. Evaluation of $K_X\otimes L^{pd}$ is then onto as well. **Such a nodal section cannot detect $\alpha$.**
* Fix $A$ with $K_X\otimes L^A$ globally generated. Any relation needs support of size at least $pd-A+2$ when $pd\ge A$. On any set of at most $pd-A+1$ points one can separate each point from all the others by multiplying very ample sections, one per excluded point, and filling the remaining degree by sections nonzero at the selected point. This is a necessary bound only.

The remaining problem is to produce a suitably dependent configuration and certify its pairing with an arbitrary prescribed rational class. For the general normal-function approach one could instead force a positive asymptotic height pairing at some boundary intersection on a resolution. Neither existence statement follows from nonconstancy on a compact curve. Both require information that survives rational monodromy and is tied to the chosen class. The project's pole exclusions and exact rank tests can verify supplied local data. They do not supply that global information.
