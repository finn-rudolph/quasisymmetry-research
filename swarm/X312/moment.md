# A periodic test using only the first moment

**X312 • CLAIM, internally checked.** A shorter argument near constant data in [10](../../lean-pressure/statements/PeriodicMomentRigidity.md). It works for all the quartics, including a zero quartic and either sign of the physical primitive. It needs no smoothness estimates on the constants of the second moment. This is a test of the [periodic alternative](math_cost_map.md#rank-9-and-the-argument-shared-with-15), not a global replacement for X156.

## The identity

Use the notation of 10, with period $L$ and derivative denoted by a prime. Assume just
$$
 w>0,\quad w'=2wx,\quad m'=2y/w,\quad r=x^2+y^2=E-w/4,\quad
 S=xy'-yx'+(E+r)y,
$$
and periodicity. The exact identity
$$
 S m' = \frac{2r}w(E+r-2x')+\left(\frac{2rx}w\right)'            \tag{1}
$$
needs no division by $r$. Indeed substitute $yy'=-wx/4-xx'$ on the left. The difference from the first term on the right is $2(rx'-2Ex^2)/w$, precisely the displayed derivative.

Let $G$ denote the **mean-zero periodic primitive of** $\mu=m-\bar m$ in this note. Thus $G''=m'$ and $\int G=\int mG=0$, with integrals over one period. Test only the first moment
$$
     S''=w\,q(m)+p_3/w-\alpha,\qquad
          q(m)=p_1+2p_2m+p_3m^2 .
$$
Twice integrating by parts and using (1) gives
$$
 2\int \frac rw(E+r-2x')
   =\int G\left[-4r q(m)+\frac{p_3r}{Ew}+4E p_3\mu^2\right].      \tag{2}
$$
Indeed $w-4E=-4r$ and $1/w-1/(4E)=r/(Ew)$. At $w=4E$ both the constant and the linear term in the forcing about $\bar m$ disappear in the pairing. In particular the unknown subtraction $\alpha$ disappears.

## A quantitative consequence

Set $w_*=\min w$, $P=L/(2\pi)$ and
$$
 C=16E\|q(m)\|_\infty+|p_3|/E+16E |p_3|P^2/w_* .
$$
For any solution other than $x=y=0$,
$$
 \boxed{\displaystyle
 E-2\sup x'\ \le\ \tfrac12 C\|G\|_\infty .}                        \tag{3}
$$
Indeed $\int\mu^2\le P^2\int(m')^2\le(4P^2/w_*)\int r/w$ by the periodic mean-zero inequality. Apply this to (2), use $w\le4E$, and cancel the positive integral $\int r/w$. The special case $p_2=p_3=0$ gives $1-2\sup x'/E\le 8|p_1|\|G\|_\infty$. This is the linear forcing for which integrating the row with test function one leaves an arbitrary multiple of $w-\bar w$.

In particular the first moment alone forces $x=y=0$ near any constant circle datum, allowing variation of period and all profiles. More precisely keep $E$ bounded above and away from zero, $L$ bounded above, and $p_3,q(\bar m),q'(\bar m)$ bounded. The last three bounds are independent of shifting $m$ if the polynomial is shifted accordingly. Fix any $\epsilon>0$. For $\|r\|_\infty$ small enough, the only solutions with $\sup x'\le(1/2-\epsilon)E$ are the constant ones. To see it, $w_*=4(E-\sup r)$ and
$$
 \|\mu\|_\infty\le L\|m'\|_\infty,\qquad
 \|G\|_\infty\le L\|\mu\|_\infty\le 2L^2\sqrt{\sup r}/w_*.
$$
The right hand side of (3) tends to zero, contradicting the lower bound on its left. No bound on a high Fourier index is assumed. The condition holds in particular in a $C^1$ neighborhood in $x,y$. The original second moment has no role.

One can also integrate $x'$ out of (2) to expose the obstruction to doing this globally. Its left hand side becomes
$$
            2\int\frac{(E+r)y^2-(3E-r)x^2}{w}.
$$
Indeed $\int rx'/w=2E\int x^2/w$. An estimate from this alone loses the sign once the logarithmic curvature derivative is large. The next question is whether the second moment controls this negative term without a pointwise smallness assumption. For [15](../../lean-pressure/statements/BinormalSliceRigidity.md) the unit drift adds $\int S$ to the left of (2), so the conclusion does not carry over unchanged. The nonconstant waves in [waves.md](waves.md) are an essential check on such an extension.
