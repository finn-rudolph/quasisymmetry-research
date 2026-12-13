# How far the force-free argument lowers the disk order

**CLAIM, internally checked.** This sharpening uses subarguments from accepted proofs at their actual orders. It is separate from the [accepted pressure audit](audit.md), which can use all ten equations. The exact [controls](controls.md) do not need this transfer of scope.

Use the smooth definite disk of [the audit §3](audit.md#3-the-definite-case-and-all-rational-plateaus) with $n\ne0$ or its real axial germ problem, mean gauge, $c_{03}=0$, arbitrary common real profiles. P5 here means Riccati and
$$
 Q_2=C_{32}=Q_3=C_{42}=C_{43}=Q_4=0
$$
as identities in arclength. Use actual transported additions with both phases in every allowed degree through three. In the presence of any such addition take the initial rational plateau with zero transform derivatives, as established in the smooth geometry. In its absence allow arbitrary shear. Write $p_\psi=\mathrm{pp}+\mathrm{pp2}(2\psi)+\cdots$ for physical pressure.

1. At any real Taylor germ a first transported pair is impossible already at P5. If the first pair vanishes and the second is active, the only geometry is the matching conic of [controls.md](controls.md) with the displayed quadratic pair. Both cubic pairs vanish. This statement allows arbitrary pressure coefficients.
2. On a connected smooth arc with $\mathrm{pp}=\mathrm{pp2}=0$, P5 alone forces $k,\tau,\sigma$ constant and no transported terms through degree three. In particular this suffices on the force-free definite disk before imposing closure.
3. On a connected smooth arc with just $\mathrm{pp}=0$, the only nonconstant P5 data up to reflection and phase have the **four** sets of intrinsic parameters in [the table](controls.md#exact-root-count-and-lifting), two particular and two quadratic. None can close. Hence the same circle conclusion on a closed axis already follows for a definite disk with vanishing axial pressure slope, even if pressure changes elsewhere.

A statement about a moving Taylor germ means equality of its formal series. Extension along a smooth arc is justified below. No convergence of a transverse series is used.

## Separating the field cases

For an active first or second pair put
$$
 u=e^{il/g},\quad w=ng\in\mathbb Q^*,\quad K=k^2,\quad
 P=D\log k,\quad X=-n\sigma,\quad p=P+X,\quad
 T=\tau-I_2,\quad Y=T+n/K,\quad G=p^2+Y^2 .
$$
Here $p$ is an axial component. The field is $\mathcal F=\mathbb C\langle k,X,p,Y,u\rangle_D$ in fractions of real-point Taylor series with complex constants. [X152 D](../X152/algebraic.md), [referee](../X152/REVIEW.md#L35) uses only P4 for these active degrees. The curvature series is nonconstant and $u$ is algebraic over the differential field of $k$. Dependence of $k,Dk$ would imply dependence of $k,u$ by separable differentiation.

First suppose $k,u$ independent. Then $G\ne0$, since otherwise reality gives $p=Y=0$, and the Riccati equation gives $D^2k=n^2(k^{-3}-k)$ and a first integral $(Dk)^2+n^2(k^2+k^{-2})$, contradicting independence of $k,Dk$.

* With a first pair [X160](../X160/REVIEW.md#L5) gives the upper bound two on transcendence degree **at P5**. Independence gives the lower bound and hence precisely the input of [X161's four-row theorem](../X161/REVIEW.md#L11) by the field check in [the audit](audit.md#3-the-definite-case-and-all-rational-plateaus). This is impossible. In particular X161's intermediate conclusion of dimension one at P5 is enough here.
* For a second pair without a first, we can enter [X159 B](../X159/bounded.md#L13) without appealing to X152 R. Here are the precise substitutions in that proof. [X152 F,G](../X152/REVIEW.md#L65) give dimension two or three at P5, with $k,X,u$ independent together in dimension three. In dimension two the [proof of S part 1](../X152/transcendental.md#proof-of-1) starts with independent $k,u$ and uses Riccati and G §§1–3. It gives independence of $k,X$ and either a tilt pole or $X\to\lambda-jn/K$, $p$ divergent, $Y/p\to j$, $j^2=-1$ over the clock end with generic $k$. In fact if $p,X$ stayed bounded, the derivation would preserve orders and Riccati would bound $Y$, contradicting the growing oscillator. For bounded $X$ the nonisotropic limit is excluded by G, and algebraicity of $X$ over $k$ would force a nonreal derivative in a real germ. The proof of S part 2 if used involves the ordinary zero test of M through weight loss six, on P5 rows. In dimension three use [T](../X152/vertical.md). The [signed estimates U](../X152/signed.md) apply in the same bounded charts, with the exceptional shift handled in B itself. This gives exactly the starting cases of X159. The remaining [proof of X159](../X159/theorem.md#L56) uses only Riccati and $Q_2,C_{32},Q_3,C_{43}$ after these reductions, as [specified there](../X159/theorem.md#L115). The cubic terms in the last row are retained. This excludes the independent case for the second pair as well.

This leaves algebraicity of $k$ over $\mathbb C(u)$. D puts all the other states on the same compact normalization after a finite extension, including the fractional clock powers. Algebraic formal series converge locally, so the real germ supplies its conjugation involution. We need to inspect the actual use of P6 inside [X152 R](../X152/theorem.md). Applying R itself would be invalid.

## Logarithmic and ordinary places at P5

All places over $u=0,\infty$ are curvature poles by [H](../X152/vanish.md) at P4. Over infinity use $K\sim z_0u^m$, $m>0$, $J=\lim\sigma=\pm i$, $R=im/(2Jw)$ in the X152 convention. Use conjugation at zero. A present real pair has a nonzero growing component at either end.

* If $T$ is bounded, [B1](../X152/fourier.md#L37) at P5 already excludes a first pair. With a second pair the boundedness of the scaled second components $K^{-1}(c,d)$ in [the proof](../X152/fourier.md#L124) implies $1/|R|\le1$. Thus B1 gives $R=1$, $T=O(K^{-1})$ and no cubic index three. In particular its $R=3/4,1/2$ alternatives require no P6 test here. The speed equation of [B1](../X152/fourier.md#L150) gives $\Delta=b_{02}-b_{20}=-1/2$ and $b_{11}=0$. The $h^2$ comparison of $Q_3+6n C_{32}$ in [I §4](../X152/poles.md#L245), $h=1/K$, gives $C_0=c_{30}-c_{12}=J c_{21}+1/6$, hence $c_{21}=0$. This comparison precedes the $h^3$ P6 tests. Only the first-order corrections to bounded data can contribute after the common factor $h$ there.
* If $T$ diverges, use [C](../X152/spin.md#L18) and [I §§1–3](../X152/poles.md#L20). I explicitly isolates the two parts needing level six. The slow $R=3/4$ option fails in $C_{43}$. The four special divergent residues at $3/4,2/3,7/16,-1$ in the [last table](../X152/poles.md#L181) fail in $C_{42}$. The remaining $2/3$ with $t^2=-1$ has no pair through three, contrary to the premise. This leaves $R=1$, $T\sim tk$, $\alpha=t^2\ne0$, $\Delta=-1/2-3\alpha-Jb_{11}$ and $C_0=Jc_{21}+(58\alpha^2+8\alpha+1)/6$.

The two types cannot coexist by $\Delta,b_{11}$. This is the key to the order reduction. In the bounded type P6 will be replaced by a direct scalar check. In the divergent type the exclusion of bounded poles has already been supplied by the nonzero modes and the shared profiles.

At ordinary places $0<|u|<\infty$ all oscillators and their derivatives stay bounded. The computations in [J §1](../X152/global.md#L26) without the first pair and [M](../X152/firstplaces.md#L35) with it use the six reduced P5 rows $Q,C,M,N,A_{42},\mathcal B$ and derivatives. These are precisely the reductions checked in [X151 §2](../X151/REVIEW.md#L19). In particular the ordinary zero, finite unit and unbounded tests use the weights of X87 and X151 D,C,E,H with the oscillator changes recorded there. At a curvature pole $D\log k$ has a pole since $Du$ is a unit and the logarithmic derivative of the local Puiseux leading power is singular. There is no ordinary all-bounded curvature pole. Only the early fast comparisons of [X151 I](../X151/affine.md) are needed, through weights two and five in $M,N$. See [J](../X152/global.md#L107), [M](../X152/firstplaces.md#L244) and [X151 P](../X151/level5.md#L47) for the separation from the P6 all-bounded exclusion. The altered ordinary tests in M include the six-row pole calculation and allow the exceptional profiles for $f=K(1+X^2/n^2)+1/K$.

## The two divergent cases

At divergent full speed the identity [(1) of J](../X152/global.md#L125) uses $Q,C,M,N$ and the fractional tests there. It includes both early pairs and all cubic contributions. In particular the leading second and index-three amplitudes satisfy $F=2t B_2/3$ in that notation.

1. Suppose the first pair is absent. The second and the index-three cubic are now both present, so $q=1$. With no ordinary curvature pole these are exactly the starting conditions after the appeal to J in [K](../X152/sinusoid.md#L12). From there the product argument uses ordinary regularity, (1) and the lower three pulled rows, giving the contradiction $t^2(4m_*+1)=0$ with $4m_*+1>0$ in K's notation. With an ordinary curvature pole enter [L §1](../X152/mixed.md#L13) directly with the same two modes and divergent full speed at all logarithmic poles. The ordinary computations, the combination using $N,M,A_{42}$, and the logarithmic lifts use only the six reduced rows, as specified in [L's last check](../X152/mixed.md#L175). Both ordinary types fail. The original higher-level premise of K and L supplied the starting dichotomy via J, which we have already obtained here.
2. Suppose the first pair is present. In [X152 N](../X152/ordinaryfirst.md#L11) the initial invocation of L only selects this case. The ordinary bounds of M and divergent full speed give its remaining inputs. Its two lifts and residue comparison use the same six rows. In particular $M_5$ and $H_5$ in [the elimination](../X152/ordinaryfirst.md#L110) designate orders in a Laurent expansion. The ordinary curvature poles are excluded. [P](../X152/branch.md) makes $L=np_1/t$ common, using (1) and $Q,C,M,N$ in the exception. At $\mathrm{pp}=0$ that exception $t^2=-1,B_2=0$ already contradicts (1), since $D_0=10/3$ forces $24+18\mathrm{pp}=0$. [Q](../X152/exception.md) handles the two failures of regularity of $f$ by the same lower-row lifts. Now [O](../X152/regular.md) applies. Its product formulas require just these hypotheses, and the two polynomial tests use [the reduced $Q,C$](../X152/regular.md#L84) and [the reduced $Q,C,M$](../X152/regular.md#L129), respectively. Thus the phrase about orders through six in its introduction requires no sixth disk level here. This is the contradiction with the first pair.

These uses retain the original real-profile assumptions and complex local places of [the X152 review](../X152/REVIEW.md#L40). They do not transfer unforced equations to a forced chart.

## Bounded type with a second pair

The profile comparisons in [J §3](../X152/global.md#L191) now exclude every ordinary curvature pole by $\Delta=-1/2,C_0=1/6$ and $b_{11}=c_{21}=0$. Both $f$ and $G$ are regular everywhere by J §1 and B1. Here $\sigma-J=O(1/K)$ also follows directly from Riccati at $R=1$ with $T=O(1/K)$. Thus $f=2A$, $A>1$ by nonconstant real $K$, and $G$ is constant. For $b=KX/n$, $v=KP/b$,
$$
 b^2=2AK-K^2-1,\qquad
 p=b(v+n)/K,\qquad Y=(1-AK)(v+n)/K,\qquad
 G=(A^2-1)(v+n)^2 .
$$
Indeed $b$ cannot be identically zero for moving $K$ and the identities follow by differentiation and Riccati. Hence $v$ is constant, equal to $-n$ from the logarithmic limit. This is the [conic deduction before the final use of P6](../X152/global.md#L210). In particular $p=Y=0$ and the solution is exactly the geometry in [controls.md](controls.md). Those formulas analytically continue along the real line. Shifting $l$ by $\pi/|n|$ fixes the geometry and the second pair, but negates both possible cubic pairs. In the last rows the cubics occur only linearly. The change in $5C_{43}$ is $3c_3-a_3$ in [X152's convention](../X152/REVIEW.md#L15). The two frequencies are distinct, hence both pairs vanish. This leaves precisely the matched scalar P5 tests of [controls.md](controls.md). It is essential to stop before the P6 projection in X152 A, which would exclude even the two real P5 examples.

On a smooth arc the same argument at **each** real Taylor germ gives $p=Y=0$ everywhere, hence $D^2 k=n^2(k^{-3}-k)$ throughout. Uniqueness gives a single conic on the arc. There is no assumption of analytic continuation across arbitrary smooth data.

## The three zero-jet tests

If neither early pair occurs, [X158 T and S](../X158/REVIEW.md#L688) exclude all cubic transport at P5 when $\mathrm{pp}=0$. The only real active geometry would need $0.1794<\mathrm{pp}<0.1795$. In the remaining particular case [X151 P with X153](../X151/REVIEW.md#L45) leaves two moving geometries, with
$$
 K=A+\sqrt{A^2-1}\cos(2\omega(l-l_0)),\quad
 \sigma=P/\omega,\quad
 \tau=I_2+(1-a)A\omega-\omega/K,\quad n=a\omega,\quad a=1,2 .
$$
This classification includes smooth arcs and prevents gluing at the turns. The constant-curvature case is [X85](../X85/constant_curvature.md). The third geometry to test is the matched quadratic at $a=1$.

Here is a short direct obstruction for $\mathrm{pp}=\mathrm{pp2}=0$, with no spatial input. [check5.py](check5.py) calls the [X151 referee's exporter](../X151/review/curl.py) for the two particular cases, leaving shear and the cubic phase free. Use Laurent powers of $k$ and powers zero and one of $Dk$ with $(Dk)^2=\omega^2(2A-k^2-k^{-2})$ and simple quartic roots. All 13 solved pivots are nonzero rational monomials in $A,\omega$. Write $I_2=\omega(r+(a-1)A)$, $x=\omega^2$. After the pivots $Q_2[0,0]$ up to a unit is
$$
 2(A^2-1)r^2x-A+4r\quad (a=1),\qquad
 4(A^2-1)(r^2+1)x-A+2r\quad (a=2).
$$
In the matched case the solved $\mathrm{pp}$ gives the first guard again. Thus $r\ne0$ for $a=1$ and $r^2+1>0$ for $a=2$. For each row below strip the lowest power of $\omega$, substitute $x$ from this guard and clear only nonvanishing denominators. In the matched case use the solved $\mathrm{pp2}$ and the remaining rows of [the quadratic calculation](controls.md), multiplying each by $A^6\omega^8$ first. Its second index counts powers of $\sigma$ instead of $Dk$.

| Geometry | Rows in order | Monic gcd |
|---|---|---|
| Particular $a=1$ | $C_{42}[0,0],Q_4[-4,0],Q_4[-2,0],Q_4[0,0]$ | $A^7(A^2-1)^2$ |
| Particular $a=2$ | $Q_3[0,0],C_{42}[0,0],Q_4[-2,0],Q_4[0,0]$ | $A(A^2-1)^2(A^2+4)^2$ |
| Matched quadratic | $\mathrm{pp2},Q_4[-4,0],C_{43}[2,1]$ | $A^{52}(A^2-1)^2$ |

The gcd is over $\mathbb Q[A]$ of the resultants in $r$ of the first row with each subsequent row. Only necessity is used. [All three checks](check5.txt) exclude $A>1$. This proves assertion 2.

For $\mathrm{pp}=0$ alone the particular $a=2$ geometry still fails. The [unique real box](../X31/fourth_complete_theorem.md#L10) checked in [X151 §5](../X151/REVIEW.md#L64) lies within $1.10<A<1.11$, $0.46<r<0.47$, $0.022<x<0.023$. Its guard $4(A^2-1)(r^2+1)x-A+2r$ is less than $-0.13$. The guard is independent of $\mathrm{pp2}$, which first enters at the next physical order. At $a=1$ [the exact root and separation tests](controls.md#exact-root-count-and-lifting) give assertion 3, since a closed axis would need an integral number of intrinsic repeats with zero displacement.

The geometric proof with P5 still uses the actual regular angular action, the singular-rank arguments and smooth continuation after circularity. P5 here is solely the order of the definite-disk obstruction.
