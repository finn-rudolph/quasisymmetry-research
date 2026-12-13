# Rigidity when all curvature poles are logarithmic

**Theorem K. CLAIM with exact internal checks.** Assume the real
disk hypotheses and algebraic-curvature hypothesis of
[Theorem J](global.md), level at least six. If the degree-one
oscillator is absent and $k$ has no ordinary pole, no tested
defect jet occurs. An ordinary pole means a pole of $k$ anywhere
over $0<|u|<\infty$ on the complex normalization. Ramification,
including over $0,\infty$, is unrestricted. The argument only
needs a real Taylor germ.

Indeed suppose there is a tested jet. By Theorem J and its proof
$q=1$, both the second pair and the third pair of index three are
present, and every place over infinity has divergent spin and
$R=1$. Write $\xi=u^{|w|}$, $J=i\operatorname{sgn}(w)$,
$\delta=D/n$, so $\delta\xi=J\xi$. At each such place
$$
 k=\kappa\xi-p_1+o(1),\qquad T\sim t_0 k,\qquad
 \alpha=t_0^2,\quad L=n p_1/t_0 .
$$
The expansion of $k$ follows from $Dk=Jn(k+p_1+o(1))$. By
$\Delta=-1/2-3\alpha-JB$, $\alpha$ is common to all these places.
In [equation (1)](global.md#2-a-local-identity-for-all-oscillators-at-full-speed)
$t=t_0$, $A=0$. Thus $B_2\ne0$ and $L$ are common, using the last
line for $L$ if $2\alpha+1=0$. The cosine of index two has leading
coefficient $Jn^2 B_2\kappa^2$ in $\xi^2$, and the cosine of index
three has leading coefficient $Jn^3(2t_0 B_2/3)\kappa^3$ in $\xi^3$.
Since the oscillators are Laurent polynomials in $\xi$, we get
common $\kappa^2$ and $t_0\kappa$. In particular $\kappa p_1$ is common.

## A product identity removes all branching

Set
$$
 f=K(1+x^2/n^2)+1/K,\qquad F=f/2,\qquad A=Kx/n,\qquad
 V=K-F+JA,\quad V^*=K-F-JA .
$$
Here $A,F$ are new notation. The star denotes complex conjugation
on real data, sending $\xi$ to $\xi^{-1}$. We have
$$
 V V^*=F^2-1.
$$
All these functions are regular over $0<|\xi|<\infty$ by Section 1
of Theorem J. At infinity Riccati gives
$x=-Jn(1+2t_0/(nk)+O(1/k^2))$. Hence $F=e\xi+O(1)$ with
$e=-2t_0\kappa/n$ common. Rotate $\xi$ to have $e>0$, using the
rotated leading coefficients throughout. At zero use reality.
Consequently $F=a+e(\xi+\xi^{-1})$ for a real constant $a$ by
compactness. The product implies $V^*=F^2/V-1/V=O(1)$ at infinity,
so
$$
 V=v_2\xi^2+v_1\xi+o(\xi),\quad
 v_2=2\kappa^2,\quad v_1=-4\kappa p_1-2e .
$$
Substitution back in the product gives $V^*=e^2/v_2+O(1/\xi)$
there. At zero $V=v_0+O(\xi)$ with $v_0=e^2/\overline{v_2}$. Now
$(V-v_2\xi^2-v_1\xi-v_0)/\xi$ is regular everywhere and vanishes
at infinity. This proves it zero even in the presence of possible
fractional exponents between one and two.

On the whole unit circle $F^2-1=|V|^2\ge0$ and $F\ge1$ somewhere
by the real germ. Thus $a-2e\ge1$. All the zeros of $F^2-1$
are negative real, and $V$ has two of them counted with
multiplicity. Write
$$
 V=\lambda(D_1\xi^2+2e s\xi+B_1),\qquad
 |\lambda|=1,\qquad D_1,B_1,s>0 .
$$
Comparison in the product gives $D_1B_1=e^2$,
$a=s(D_1+B_1)$ and $(s^2-1)(D_1-B_1)^2=1$. Moreover
$$
 L=1+\lambda s,\qquad \alpha=n^2 B_1/(2\lambda).
$$
Reality of $\Delta$ gives $\Im D_0=-3\Im\alpha$, with
$D_0=JB+2b_{02}+\mathrm{pp}$. The imaginary part of
$(2\alpha+1)L=2D_0+9\alpha+1$ is therefore
$(1+s/|\alpha|)\Im\alpha=0$. So $\alpha$ is real,
$\lambda=\pm1$, and $B=c_{21}=0$ by the two leading profile
relations in Theorem J.

## Polynomial pullback

Let $v=(1-\lambda s)/2$, so $v<0$ or $v>1$, and $L=2(1-v)$.
Then $K=F+(V+V^*)/2$ is a real quadratic in $f$, with leading
coefficient $\mu=n^2/(16\alpha)$. Direct differentiation gives
$$
 Kp/n=A+\delta K/2=v\delta f/2,\qquad A^2=K(f-K)-1.
$$
For clarity, these relations imply the following parametrization
as in [X151's quadratic argument](../X151/spin.md#a-quadratic-in-a-sinusoid).
Choose $f_*$ with $dK/df=v/2$. Then $A=-\mu(f-f_*)\delta f$.
Since $(\delta f)^2$ is a polynomial in $f$, the quartic on the
right has a double root at $f_*$. Put $h=K(f_*)$. This gives
$h\ne0$, $f_*=h+1/h$ and $v=h^2/(h^2-1)$. Set $m=\mu(1/h-h)$,
$t=\mu(f-f_*)+v$, $\zeta=-\delta t$. Expanding gives
$$
\begin{gathered}
 \mu^2=m^2v(v-1),\qquad
 \zeta^2=t(1-t)+m,\qquad \mu f=t-v+(1-2v)m,\\
 L_0=t(t-v)-vm,\qquad
 K=L_0/\mu,\quad A=(t-v)\zeta/\mu,\quad
 p/n=-v\zeta/(2L_0),\\
 Y/n=(\delta A-f)/2+1/K-A\,\delta K/(2K).
\end{gathered}
$$
In particular $4m+1>0$ on a nonconstant real arc and $m\ne0$.
The second sine and cosine are now fixed. Since $t$ is a single
sinusoid of mean $1/2$ and amplitude $\sqrt{m+1/4}$, comparison
of the two leading harmonics and reality give
$$
 d=\frac{n^2 B_2}{\mu}\big[(t-1/2)^2-(m+1/4)/2\big],\qquad
 c=\delta d/2.
$$

Substitute these formulas into the original three equations
$Q_2,C_{32},Q_3$. In [pull.py](pull.py) the symbols $g,W,I,B$
stand for $\alpha,nI_2,nI_4,nB_2$ respectively. Use (1) to
express $D_0,\mathrm{pp},nB_2$ and use the leading profile
relations for $\Delta,C_0$. Each numerator after removal of
powers of $L_0$ and clearing the units $\mu,n,16g$ is a polynomial
in $t$ with coefficients in $\mathbb Q[v,m,g,W,I,c_{12}]$.
All coefficients vanish. The degree-five and degree-four
coefficients from $C_{32}$ solve successively for $c_{12},I$
with pivots $16g,-16$. Cancel only powers of $m,v,g,v-1$, all
nonzero. The remaining ideal over the rationals contains
$g(4m+1)$, impossible. See the [exact transcript](pull.txt).
This last check uses just the lower three rows once (1) has been
imposed. No restriction on the degree-three index-one mode or
higher oscillators has been used.

Reproduce from the root

```sh
SW_THREADS=1 SW_MEM_GB=2 swarm/sw run X152 swarm/X152/pull.py
```
