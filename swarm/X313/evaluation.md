# Evaluating only the required numbers

**Result for 19π.** Use products of the four solved shapes, their first derivatives and lower sources. Neither a fifth displacement nor a full unsolved fifth curl need be constructed. An adjoint here means moving a linear coefficient functional back through a linear formula. It is finite polynomial arithmetic, without an integral pairing or boundary conditions.

The geometric recursion and sufficiency are **ACCEPTED** in [X312 review 49–58](../X312/REVIEW.md#L49). The adjoint implementation and the additional integer certificates below are **exact, internally checked**. They share lower reconstruction with X312. There is no independent grade for this implementation and no Lean timing.

## Why a physical disk passes

Use [19, lines 91–143](../../lean-pressure/statements/PressureRows.md#L91), [X162 disk 67–94](../X162/disk.md#L67) and [X312 scalar 9–67](../X312/scalar.md#L9). Work only on an indicated moving subinterval. Write $r=(u,v)$, $q=r\cdot r$, $R=u\partial_v-v\partial_u$, $\mathcal J r=(-v,u)$, $b=kDk/\omega$, $C=2A-K$, $\epsilon=n-\omega$, $\alpha=I-A\epsilon$. The frame consists of the two first disk columns and tangent. Its normal Gram matrix and differential rules are
$$
 M=\begin{pmatrix} C&b\\b&K\end{pmatrix},\qquad
 b^2=2AK-K^2-1,\qquad DK=2\omega b,\quad Db=2\omega(A-K).
$$
All computed entries are Laurent polynomials in $K$ with basis $1,b$. The two parts are unique on the subinterval. After clearing powers of the positive $K$, equality would otherwise make $2AK-K^2-1$ a rational square by the polynomial identity principle, impossible at its two simple zeros. The square root $k$ need never be expanded.

With $V_j=(z_j,t_j)$ set $V_1=(r,0)$ and $F_0=(0,0,1)$. The positive-degree velocities in this frame are
$$
 F_j=(Dz_j+(-\omega\mathcal J+\alpha\mathcal JM)z_j+M^{-1}e_1t_j,Dt_j-z_{j,1}),
 \quad W_j=F_j+nRV_j+\sum_{s=1,2}j_{2s}q^sRV_{j-2s}
$$
where terms of nonpositive displacement degree are omitted. These follow from the first columns $(N_f/k+k\sigma L_f,kL_f)$, whose determinant in normal coordinates is one. All pairings below use $\operatorname{diag}(M,1)$, including the wedge $\langle dW\wedge dV\rangle=\langle W_u,V_v\rangle-\langle W_v,V_u\rangle$.

At degree five let $T,X,d,f$ be **known forcing terms** of disk degrees $5,5,4,4$, respectively. Here $d$ as a scalar denotes divergence, and $dW$ denotes a disk differential. Put $W^*=j_2qRV_3+j_4q^2RV_1$. With the starred polynomials of 19 use
$$
\begin{aligned}
 T &=q[S_*\beta_*]_3-\sum_{i=1}^4(5-i)\langle W_i,V_{5-i}\rangle,\\
 X &=(W^*)_T-[S_*G_*]_5+\sum_{i=1}^4\langle W_i,F_{5-i}\rangle,\\
 d &=[S_*]_4-\sum_{\substack{1\le i,j\le4\\i+j\le6}}
 \det(\partial_u V_i,\partial_v V_j,F_{6-i-j}),\\
 f &= R[S_*\beta_*]_4-6[S_*J_*]_4+\langle dW^*\wedge dV_1\rangle+
 \sum_{i=2}^4\langle dW_i\wedge dV_{6-i}\rangle .
\end{aligned}
$$
The three matching equations imply $t=T/5$, $x=X/2+Dt+nRt/2$ and $x_u+y_v=d$ for the physical fifth displacement $(x,y,t)$ in this frame. Here $x$ is a component, unrelated to $-n\sigma$.

Set $s=\operatorname{curl}(M(x,y)^\top)$ and write $h=2x_u-d$. Then $s=K y_u+bh-Cx_v$ and $s_v=K(d_u-x_{uu})+bh_v-Cx_{vv}$. The undivided fifth curl in [X312 (3)](../X312/scalar.md#L43) is
$$
 c=(D+nR+2\epsilon b/K)s + f+2Id-2t_v
       -2\epsilon\{(A-1/K)h-2Ab x_v/K\}.
$$
Indeed $DM=\omega(\mathcal JM-M\mathcal J)$, $M\mathcal JM=\mathcal J$, and removing the exact differentials in the new covector leaves
$M((D+nR)z-n\mathcal Jz)+2I\mathcal Jz+2e_1t$ for $z=(x,y)$. Taking its curl gives the displayed correction to $f$. This also removes the tangential derivative of the sixth shape.

Let subscripts $i$ select $v^i$ with the complementary $u$ power in the homogeneous component. Changing $s_0$ by any smooth function $g$ changes only $(c_0,c_1)$ by $((D+2\epsilon b/K)g,-4ng)$. Thus
$$
 6Q_5=4nc_0+(D+2\epsilon b/K)c_1,\qquad 6C_{5i}=c_i\quad(i\ge2)
$$
are independent of $s_0$. With $c_1=0$ they agree with the solved normalization, since a change $g$ is realized by adding $g u^5/(5K)$ to $y$. For the physical solution $c=0$. One may therefore set $s_0=0$ in these invariant expressions **before** separating Laurent coefficients. Neither $y$ nor the physical $s_0$ is assumed Laurent. The remaining known expressions vanish on the interval, so their coefficients vanish. This proves necessity without invoking a general P6 row calculation.

## A finite adjoint

Use triples $(i,k,e)$ for $v^i K^k b^e$ with $e=0,1$. For a Laurent polynomial $g$ of fixed disk degree, at fixed $i$ write the last two indices as $g_{k,e}$. The pullbacks used by [projection.py 15–92](projection.py#L15) are
$$
\begin{aligned}
 (Dg)_{k,0}&=2\omega((2k+1)A g_{k,1}-k g_{k-1,1}-(k+1)g_{k+1,1}),\\
 (Dg)_{k,1}&=2\omega(k+1)g_{k+1,0},\\
 (bg)_{k,0}&=-g_{k,1}+2A g_{k-1,1}-g_{k-2,1},\qquad (bg)_{k,1}=g_{k,0}.
\end{aligned}
$$
These follow by differentiating each Laurent monomial, also for negative powers. Multiplication by $K^\ell$ uses input $k-\ell$. On disk degree $m$, $(Rg)_i=(i+1)g_{i+1}-(m+1-i)g_{i-1}$, with out-of-range coefficients zero. **Do not differentiate a truncated series.** Start with the requested output slots and propagate the complete indicated supports backwards. The weights contain only parameters constant along the arc.

* For full speed the seeds for $6H$ and the $Q_5$ part of $6L$ are $[K^k b^0]\left(4\omega c_0+D c_1\right)$ for $k=-2,0$. Add to the latter the even $c_2$ slots $k=0,1,2$ with weights $-2\omega,4A\omega/3,8(3A^2+1)\omega/3$ and the $c_3$ slot $(k,e)=(0,1)$ with weight $-4A\omega$. This last weight accounts for $b=kw/\omega$ with $k$ here meaning curvature in that conversion.
* For half speed seed $6B$ with the even $c_2$ slots $k=2,4$ with weights $1,-(5A^2+1)$.
* Substitute the formula for $c$ backwards. The coefficient on the arbitrary $s_0$ cancels. For $1\le i\le4$ use
$$
 s_i=\frac{K(5-i)}i(d_{i-1}-(6-i)x_{i-1})
       +b(2(5-i)x_i-d_i)-C(i+1)x_{i+1}.
$$
This is the coefficient of $v^{i-1}$ in $s_v$ divided by $i$. Finish by pulling $x$ back to $X,t$ and $t$ back to $T$. Divide all weights by six. This constructs linear functionals on the four lower forcing terms with no degree-five unknowns.
* For each required product split each factor into its $(i,k,e)$ groups with coefficients in the profile ring. Add the indices. There are at most three factors, so $e\le3$ before reduction. When $e\ge2$ replace one $b^2$ by $-1+2AK-K^2$. A product missing all requested slots after these shifts has exactly zero weight. [Lines 108–187](projection.py#L108) perform this test before multiplying the profile polynomials. This supplies a support proof for the skipped entries.

## Removing upper inputs

There is no weight on $X_{i,0,0}$ for **any** $i$ in any of the three tests, by the substitution just given. Hence discard the whole $[S_*G_*]_5$, including fifth strength. Neither $h_6$ nor $\mathrm{pp4}$ can enter. The $I_6$ term in $f$ is $-6I_6 q^2$. Only the even zero powers in $L$ could see it, with relative weights $2,-1$ at $i=0,2$, giving zero.

The $j_4$ term in $W^*$ has zero tangent. In $f$ its coefficient is
$2Aq^2+4q(Ku^2-2buv+Cv^2)$.
The constant even $i=0,2$ terms in $L$ contribute $(4/3-4)A\omega$ and the odd $i=1,3$ terms contribute $(-8/3+16/3)A\omega$. Their sum is zero. $H,B$ have no matching slots. Quartics enter only through $RH_4^*$ in $f$. Substitution of the oscillator powers gives the cancellations of [X312 conics 57–59](../X312/conics.md#L57), including both phases at both speeds. The remaining $W^*$ uses $j_2$.

At half speed the only surviving pure scalar source contribution is $-4\omega^2 V_0/5$ from $q[S_*\beta_*]_3$. In fact the $bK^0$ weights on the $u q^2$ wave are $(-22,69/5,-36/5)\omega^2$ and the even $K^1$ weights on the $v q^2$ wave are $(88/5,-52/5,4)\omega^2$. Dot each with $(1,2,1)V_0$. Constant terms miss these slots. The cubic contribution to $R[S_*\beta_*]_4$ has no even $K^2,K^4$ terms. Dropping this wave in the Euler source would be an error, even though the **final** $B$ has no $V_0$ after the pivots. At full speed one still needs the degree-four radial derivative. The particular $R\beta_4$ can be read from 19's centered source equation without inverting $R$ at degree four.

## Size and checks

[Exact transcript](projection.txt). Each tuple is in the order $T,X,d,f$. A slot counts one Laurent and disk index, with a possibly large polynomial in the parameters. “Used” means nonzero in the exact pivoted calculation. Support pruning in code uses the universal weights, so it never assumes a zero on the basis of an observed sample.

| Test | Universal slots | Used after pivots and pole steps | Terms in used slots | Result terms, raw → reduced |
|---|---|---|---|---|
| $H$ | 18,12,8,4 | 0,0,0,0 | 0 | 388 → 0 |
| $L$ | 31,22,19,7 | 14,10,10,7 | 1,776 | 496 → 82 |
| $B$ | 33,22,17,2 | 18,14,11,1 | 1,411 | 90 → 6 |

The zero in the $H$ row **costs** the fourth pole test. First use the $j=3$ response in [X312 scalar 79–101](../X312/scalar.md#L79) in P5. The pole of $y_3$ has only $b/K$ part, whose coefficient at $I=0$ is $(A-1/A)\omega^2/3+1/2>0$. Hence $I\ne0$. After the remaining pivots the pole of $y_4$ again has only $b/K$ part, with residue $J_*$. The same response at $j=4$ says exactly $H=-8n^2 I^2 J_*/3$ with the previous pole zero. Thus erase this pole **after** $H=0$, then evaluate $L$ on the regular shapes. No pole is erased at half speed.

The code uses X312's source builder, which prepares some unused scalar entries. It never needs a fifth shape in the sparse calculation. For regression only, [test](projection.py#L197) restores every upper input and computes a reference full scalar curl. The tests agree as rational polynomials before **all** profile constraints and again after the regular pivots. The direct full-speed product counts after pruning are 1,306 of 1,633 grouped products, half speed 2,287 of 3,392. The reduction in the number of products at full speed is modest. The main advantage is eliminating intermediate shapes, large tables and their evaluation theorems. No assertion of minimality or of a measured Lean gain follows.

~~~sh
PYTHONDONTWRITEBYTECODE=1 SW_MEM_GB=2 swarm/sw run X313 -u swarm/X313/projection.py
~~~

Continue with [four short certificates](certificates.md) or the [accepted eliminations](endings.md).
