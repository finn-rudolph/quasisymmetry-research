# Local periodic rigidity near every unit circle with binormal kernel

**X312 • CLAIM, internally checked.** A positive test of a shorter interface for [14](../../lean-pressure/statements/BinormalMixedRigidity.md) and at some backgrounds of 15, using [12's recurrence](../../lean-pressure/statements/RankOneDisk.md#finite-reconstruction-and-necessary-equations). This continues [the single-mode examples](mixedcircle.md) and parallels the [transverse proof](vcircle.md#4-why-the-test-gives-local-rigidity). The word “local” here refers to a neighborhood in the space of periodic data. The proof of 14 in the repository has a different advantage, since it is global in the data and local on the arclength interval.

## Claim and hypotheses

In the L case, take $h=1,b=j=0$, allow **any** real $e$, and impose just tilt and
$$
                R_{20}=R_{21}=R_{32}=R_{31}=0 .
$$
Keep periodicity. At any constant solution with $K=k^2=1,\ \tau=0$ and period $2\pi$, every sufficiently nearby periodic solution has **constant** $K,\tau,s,f_2$. Here “nearby” allows variation of all the real constants in these equations and of the period. Require the initial values of $K,s,x,Dx,D^2x,y,f_2$ to be close, where $x=D\log k$ and $y=\tau-I$. There is no spatial closure assumption on the new solutions. The statement even holds without the physical inequality $V=H_{04}\ge e^2/8$, although that inequality makes the finite calculation smaller. No fourth displacement or equation prescribing $Df_3$ is used.

The constant shear can be taken to give $d_3=0$ even through $e=0$. In fact $R_{21}$ is
$$
             K(d_3-2es)+2Kx+8xDx+8yDy=0 .
$$
The last three terms sum to a derivative. Set $\alpha=\langle Ks\rangle/\langle K\rangle$ and change disk variable to $y_{\rm disk}+\alpha x_{\rm disk}$. Then $s$ changes to $s-\alpha$ and $d_3$ to $d_3-2e\alpha=0$. This keeps the sheared variable of 12 unchanged, so the recurrence is the same after writing the profile in the new variables. The constant limit now has $s=0$, and $I=1/2$ by tilt. Equivalently first take solutions staying close on one period and then apply this shear. The next paragraph justifies passing from initial closeness to that form even before the shear.

Near the circle the seven quantities above satisfy a smooth autonomous ODE. Use $R_{21}$ to solve for $Dy$ by $8y\ne0$. Differentiate once for $D^2y$. In the second derivative of $R_{21}$ and in $R_{32}$ the columns for $D^3x,D^3y$ are
$$
                 \begin{pmatrix}8x&8y\\4y&-4x\end{pmatrix},
$$
invertible there by $x^2+y^2>0$. This follows also from [the undivided equations of 14](../../lean-pressure/statements/BinormalMixedRigidity.md#theorem). For general $d_3$ these highest derivatives are unchanged, directly from [disk.py](../X157/disk.py). Use $R_{20}$ for $Df_2$, which needs only through $D^2y$, and use $DK=2Kx$ and tilt. This gives continuous dependence on initial values on a full fixed bounded time interval near the limit. No division by $x$ or $e$ is needed.

## 1. One possible frequency at most

Put $H=H_{13}$, $f=f_2$ at the limit. At the constant solution $R_{20}$ fixes $a_3$ and the other rows give $H_{22}=-6V+e(1-P)/4$, $H_{31}=ef-H$. Use frequency $\lambda=in$ with positive integer $n$, $N=n^2$. Let $C,B$ be the first coefficients of $K,y$ respectively. Tilt gives $\delta s=(C+2B)\lambda/N$, $R_{20}$ determines $\delta f_2$ and $x$ has coefficient $\lambda C/2$. Thus $(C,B)\ne(0,0)$ for a nonzero mode. The energy equation gives
$$
             (N-2e)C-4(N+e)B=0.
$$
This has rank one, so normalize by a common phase to make $C,B$ real. In $R_{31}$ the real part is $-12HC$ and in $R_{32}$ the imaginary part is from $-6H(C+2B)\lambda/N$. Thus $H=0$ is necessary. Neither symmetry of the profiles nor constancy of $f_2$ along a perturbation has been assumed.

[The calculation](lperiod.py) obtains the remaining conditions **before** this normalization. Put $D_N=N^2+Ne+3e^2>0$. The linear solutions are as follows.

* If $N+e\ne0$, normalize $C=1$. Then
$$
 \begin{aligned}
 B &= \frac{N-2e}{4(N+e)},\qquad V_N=-\frac{4N^2+12Ne-5N+2e}{96},\\
 P_N&=\frac{4N^3+16N^2e+17N^2+36Ne^2+56Ne+24e^3-12e^2}{8D_N}.
 \end{aligned}
$$
In $R_{31}/\lambda$ after $V=V_N$ the pivot is $-2D_N/(N(N+e))$.
* If $e=-N$, take $C=0,B=1$. Then $V$ is free and the pivot is $-8$, giving
$$
                       P=-(N^2+3N-12V)/N .
$$

At two distinct regular frequencies with squares $N,M$, equality of the $V$ values would give $e=(5-4N-4M)/12$. Substituting in $(P_N-P_M)/(N-M)$ gives a numerator identically one modulo two. For a regular $N$ and exceptional $M=-e$ the analogous numerator, up to a nonzero scalar, is
$$
      (8N-54)M^2+(-8N^2+39N)M+4N^3-5N^2 .
$$
Its discriminant is $N^2(-64N^2+400N+441)$, negative from 9 on, with nonsquare remaining factors $777,1017$ at 1 and 4. Two different exceptional frequencies would require two values of $e$. This proves separation for all constants.

## 2. A cubic obstruction

Use $t$ with $Dt=\lambda t$ and write
$$
              K=1+Ct+ut^2+Ut^3,\qquad
              y=-1/2+Bt+vt^2+Wt^3 .
$$
Only the highest positive frequency at each order matters. This use for real functions is justified in §3. Form $x=DK/(2K)$, solve $Ds=-1-2y/K$ with zero constant and $Df_2$ from $R_{20}$ with constant $f$. At order $a=2,3$ the three rows $R_{21}/\lambda,R_{32},R_{31}/\lambda$ are affine in $(u,v)$ and $(U,W)$ respectively. The two columns agree with the first linearization at frequency $an$, with the factor $a$ restored in the odd rows. Use the first two rows to solve at order two. Denote their two-row pivot by $D$. Write $F$ for the numerator of the order-two augmented determinant and $G$ for that of the order-three augmented determinant after solving order two. The latter is affine in $u,v$ before their substitution.

| Case | $D$ | Variable | Degrees of $\operatorname{Res}(F,D)$ and $\operatorname{Res}(F,G)$ in $N$ | All rational roots in the same order |
|---|---|---|---|---|
| Regular | $-3(4N+e)(20N+12e-5)/2$ | $e$ | 17, 110 | $0,713/100$ and $0,5/4$ |
| $e=-N$ | $-3(8N^2-11N+48V)$ | $V$ | 4, 18 | $0,1,-11/80$ and $0,1$ |

The only positive square left is 1 in the second row. At $N=1$ the second and third numerators there have gcd proportional to $V-1/16$, precisely the lost pivot. There the augmented matrix at order two is
$$
            \begin{pmatrix}3&-6&8\\-13/2&13&-52/3\\63/2&-35/2&310/3\end{pmatrix}.
$$
Use its first and last rows instead. The order-three determinant is $-85789024/819$. This excludes that point too. [Exact output](lperiod.txt) includes the exceptional tests. The determinants with nonzero pivot only involve denominators generated by $N,N+e,D_N,D$ in the regular case, $N,D$ in the other.

**Smaller physical calculation.** If $V\ge e^2/8$, the regular inequality is
$$
       4N^2+12Ne-5N+12e^2+2e\le0 .
$$
Its discriminant in $e$ is $-48N^2+288N+4$, negative for $N\ge9$. At 1 and 4 the degrees of $F,G$ in $e$ are only 8 and 11. Both gcd tests give constants. In the exceptional case put $V=N^2/8+z$, $z\ge0$. At second order the determinant times $N^2/3$ becomes
$$
 N^3(560N^2-1853N+1221)+zN(4608N^2-5784N+528)+z^2(9216N-1152),
$$
positive from $N=4$ on. At 1 the previous direct test suffices. Thus the large resultants in the table are avoidable.

## 3. From finitely many harmonics to nearby periodic rigidity

Use the [normalization argument for the transverse disk](vcircle.md#4-why-the-test-gives-local-rigidity). Here are the details that matter for using it with this ODE. Rescale each period to $2\pi$. Let $\epsilon$ be the supremum distance of the state from its mean for a sequence of nonconstant solutions converging to the constant solution. All fixed positive derivatives are $O(\epsilon)$ by the ODE and periodicity. The normalized mean-free states therefore converge along a subsequence in any fixed smooth norm to a nonzero solution of the linearized equations of mean zero. Section 1 gives precisely one pair of possible frequencies $\pm n$.

The full remainder outside zero and $\pm n$ is $O(\epsilon^2)$ in every fixed smooth norm. At high frequencies invert $ij-J$ in the ODE linearized at the **current mean** with the **current constants and period**, including the time rescaling in $J$. For $|j|>2\|J\|$ this costs at most $2/|j|$, and two more differentiations of the quadratic remainder suffice to sum in each required norm. At each of the finitely many remaining nonzero undesired frequencies the linearized constraints, including tilt and $R_{20}$, are injective by §1. A fixed nonzero minor at the limit stays nonzero. Taylor expansion at the current mean gives the same order-two bound. This uses the differential rows on the entire state, with $x,Dx,D^2x$ linked by definition.

Divide the coefficient at $2n$ by $\epsilon^2$. Its limit, up to the square of the nonzero complex factor in §1, solves the quadratic system of §2. At every other fixed positive frequency different from $n,2n$ the corresponding limit is zero, by injectivity and the absence of quadratic forcing. In particular at $3n$ the equation bounds the coefficient by $O(\epsilon^3)$. After division by $\epsilon^3$ its only limiting sources are $n+2n$ and $n+n+n$. Indeed $-n+4n$ uses a coefficient $o(\epsilon^2)$, and two remainder factors give $O(\epsilon^4)$ using the joint norm bound. Dividing by the cube of the first factor gives the impossible third-order system. This proves the claim without any differentiable parametrization of nearby solutions.

Reproduce from the root with `SW_ULIMIT=1 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X312 -u swarm/X312/lperiod.py`. The script starts from X157's disk generator. All calculations are internal. No conclusion away from these constant backgrounds, nor at arbitrary base period, is inferred.

