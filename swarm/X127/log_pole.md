# Weighted exclusion for the bounded log-pole chart

This derives `QS.logPole_normalized_rows` for proof review. The construction of the chart and its integrality are kernel-checked in `QS/Proofs/LogPoleCoordinates.lean`. The row expansions below were internally checked in rational polynomial arithmetic by `log_pole.py`. The weighted exclusion still has a named admission in Lean.

## Starting equations

Write the induced field as $D$, let $E=wD$, and use $a$ for the *new* coordinate $w(c+d)$. Denote the original $a$ by $a_{\rm old}$. All chart coordinates $t,w,x,a,b,h,z$ are integral. Both $w$ and $t$ have positive valuation and are nonzero, since $w=1/(t(c-d))$ is a nonzero scale, or equivalently $t$ is the image of a chart unit. The hypothesis on $E$ gives $\nu(Ef)\ge\nu(f)$ for all $f$, including nonintegral $f$. Write $d_\ell$ for the nonzero profile constant `dl`. Put
$$
L=1-(ta)^2,\quad G=2(a-wx),\quad P=b+t^2ah,\quad H=-G-P,\quad J=th-2/t-d_\ell tw.
$$
The chart supplies the equations
$$
Et=tG,\quad Ew=wH,\quad
Ex=-d_\ell+w\big(h_F-x^2-(d_\ell t/2)^2\big),\quad
Ea=a(b+H)+h,\quad Eh=z.
$$
The substitution into the frozen tables is
$$
a_{\rm old}=x-d_\ell t/2,\qquad
twc=(ta+1)/2,\quad twd=(ta-1)/2,\quad
wu=b+J,\quad wv=b-J,
$$
$$
tw^2\eta=N_\eta=t^2z+t^2h(G-H+2b)-2(P+2b)-d_\ell t^2w(G+2b).
$$
The inverse-position letters become $c^{-1}=2tw(1-ta)/L$ and $d^{-1}=-2tw(1+ta)/L$. Here $L$ has residue one. The derivation of $w(u+v)/2=b$ gives $Eb=bH+w^2(D_u+D_v)/2$. Differentiating $tw^2\eta=N_\eta$ gives
$$
t^2 Ez=tw^3 D_\eta+(G+2H)N_\eta
-\sum_{j\in\{t,w,x,a,b,h\}}(\partial_j N_\eta)E j.
$$
Both derivatives use the full field polynomials before taking any truncation. Residues of nonzero complex constants are nonzero because the valuation is trivial on constants.

## Three ordinary residues force four positive values

For $j=0,1,3$ write the substituted row as $R_j=t^i w^k L^l F_j$ with polynomial $F_j$. The table lists the exact clearing powers and the result of setting $t=w=0$ in $F_j$. Since the original rows vanish and the cleared factors are nonzero, all three $F_j$ vanish.

| $j$ | $(i,k,l)$ | $F_j$ at $t=w=0$ |
| --- | --- | --- |
| 0 | $(-2,-6,-1)$ | $Q=32a^2+56ab+64b^2+8h$ |
| 1 | $(-4,-7,-2)$ | $Q_1=-64a^2-112ab-24b^2-16h$ |
| 3 | $(-3,-8,-3)$ | $Q_3=-14a^2-113ab/3-44b^2-11h/3$ |

These three expressions vanish in the residue field. Since $Q_1+2Q=104b^2$, the residue of $b$ vanishes. Then $Q=0$ gives $h=-4a^2$ in the residue field, and $Q_3=0$ gives $2a^2/3=0$. Hence $a,b,h$ all have positive value. So does $z=Eh$.

Write $Ez=N/(t^2L^2)$. Exact division gives $N=wU+t^2V$, where $U$ has residue $5d_\ell/2$ and $V$ has residue zero when $t,w,a,b,h,z$ have positive values. The script checks these identities with $x$ and all fourteen profile constants left symbolic. Now $Ez$ has positive value because $z$ does. The identity
$$
(w/t^2) U = L^2 Ez - V
$$
implies $B=w/t^2$ has positive value. This disposes of both the possible pole and unit cases for $B$ directly.

## Weighted comparison without adjoining roots

Assign weights $1,1,2,3,4$ to $a,b,h,z,B$ respectively. Let $\mu$ be the minimum of the value of each nonzero coordinate divided by its weight. This is a positive rational number attained at some coordinate, since $B\ne0$. We compare integral valuations against rational bounds, and assign zero the value $+\infty$. A term of weight greater than $m$ has value $>m\mu$. A term of weight $m$ with an extra factor of $t$ also has value $>m\mu$. The remaining coefficients are integral polynomials in $x$ and the profile constants. Powers of $L^{-1}$ are units and can be expanded to the desired finite weight, since $1-L=t^2a^2$ has positive weight.

After substituting $w=t^2B$, the same row polynomials satisfy
$$
\nu(F_0-Q)>4\mu,\qquad \nu(F_1-Q_1)>2\mu,\qquad \nu(F_3-Q_3)>2\mu .
$$
The field identities below hold modulo terms of value $>4\mu$. The exact script checks each term of the remainders against the weight and $t$-factor tests.
$$
\begin{aligned}
Ea &\equiv h-2a^2,\\
Eb &\equiv -4ab-3b^2,\\
Ez &\equiv 5d_\ell B/2-8a^2h-14abh-8az-3b^2h-7bz-2h^2 .
\end{aligned}
$$

Because the rows vanish, $Q_1+2Q=104b^2$ gives $\nu b>\mu$. Terms involving $ab$ and $b^2$ then have value $>2\mu$. Reducing $Q$ and $Q_3$ at that bound again gives $h\equiv-4a^2$ and $2a^2/3\equiv0$. Thus $\nu a>\mu$, $\nu h>2\mu$, and the field identities give $\nu(Ea),\nu(Eb)>2\mu$.

We have $\nu Q>4\mu$ from $F_0=0$. Since $E$ preserves value bounds, both $EQ$ and $E^2Q$ have value $>4\mu$. In $EQ$ each derivative of a quadratic term has value $>3\mu$, leaving $8z$, so $\nu z>3\mu$. Differentiating the congruences for $Ea$ and $Eb$ is valid with the same error bound. It gives $E^2a\equiv z-4aEa$ and $E^2b\equiv-4bEa-4aEb-6bEb$. All terms have value $>3\mu$. In $E^2Q$, the two derivatives on each quadratic term now give either two first derivatives or a coordinate times a second derivative. Both kinds have value $>4\mu$. Consequently $\nu(Ez)>4\mu$. In the displayed field equation for $Ez$, every term except $5d_\ell B/2$ now has value $>4\mu$. We get $\nu B>4\mu$, contradicting attainment of the defining minimum.

## Reproduction

From the repository root run `SW_CORES=0-3 swarm/sw run X127 swarm/X127/log_pole.py`. The checked output is in `log_pole.txt`. The script verifies the SHA-256 of the frozen input, reads its bijective base-24 words and all fourteen symbolic parameter slots, performs the indicated polynomial divisions exactly, and asserts each ordinary and weighted comparison. No generated data is consumed by Lean.
