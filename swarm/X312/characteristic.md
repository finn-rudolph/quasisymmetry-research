# Why the angular obstruction has only two geometric factors

**X312 • CLAIM, internally checked.** A way to shorten the computation in [34](../../lean-pressure/statements/ZeroPairingJoin.md). Use the [X155 meridional equations](../X155/continuation.md#2-meridional-equations). The expensive differentiated row and almost all of the lower-order geometry can be left unspecified. The two principal matrices, one for each meridional direction, commute. The square of one is a scalar, and the square of the other is affine in the first. A trace on this four-dimensional space explains both cancellations in [the determinant](../X155/determinant.md). This saves a coefficient calculation, leaving the degree-21 argument and the two genuine geometric checks. It does not give a new smoothness bound.

## 1. Four equations with arbitrary lower terms

Use $P=T+\omega D$, $D=\partial_\phi$, and $X$ transverse with $[X,P]=b_0P+mD$, $b_0=\ell k$. Use $B_0=-\rho^{-2}$ below. All coefficients are independent of azimuth. Set $Y=(y,d,u,e)^\top$ with $e=Pd$, and $s=Xu-cB_0 Dd$. The needed part of [X155 (12)](../X155/determinant.md#1-the-closed-system) is
$$
 \begin{aligned}
 Py &=\alpha y+\beta d+AcH u,& Xy&=ce+\delta h+j(y,d,u),\\
 Pu &=B_0 Dy+p_1 y+p_2 d+p_u u,& Xd&=fDu+j_*(y,d,u),\qquad Ph=0 .
 \end{aligned}                                                    \tag{1}
$$
Here $TA=0,\ T\delta=\alpha\delta-cH,\ p_u$ is a smooth multiple of $A^2$. The rows $j,j_*$ and $p_1,p_2$ are arbitrary. For the physical substitution,
$$
 c=-\ell,\quad f=c(1+\eta),\quad\delta=c\rho,\quad
 H=\rho(g-\eta t),\quad \alpha=-\eta t,\quad\beta=k-\eta z,\quad p_u=2\eta t .
$$
Thus the three structural relations follow from $T\ell=q\ell,\ g=-q-t,\ \eta=A^2/(b^2\rho^2)$. Put $I'=\delta B_0,\ J=\beta f/c$. Primes in $I'$ have the meaning in X155.

Commuting on $y,d,u$ gives $Pe,Xe,Ps$, respectively. The final commutator on $e$ is a constraint. There are two extra states
$$
                 w=Xh+A Xs,\qquad r=A Xh .
$$
Use $Pw=-mDh+A(X(Ps)-b_0 Ps-mDs)$ and $Pr=-A m Dh$. The $Xh,Xs$ in the constraint occur only as $H w$. In $Ps$ the terms using $h,s$ are $I'Dh+p_1\delta h+p_u s$. Consequently the unknown derivatives in $Pw$ are $I'Dr+p_1\delta r+p_u w-(p_u/A)r$, smooth even at zero. This also explains why $A$ need never be inverted. Negligible errors propagate by fixed differentiations as in [X155 §1](../X155/continuation.md#1-the-rotational-reference-and-the-error-size).

## 2. Two matrices

Substitute $D=\lambda^2$ formally. Divide each variable by $\lambda$ to its assigned power, with weights
$$
        (y,d,u,e\,;\,s,w,h,r)\longmapsto (0,1,1,2\,;\,3,5,1,3).
$$
Reuse the letters for scaled variables. Let $e_i$ denote the standard columns of length four, numbered from one. The leading equations are
$$
 \begin{aligned}
 P Y&=\lambda(FY+A H e_4 s)+O(1),&
 X Y&=\lambda^2(NY+e_3 s)+O(\lambda),\\
 F&=\begin{pmatrix}
 0&\beta&AcH&0\\0&0&0&1\\B_0&0&0&0\\0&AcHB_0&J&0
 \end{pmatrix},&
 N&=\begin{pmatrix}
 0&0&0&c\\0&0&f&0\\0&cB_0&0&0\\ f B_0&0&0&0
 \end{pmatrix}.
 \end{aligned}                                                      \tag{2}
$$
Indeed $Pe$ gets $JDu+H(h+A Xu)$ in unscaled variables from $X(Py),P(Xy)$, and $Xe$ gets $fB_0D^2y$ from $P(Xd)$. The shift defining $s$ cancels $cB_0De$ in $Ps$. For one unspecified row $V$ the two slow equations read
$$
 \begin{aligned}
 Ps &= VY+p_u s+I'h+O(\lambda^{-1}),\\
 Pw &= A V(NY+e_3s)-A m s+p_u w+I'r+O(\lambda^{-1}).
 \end{aligned}                                                      \tag{3}
$$
The second follows by applying $X$ to the first in the formula for $Pw$ and using (2). In these equations $V$ has support only in $d,u$ because the remaining leading terms in unscaled $Ps$ are multiples of $Dd,Du$. Terms lower by one weight in the $Y$ columns cannot catch up under this operation.

Now
$$
 N^2=c f B_0\,1,\qquad F^2=AcHB_0\,1+(\beta/c)N.                 \tag{4}
$$
Work on $\beta\ne0$. Then $c f B_0<0$, $F$ has four distinct nonzero complex eigenvalues, and $e_4$ is cyclic with determinant $B_0\beta^2$. In particular $F,N$ commute. In $[X,P]Y-b_0PY-mDY$ the leading $\lambda^3$ term is therefore just $e_4(Js+Hw)$. Use $Fe_3=AcH e_1+J e_4$ and $N e_4=c e_1$. Only the fourth equation is a new constraint. Denote the scalar row after dividing by $\lambda^3$ by
$$
             C=Js+Hw+\lambda^{-1}(C_4 Y+\text{slow terms})+\cdots .
$$

## 3. Reading the fast determinant without expanding the row

Write $W$ for the coefficient of order zero of $PY$ on $Y$, and $N_1$ for that of order one of $XY$ on $Y$. At order two the fast columns of the commutator just used give
$$
 e_4 C_4=[F,N_1]+[W,N]-e_3 V-TN-m\,1 .                        \tag{5}
$$
For example $-e_3 V$ comes from $-P(\lambda^2 e_3 s)$, and $X$ on the coefficients in $\lambda F$ costs only order one. No $w,r$ occur in the equations for $Y$ before taking this commutator. The fast part of order zero of $P C$ is
$$
                  L=C_4 F + J V + A H V N .                   \tag{6}
$$

For any power $F^i$, take the trace of $F^i e_4 L$. Both commutators in (5) disappear since $F,N$ commute. The term $-e_3 V F$ cancels the last two terms of (6) in the trace by $F e_3=J e_4+A H N e_4$. Finally $TN-SN$ anticommutes with $N$, where
$$
 S=\tfrac12 T\log(-c f B_0)=q-t+\eta q/(1+\eta).
$$
This follows by differentiating $N^2$ in (4). Conjugate by $N$ to see that this difference also has zero trace against any $F^i$. We have proved
$$
             L F^i e_4=-\operatorname{tr}\big((m\,1+S N)F^{i+1}\big).
                                                                  \tag{7}
$$

Take the spectral projector of any eigenvalue $\mu$ of $F$ in place of $F^i$ by linearity. On this eigenline $N$ acts by $\nu=\pm i\sqrt{-c f B_0}$. Thus the observed component is $-\mu(m+S\nu)$. The test is simply that the real shift $m$ and the derivative of the imaginary transverse speed do not both vanish. Every component is then nonzero. The four shifted rows $L F^i,\ i=3,4,5,6$ are independent by the Vandermonde determinant. If the smaller flux order of $m,S$ at the join is $a$, factor out that power in (7) before specializing, using cyclicity. Their determinant has order $4a$. This argument does not require $C_4,W,N_1,V$, or any of their entries.

## 4. The slow determinant and the degree

The leading kernel of (2) for $P$ has $Y=v s$, $Fv=-A H e_4$. A second consequence of (4) is
$$
                    A H(Nv+e_3)=-J v .
$$
Indeed apply $F$ and use the same two column identities as in (5)–(7). Thus in the leading slow system $Ps=a_s s+I'h,\ Pw=b_s s+p_u w+I'r$, equation (3) gives
$$
        a_s-p_u=Vv=-\frac{H}{J}(b_s+A m).
$$
This is exactly [X155 (19)](../X155/determinant.md#4-the-second-factor), with the same $Ph=0,\ Pr=-A m h$ and observation $Js+Hw$. The change to $s+(H/J)w,\ h+(H/J)r$ now works verbatim.

For clarity, these are the two determinants that survive from the actual eight rows $C,PC,\ldots,P^7 C$. Subtract $v s$ from $Y$ to give diagonal leading blocks $\lambda F$ and zero. Eliminate the bounded upper right block to any fixed negative order by a change $Y\mapsto Y+Q(s,w,h,r)^\top$ with $Q=O(\lambda^{-1})$. At each step left multiplication by $F$ determines the next matrix, with derivatives one order lower. This triangular change leaves the constraint's first fast row in $P C$ and its leading slow equations unchanged. The slow columns stay bounded. Their limits come from (3) on the kernel and the scalar observation. The fast columns in row zero are $O(\lambda^{-1})$, and in row $j\ge1$ have leading row $\lambda^{j-1} L F^{j-1}$. Thus the highest possible exponent is $3+4+5+6=18$. Restoring the original weights gives $(18+8\cdot5-16)/2=21$ in $D$. This is the graph argument of [the review](../X155/REVIEW.md#3-determinant-and-degree). Use [X155 geometry](../X155/geometry.md) for both finite orders, including inflections and zeros of $A$ flat to all orders. Keep the low-mode period conditions and high-mode displacement estimate of [X155](../X155/continuation.md). Nothing here bounds every frequency by a direct meridian inverse.

[Exact check](characteristic.py) • [output](characteristic.txt). The check takes arbitrary lower coefficients in (1), verifies the two symbols, commutator (5), traces (7) and the old fast row identity as well as the slow lift. Run `SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X312 swarm/X312/characteristic.py`.
