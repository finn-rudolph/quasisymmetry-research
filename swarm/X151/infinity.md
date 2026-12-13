# A seventh-degree residual and a shorter list of algebraic poles

**Theorem H, written proof with exact rational identities, internally checked.**
On a varying-curvature algebraic orbit of [the brief](BRIEF.md) through
level 5, **all three components** $x,p,T$ are regular at every finite
nonzero $k$. At $k=\infty$ there is the following list, including complex
places. Write $L=p-x$ and $g=\lim G/k^2$, $G=p^2+T^2$, using
[the notation of Lemma E](pole_edges.md). Here $J^2=-1$ and $n=\nu$.

| Type | Necessary behavior |
|---|---|
| Bounded | $x,L,T$ all bounded. For real profiles excluded through level 6 by [X87](../X87/result.md). |
| Fast | $x,T$ bounded, $L\sim Yk$, $Y^2=-1/4$, $g=-1/4$. |
| Divergent spin | $x\to Jn$, $L\to Jnr$, $T\sim t k$, $g=t^2\ne0$. Either $r=-1$, or $(r,g)=(-2/3,-1),(-7/16,1/32)$. |
| Linear tilt, bounded spin | $x\sim L\sim Y k$, $T$ bounded, $Y^2=-1/9$ or $5/583$, $g=4Y^2$. |
| Linear tilt and spin | $x\sim L\sim Yk$, $T\sim t k$, $g=29/16$, $Y^2=-3711/57904$, $t^2=g-4Y^2$. |

Both linear tilt types require $d=8+20g$ and $\Pi=0$. In particular
a fixed profile allows **at most one** of the three linear-tilt
coefficients $Y^2$. The result allows $p_\psi(0)=0$. It is a list of
necessary conditions, with no assertion of formal liftability.

## Degree reduction

Use the free arclength jets $P_j=D^jp,T_j=D^jT$ of [speed.py](speed.py)
and the three polynomials $Q,C,M$ of [Lemma E](pole_edges.md).
Form a fourth polynomial $N$ by subtracting polynomial multiples of
$D^jQ,D^jC,D^jM$ from $C_{43}$. The entire list of multipliers is
in [drop43.txt](drop43.txt). A line beginning with `jet j` gives the
multiplier of $D^j Q$. A line beginning with $Q,C,M$ followed by $j$
ones gives the multiplier of $D^j$ of that equation. Add the entries
if a label occurs more than once. Every other line is ignored. Use
`ki`, `ni` for $1/k,1/n$. This definition involves **no**
specialization of a profile, monic kernel choice at a complex place
or additional denominator. On every solution $N=0$.

To find these multipliers I gave $k,x,p,T,D$ weight one. Starting at
weight 13 I removed the leading $T_0 T_{j+2}$ terms by derivatives
of $Q$ and used sparse linear algebra on the remaining homogeneous
parts at weights 10, 9 and 8. All coefficients through weight 8
cancel exactly, leaving weight at most 7. The subtraction also
reduces the maximal $k$ power to 4. The verification
[pole7.py](pole7.py) starts from [X87's geometry](../X87/boozer.py)
and the explicit multipliers. Thus no rank assertion by the solver
is needed to verify the identity.

## Finite component poles and double growth

Use signed jets $R=p+JT$, $q=p-JT$ as in Lemma E.
At a finite nonzero component pole $p\sim x$, $T\sim-Jx$.
With jet weights $1+j,-1+j$ for $R,q$ and weight one for $x$,
$N$ has bound 5. Evaluating with the limiting scaled jets from
Lemma E gives
$$
 45 [N]_5=-716(I^2-3J B)-335d k_0^2-8932G(k_0)+1220k_0^2 .
$$
The only possible simultaneous residue in Lemma E gives
$[N]_5=924k_0^2/19$, impossible. This proves regularity away from
$k=0,\infty$.

At a pole of $k$ with $x\sim 2Y k^2$, use weights $2+2j,2j$
for the signed jets, two for $x$ and one for $k$. The leading
$R,q$ amplitudes are $6Y,g/(6Y)$ and $D$ multiplies an exponent
$z$ by $zY$ while adding two. Then $N$ has bound 12 with coefficient
$$
 -4Y^5(1505d+37236g-8814)/15 .
$$
At $(g,d)=(5/16,39/4)$ from Lemma E this is $-23328Y^5/5$.
Thus all tilt poles have exponent at most one.

## The remaining divergent tilts

Let $x\sim aY k^a$ with $0<a\le1$. We have $L\sim Y k^a$.
Use $\Pi=0$ by Lemma E. For $M,N$ and jet weights
$(1+j)a,c+ja$ for $p,T$ with $x,k$ of weights $a,1$, the bounds
are $2+2a,4+3a$ respectively throughout $0\le a,c\le1$.
These are affine inequalities checked at all four vertices.
At $a<1$ set $v=1/a$, normalize $x$ amplitude to 1, use
$p$ amplitude $1+v$ and $D$ multiplier $vz$ on a $k^z$ term.
Equivalently remove the powers $(aY)^2,(aY)^3$ respectively
from the leading coefficients. Write $m_0,n_0$ for the resulting
leading coefficients.

For bounded $T$ only zero powers of $T$ jets enter the top. Lemma E
gives $d=4+4v$, where
$$
 n_0+2m_0/15=2(v+1)^2(4v+1)/15 .
$$
For $T\sim t k$ use $g=t^2=(6+14v+9v^2)/(6+10v)$ and
$d=4+4g+4(1+4g)v$. Then the same combination gives
$$
 -\frac{(v+2)(3v+2)(320v^4+1076v^3+1367v^2+780v+168)}
 {10(5v+3)^2}.
$$
Both are nonzero. Lemma E already ruled out intermediate spin
exponents. Thus $a=1$.

At $a=1$ use $x,p,T$ amplitudes $Y,2Y,t$ respectively, $D$
multiplier $zY$, and $d=8+20g$, $g=4Y^2+t^2$. Write $M_4,N_7$
for the unnormalized leading coefficients. Then
$$
 N_7+2Y M_4/15=
 \begin{cases}
 -8Y^3(9Y^2+1)(583Y^2-5)/15,&t=0,\\
 -3Y^3(57904Y^2+3711)/128,&t\ne0 ,
 \end{cases}
$$
where $t\ne0$ uses $g=29/16$ from Lemma E. In the first case, a
spin exponent $0<c<1$ would require
$$
 g(2c^3+21c^2+42c-49)+c^2-2c-28=0 .
$$
For $g=-4/9$ the left side is strictly decreasing from a negative
value. For $g=20/583$ it is at most $16g-28<0$. This proves both
linear-tilt assertions.

## Bounded tilt and divergent spin

By the [endpoint bounds](endpoints.md), also obtained by
[X87](../X87/poles.md), we only need bounded $L$, $x\to Jn$,
$L\to Jnr$, $T\sim t k^c$, $0<c\le1$. Here $D$ preserves
the valuation and all positive $p$ jets have zero limit.
Use weights $k=1$, $x,P_j=0$, $T_j=c$.
The bounds on $Q,M,N$ are $2,2,4$. Use
$b_{02}=b_{20}+JB+r+1/2+(1+4r)g$ from $Q$ with $g=0$ for
$c<1$. In the open interval the leading coefficients of these
three rows have no $T$ jets by the two endpoint inequalities
and inspection of the midpoint. Hence
$$
 [N]_4+(2Jn/5)[M]_2=-4Jn^3(r+1)^2(2r+1)/15.
$$
At $r=-1,-1/2$ the endpoint equation
$c^2 r^2-2cr^2-cr-8r^2-12r-4=0$ reduces to
$c(c-1)=0$ or $c^2/4=0$, impossible in the open interval.

For $c=1$ the endpoint equation gives $r=-1$ or $2t^2=9r+4$. In the second case
the same combination gives
$$
 2Jn^3(r+1)^2(3r+2)(16r+7)/5.
$$
This yields exactly the stated possibilities. The two other
bounded-tilt classes are quoted in the table for completeness.

## Check

`SW_MEM_GB=2 swarm/sw run X151 swarm/X151/pole7.py`
from the repository root. [Exact output](pole7.txt). The optional
multiplier search used `drop_rows.py 1 0` with
[rowsolve.py](rowsolve.py). Its cache in scratch is unnecessary
for the verification.

