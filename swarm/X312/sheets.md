# Two possible principal parts suffice in 25 P

**X312 • CLAIM, internally checked.** A replacement for the exceptional part of [X152 P](../X152/branch.md). Keep the common quadratic at order two. **There is no need to prove uniqueness of a lift at any higher order or to bound the degree of the entire field.** The product below works on an arbitrary finite cover. It uses no value of the constant in X152 P (5). The same projection of four rows supplies the quadratic here and reads the logarithmic obstruction in [28](onephase.md).

## 1. The geometric argument

Work on a connected compact normalization with nonconstant clock $\xi$. Use the reality involution $*$, conjugating scalars and sending $\xi$ to $1/\xi$. Assume $K,F,A$ are real under $*$, regular at all ordinary places ($\xi\ne0,\infty$) and satisfy
$$
     2KF=K^2+A^2+1,\qquad V=K-F+JA,\qquad J^2=-1 .
$$
Assume also $\delta K,\delta A$ regular at every ordinary place, where $\delta=\xi\,d/d\xi$. Poles are measured in the base variable, allowing fractional orders. Suppose there is a **common** $v_0$ with $V=v_0+O(\xi)$ over zero. At each place over infinity assume one of at most two alternatives
$$
               V=\xi\,\ell_i(\xi)+O(1),\qquad \deg\ell_i\le1 .
$$

Then **$V$ is a polynomial in $\xi$**, so these parts agree. To prove this set $z=(V-v_0)/\xi$. The product
$$
                  (z-\ell_1)(z-\ell_2)
$$
is regular everywhere, since at infinity one factor is $O(\xi^{-1})$ and the other is $O(\xi)$. Repeat a single alternative if necessary. Thus the product equals a constant $c$. If $z$ is not rational, write
$$
        2z=\ell_1+\ell_2+q,\qquad q^2=P=(\ell_1-\ell_2)^2+4c .
$$
The polynomial $P$ has degree two and distinct roots, for otherwise it is a square over $\mathbb C$. At any nonzero root, $\delta V$ has a pole of order $1/2$. Since $\delta A$ is regular, $\delta V^*$ has the same singularity with the same leading coefficient. In particular inversion followed by conjugation preserves the set of nonzero roots.

If there is just one nonzero root it is on the unit circle. If both roots are nonzero then $\xi^2 P^*$ is a constant multiple of $P$, so $q^*=a q/\xi$ with constant $a\ne0$. At an ordinary root the potentially singular part of $2(V-V^*)$ before differentiating is $(\xi-a/\xi^2)q$. Regularity of its derivative implies $\xi^3=a$ at both roots. Thus both have the same modulus and the involution makes that modulus one.

Above such a unit root, $V$ and $V^*$ have unique values conjugate to each other, even if the full normalization has many points there. Hence $A$ is real at every such point. If $K\ne0$ there, the displayed identity for $F$ makes $\delta F$ regular and hence $\delta V$ regular, a contradiction. But $K=0$ implies $A^2=-1$, also impossible. This rules out the nonsquare. Rational $z$ has no finite pole and grows at most linearly, proving the assertion.

## 2. Inputs from the clock curve

The exceptional case of [P](../X152/branch.md) has nonzero first pair, $g_*=t_0^2=-1$, $B_2=0$. The ordinary comparisons [M](../X152/firstplaces.md), [N](../X152/ordinaryfirst.md) supply regular $K,F,A,Kp,KY$ there. Use $A=Kx/n,\ F=(K(1+x^2/n^2)+1/K)/2$, $n\ne0$ and $D\xi=Jn\xi$. In particular $DK=2K(p-x)$ is regular. Where $K\ne0$, so is
$$
                      DA=2(Ap+Y)+2n(K-F).
$$
At a zero of $K$, the regularity of $DK$ gives order at least one for $K$. Write $A=j_0+O(K)$ with $j_0^2=-1$ by $A^2+1=K(2F-K)$. Set $s=x-j_0n/K$, bounded there. Riccati gives $p-j_0Y=K(Ds-s^2-n^2)/(2j_0 n)$, also bounded. Thus $Ap+Y=j_0(p-j_0Y)+(A-j_0)p$ stays regular. This is the ordinary derivative check of P.

The existing full-speed indicial test and the $224$ obstruction at $6/5$ in [J](../X152/global.md) give the integral expansions through the required orders, allowing us to write
$$
 k=\kappa\xi-p_1+O(\xi^{-1}),\qquad L=n p_1/t_0,\qquad
 e=-2t_0\kappa/n,\qquad F=e\xi+O(1).
$$
In this paragraph $t_0$ is the limiting spin divided by $k$. It can change sign between places. The first sine fixes the same nonzero $e(L-4/3)$ everywhere. By the order-two quadratic below there are at most two $L$, hence at most two $e$. As in [K](../X152/sinusoid.md), $VV^*=F^2-1$ and the tilt sign give
$$
 V=2\kappa^2\xi^2+2e(L-1)\xi+O(1),\qquad
 V^*=-2/n^2+O(\xi^{-1}).
$$
Here $2\kappa^2=-n^2 e^2/2$. Reality now gives $v_0=-2/n^2$ over zero. Section 1 applies. Since $e(L-1)$ and $e(L-4/3)$ are both common, so are $e$ and $L$. This is precisely the input to [O](../X152/regular.md). It even gives rational $K,x,Y$. Indeed $F^2$ is rational with the prescribed possible poles, and the common $e$ and reality already make $F-e\xi-\bar e/\xi$ constant. Use $K=F+(V+V^*)/2$, the definition of $A$ and Riccati.

## 3. A common order-two scalar

Here is a direct check of the quadratic, in the notation of [the independent-clock calculation](onephase.md). It uses the same $Q,C,M,N$ with $H=1/k$, normalized as there. Put $j=-J$, $T=t_0$, $W=nI_2$. At each place separately use $t=1/(\kappa\xi)$, so $\partial=D/(jn)=t\,d/dt$. Use $V_{\rm spin}=HY$ in this calculation, distinct from $V$ of §1. The earlier equations give the same profiles as at the start of [onephase.md](onephase.md#assumptions-and-claims). Through first order,
$$
 \begin{gathered}
 H=t(1+TL t/n+O(t^2)),\quad X=1+2Tt/n+O(t^2),\\
 U=T(2-L)t/n+O(t^2),\qquad V_{\rm spin}=T-(2-L)t/n+O(t^2).
 \end{gathered}
$$
The growing first pair is $(jn,-n)\lambda/t$ with $\lambda=2T(L-4/3)/n$ in this local coordinate. The coefficient of $t$ in the opposite pair is free. The coefficient of $t^3$ in $H$ and the second-order coefficients of $X,U,V_{\rm spin}$ may be arbitrary in this calculation. The expression
$$
             \mathcal L=(127\mathcal Q-56T\mathcal C+2\mathcal M+15\mathcal N)/15
$$
gives
$$
 \begin{aligned}
 -n^2[t^2]\mathcal L
 &=\tfrac{62}{15}L^2+\tfrac{44W-164}{15}L+
     \tfrac{j}{5}(7e_{13}-3e_{31})+\tfrac23 W^2-\tfrac{22}{5}W\\
 &\quad+\tfrac{88}{15}c_{12}+\tfrac{16}{15}e_{22}
                 -\tfrac85 e_{04}+\tfrac{2}{15}\mathrm{pp}_2+\tfrac{724}{45}.
 \end{aligned}
$$
In particular all coefficients of the polynomial in $L$ are common, even though $T$ need not be. [shared.py](shared.py) uses the Cartesian exporter of X162 and checks every displayed term against [X152's calculation](../X152/hfree.txt) with the other sign convention. This is an internal check on the coefficient only.

The same $\mathcal L$ on [matrix (1)](onephase.md#one-matrix-twice) has row $(0,0,14/15,0)$ and gives $31/30$ on the source. When logarithms are possible, its effect is to determine the logarithmic term. One extra coefficient at the next $Z$ degree is then indispensable **for that comparison**. This links the two calculations without inferring independence of the leading amplitude in the curve case. [Output](shared.txt). Run `SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X312 swarm/X312/shared.py`.
