# The missing common coefficient at full speed

**Lemma P. CLAIM with internal checks.** With the hypotheses of
[Theorem N](ordinaryfirst.md) and nonzero first oscillator, $L$ in
[Theorem O](regular.md) must be common at the places over infinity.
In fact the potentially exceptional case has rational $K,x,Y$ in
$\xi$. This argument is on the normalization of the algebraic germ.
The reality involution is the one on the germ, sending $\xi$ to
$1/\xi$ and conjugating constants, with real parameter functions
fixed.

Write $g=t_0^2$ as in O. By (1) of [J](global.md) the last equation
fixes $L$ unless $g=-1,1/2$. When $B_2\ne0$, the ratio of the third
and second growing coefficients gives common $t_0\kappa$. Now the
first oscillator fixes $L$ for both those values. The case $g=1/2$
has $B_2\ne0$ automatically.

Suppose then $g=-1$, $B_2=0$. Here
$D_0=10/3$, $d_0=26/3$, $B=c_{21}=0$.
By [M](firstplaces.md) and N, all of
$$
 K,\quad G,\quad F=f/2,\quad A=Kx/n,\quad Kp,\quad KY
$$
are regular at ordinary places. Use $a,b$ for the degree-one
oscillator. An important extra identity is
$$
                 G+K-\tfrac23 F+b/n=\mathrm{constant}.                  \tag{5}
$$
Indeed the double poles of $G,K$ cancel, and the coefficients at
$\xi$ of $G+K,F,b$ are respectively
$$
     2t_0\kappa(L-2)/n,\qquad -2t_0\kappa/n,\qquad
                     2t_0\kappa(4/3-L).
$$
There are no fractional exponents by the indicial check below.
Reality gives the same cancellation at zero. This proves (5)
by compactness.

## Degree at most two

Use the logarithmic lift of N separately for each place,
$r=\rho/\xi$, $\rho=t_0/(n\kappa)$, without demanding a common
rotation or real $\rho$. Thus $X_1=2,U_1=-L,V_1=2-2L$.
At each first nonintegral exponent $s>0$, Riccati leaves $X_s=0$.
For $Q,C$ the quadratic factor in L's determinant now reduces to
$-3(5s-3)(s-2)$. The possibility $3/5$ was already excluded in J.
So the full lifts use integral powers. The opposite first phase at
order two in $nr(a,b)$ may be arbitrary here. It has the form
$E\mathcal A(-J,1)$ with $E$ allowed to be complex since
$\mathcal A=2(L-4/3)\ne0$.

Use $Q,C,M,N$ scaled by $r^2,nr^3,r^2,nr^4$, respectively,
and denote their order-two coefficients by the subscript 2.
The third pair of index three is zero by J. The one of index one
enters only later. The combination
$$
   -J N_2+\tfrac{2}{15}M_2+\tfrac{127}{15}Q_2-\tfrac{56}{15}C_2
       =\tfrac{62}{15} L^2+\tfrac{44W-164}{15} L+\text{profile terms}
$$
has no dependence on $E$ or the order-two unknowns. The printed
polynomial is in [hfree.txt](hfree.txt). This is a quadratic with
common coefficients.

For each possible $L$, the coefficient of the first sine above
fixes $t_0\kappa$, hence $\rho$. The unknowns $2U_2+V_2,X_2$ are
determined by $Q_2,C_2$, with rows of coefficients
$(4/3,-2/9),(-11/2,-7/4)$. Then (5) at constant order determines
$V_2-U_2$. In fact in $n^2r^2(G+K)$ the new part is $2(V_2-U_2)$
while the coefficient from $F$ depends only on earlier data and
$X_2$. This remains true at each higher order, where Riccati
itself fixes $X_j$. At order three (5) and $C_3$ are independent.
For instance, a variation $U_3=V_3$ would be a pure speed variation
at fixed $Y/k$ with coefficient $3U_3$ in the $1/k$ chart up to
nonzero scaling. Its $C$ pivot is $-6$ by the case 0 line 1 of
[X151's table](../X151/spin_ind.txt) at exponent three and $g=-1$.
This nonzero pivot is checked directly in [hfree.py](hfree.py).
Above three use the unchanged $Q,C$ determinant. Thus each $L$
gives at most one expansion of $K,x,Y$ over $\xi$, determining
an embedding in the Puiseux field. The field
$\mathbb C(\xi,K,x,Y)$ consequently has degree at most two over
$\mathbb C(\xi)$.

## A branching obstruction

We record two regularity consequences. The derivative $\delta K$
is regular everywhere ordinary by $\delta K=2K(p-x)/n$.
At a zero of $K$, therefore, $K$ has order at least one in the
ordinary arclength parameter, even allowing ramification. By M
and regular $f$ we have $A=j+O(K)$ with $j^2=-1$. Set
$s=x-jn/K$, bounded there. Then
$$
 p-jY=K(Ds-s^2-n^2)/(2jn)
$$
is bounded too, since differentiation loses at most one in the
ordinary parameter. It follows that
$$
 \delta A=2(Ap+Y)/n+2(K-F)
$$
is regular at such a zero. The same formula gives regularity at all
other ordinary places. If $K\ne0$, then $\delta F$ is also regular
by $2KF=K^2+A^2+1$.

Assume the extension has degree two, write $\nabla$ for first
branch minus second branch, and use
$V=K-F+JA,\ V^*=K-F-JA$ as in O. Both functions are regular at
all ordinary places. At infinity $V$ has leading term
$2\kappa^2\xi^2$ and $V^*\to 2g/n^2$ by the product $VV^*=F^2-1$.
This last limit is **common** independently of $L$. At zero the
roles reverse by reality.

In the quadratic field $\nabla V$ cannot vanish identically.
Otherwise the coefficient of $\xi$ in $V$ would be common. This
coefficient is $-4t_0\kappa(L-1)/n$ as in K. Since the first sine
also fixes $t_0\kappa(L-4/3)$, both $t_0\kappa$ and $L$ would be
common, already giving degree one.

Now $(\nabla V)^2$ is a polynomial of degree at most four,
divisible by $\xi^2$ because $V$ tends to a common value at zero.
The expansions at zero and infinity are integral. The polynomial
cannot be a square, since $\nabla V\ne0$ changes sign under the
quadratic automorphism. Thus it has exactly two simple ordinary
roots, and
$$
 \nabla V=c\,\xi\sqrt{P},\qquad
 \nabla V^*=c'\sqrt P/\xi^2,\qquad
 P=\xi^2-u_1\xi+u_0,\qquad cc'u_0\ne0 .
$$
The second equality follows by reality, or by using the same two
branch points and reversing the pole and zero bounds.

At either branch point $\nabla K,\nabla A$ vanish to order at least
$3/2$ in the base variable since their derivatives are regular.
Consequently $\nabla F$ has order $1/2$, so the branch must be at
$K=0$ by regularity of $\delta F$ elsewhere. The rational function
$\nabla(K+JA)/\nabla V$ tends to one at infinity, has a pole of
order at most two at zero, and vanishes at both branch points.
It has no other possible pole. Hence it equals $P/\xi^2$.
Likewise $\nabla(K-JA)/\nabla V^*=P/u_0$. Subtracting one and
multiplying back gives two expressions for $\nabla F/\sqrt P$,
$$
   c(-u_1+u_0/\xi)=\tfrac{c'}{u_0}(1-u_1/\xi).
$$
So $u_0=u_1^2$. The two roots are invariant as a set under
$\xi\mapsto1/\overline{\xi}$ by reality, whence $|u_0|=1$.
The roots $u_1 e^{\pm i\pi/3}$ are therefore on the unit circle.
Each has a unique point over it in the quadratic normalization and
that point is fixed by the reality involution. Regular $A$ must be
real there. But $K=0$ implies $A^2=-1$, impossible.

This excludes degree two. For degree one the common logarithmic
coefficient follows directly from $P=Dk/k=DK/(2K)$ and the leading
$Y$ coefficient, or from the expansion of $K$ with known $t_0\kappa$.
This proves the lemma.
