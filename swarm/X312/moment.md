# A periodic test using only the first moment

**X312 • CLAIM, internally checked.** A shorter argument near constant data in [10](../../lean-pressure/statements/PeriodicMomentRigidity.md). It works for all the quartics, including a zero quartic and either sign of the physical primitive. The first test needs no information from the second moment. The last section uses both moments and no derivative bounds on the data. This is a test of the [periodic alternative](math_cost_map.md#rank-9-and-the-argument-shared-with-15), not a global replacement for X156.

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
 C_*=16E\|q(m)\|_\infty+|p_3|/E+16E |p_3|P^2/w_* .
$$
For any solution other than $x=y=0$,
$$
 \boxed{\displaystyle
 E-2\sup x'\ \le\ \tfrac12 C_*\|G\|_\infty .}                        \tag{3}
$$
Indeed $\int\mu^2\le P^2\int(m')^2\le(4P^2/w_*)\int r/w$ by the periodic mean-zero inequality. Apply this to (2), use $w\le4E$, and cancel the positive integral $\int r/w$. The special case $p_2=p_3=0$ gives $1-2\sup x'/E\le 8|p_1|\|G\|_\infty$. This is the linear forcing for which integrating the row with test function one leaves an arbitrary multiple of $w-\bar w$.

In particular the first moment alone forces $x=y=0$ near any constant circle datum, allowing variation of period and all profiles. More precisely keep $E$ bounded above and away from zero, $L$ bounded above, and $p_3,q(\bar m),q'(\bar m)$ bounded. The last three bounds are independent of shifting $m$ if the polynomial is shifted accordingly. Fix any $\epsilon>0$. For $\|r\|_\infty$ small enough, the only solutions with $\sup x'\le(1/2-\epsilon)E$ are the constant ones. To see it, $w_*=4(E-\sup r)$ and
$$
 \|\mu\|_\infty\le L\|m'\|_\infty,\qquad
 \|G\|_\infty\le L\|\mu\|_\infty\le 2L^2\sqrt{\sup r}/w_*.
$$
The right hand side of (3) tends to zero, contradicting the lower bound on its left. No bound on a high Fourier index is assumed. The condition holds in particular in a $C^1$ neighborhood in $x,y$. The original second moment has no role.

One can also integrate $x'$ out of (2) to expose the obstruction to doing this globally. The left side of (2) becomes
$$
            2\int\frac{(E+r)y^2-(3E-r)x^2}{w}.
$$
Indeed $\int rx'/w=2E\int x^2/w$. An estimate from this alone loses the sign once the logarithmic curvature derivative is large. The next question is whether the second moment controls this negative term without a pointwise smallness assumption. For [15](../../lean-pressure/statements/BinormalSliceRigidity.md) the unit drift adds $\int S$ to the left of (2), so the conclusion does not carry over unchanged. The nonconstant waves in [waves.md](waves.md) are an essential check on such an extension.

## A second test without a derivative assumption

There is a complementary obstruction when $x,y$ are small but may vary rapidly. Write $M=\sqrt{\max r}>0$, $\kappa=\min w$, $W=\max w$. Then the first moment and periodic data above require
$$
          \frac{\min r}{\max r}
           \ \le\ \frac{256 W}{\kappa^3}\,\|S'\|_\infty .           \tag{4}
$$
This bound uses nothing from the second moment. In fact (4) holds before specifying the forcing for $S''$.

It is automatic if $\min r=0$. Otherwise define $\lambda_*$ by
$$
  x'=\lambda_* y-w/4,\qquad y'=-\lambda_*x.
$$
This is possible since differentiating energy gives $x(x'+w/4)+yy'=0$. Put $B=w\lambda_*$. Directly $S=2Ey-r\lambda_*$, so
$$
             B'=-w S'/r,\qquad
             x'=By/w-w/4 .
$$
Let $B_*=\kappa^2/(8M)$. Where $|B|\le B_*$, $x'\le-\kappa/8$. Thus such an interval has length at most $16M/\kappa$ on the periodically extended line.

* If $|B|$ ever reaches $B_*/2$ or less, move forward to the first $|B|=B_*$. This must occur by the length bound. Therefore $\|B'\|_\infty\ge\kappa^3/(256M^2)$.
* Otherwise $B$ has fixed sign. Use periodicity of $m$ and integrate by parts to get
$$
       0=\int y/w=\int\frac{x'+w/4}{B}
        =\int\left(\frac{xB'}{B^2}+\frac w{4B}\right).
$$
Hence $M\|B'\|_\infty/\min |B|\ge\kappa/4$, giving the stronger lower bound $\kappa^3/(64M^2)$.

Combining either with $|B'|\le W\|S'\|_\infty/\min r$ proves (4). In the bounded regimes above the first moment gives $\|S'\|_\infty\le L\|S''\|_\infty=O(M)$ since the oscillation of $m$ is $O(M)$ and that of $w$ is $O(M^2)$. In the linear case $\|S'\|_\infty\le4L|p_1|M^2$. Thus any sequence of nonconstant solutions with $M\to0$, even without **any** derivative smallness, must have $\min r=O(M^3)$, or $O(M^4)$ for linear forcing. It must also have $\sup x'\ge E/2-o(1)$ by (3). These restrictions locate the difficulty in a periodic proof at rapidly turning data with $x,y$ very close to a simultaneous zero. They do not exclude that regime.

## Removing the derivative condition by using both moments

Here is a stronger result in the physical range. **CLAIM, written argument.** Consider any family of the data of 10 with $E$ bounded above and away from zero, $L$ bounded above and all profile constants bounded after the harmless shift to $\bar m=0$. In particular the constants $g,\lambda,C$ below are bounded. The means $\alpha,\beta$ are determined. If $|g|$ is bounded away from zero, the two moments already exclude all sufficiently small nonzero $M$, with **no bounds at all on derivatives**. For [09](../../lean-pressure/statements/ZeroHessianMoments.md) on a closed axis the condition on $g$ is automatic for small $M$.

Suppose otherwise along a sequence $M\to0$, $M>0$. Use the actual second moment, with $G_1$ denoting 10's $G$ to distinguish it from the primitive in (2). Write
$$
 H=(x'-2y^2)^2+(y'+2xy)^2-w^2/16,\qquad
 G_1=g-H-\lambda S=w(\mathcal T+C y+mS').
$$
Here $C$ is the constant of 10. The parameters and extrema may vary along the sequence. We use uniform estimates. Since $m'=O(M)$, $m=O(M)$, $w'=O(M)$ and $w=4E+O(M^2)$, the two centered equations and their derivatives give
$$
       S',S'',S''',\mathcal T',\mathcal T''=O(M).
$$
No derivatives of $x,y$ enter these bounds.

**Step 1. Control the speed in the $(x,y)$ plane.** First $S=O(M)$. If $|S|>2EM$ everywhere, then $r>0$ and $B=w(2Ey-S)/r$ has fixed sign. In the last integral of the proof of (4), $|xB'/B|=|xS'/(2Ey-S)|$ must reach at least $\kappa/4$. Thus $\min |S|\le 2EM+4M\|S'\|_\infty/\kappa$. This bound holds also in the complementary case. Use the bounded period and the bound on $S'$.

We claim that $H=o(1)$ uniformly. The equation for $G_1$ gives
$$
          \operatorname{osc}H=O(M+M^2\|H\|_\infty)
$$
by $\|\mathcal T\|_\infty=O(1+\|H\|_\infty)$ and $\operatorname{osc} w=O(M^2)$. If the claim fails, pass to a subsequence on which $H$ is bounded away from zero with fixed sign. On $r>0$ write $h=2y-\lambda_*$ as above. Directly
$$
       H=hS,\qquad S=r h+w y/2,\qquad S'=r h'.
$$
At $r=0$, twice differentiating the energy gives $x'^2+y'^2=-E x'$ so $H\le0$ there. Thus if $H$ stays positive away from zero, $r$ never vanishes and $|h|\sqrt r$ stays bounded below by the first two identities. Hence $|\lambda_*|\sqrt r$ also stays bounded below. Again $B$ has fixed sign, but now $|xB'/B|\le\|S'\|_\infty/(|\lambda_*|\sqrt r)=O(M)$ everywhere, impossible.

If $H$ stays negative away from zero, choose a point with $y=0$ by periodicity of $m$. It has $r=0$, since otherwise $H=r h^2$ there. At that point $S'=E y'=O(M)$. The relation $x'^2+y'^2=-E x'$ and the negative bound on $H$ imply $x'=o(1)$ and $H=-E^2+o(1)$ there. The lower bound $H\ge-w^2/16$ and the oscillation estimate give $H=-E^2+o(1)$ everywhere. Hence $\|x'\|_\infty=o(1)$, contradicting (3). This proves the claim. In particular
$$
                x'^2+y'^2=E^2+o(1)                               \tag{5}
$$
uniformly, since the two derivatives are now bounded.

**Step 2. Compare all maxima of $r$.** In fact $S=o(M)$ uniformly. Otherwise $|S|\ge c M$ on some interval of fixed positive length by the derivative bound on the periodic line. There $r>0$, $h=H/S=o(1/M)$ and $x'=(2y-h)y-w/4=-E+o(1)$, impossible. Since $S'''=O(M)$, fixed-step second differences followed by shrinking the step give $S''=o(M)$. The first differences give $S'=o(M)$ too.

At any zero of $x$ with $r>0$, $y'=0$ and $|x'|=E+o(1)$ by (5). At $r=0$ one has $x'=-E+o(1)$ by the twice differentiated energy. In particular all zeros of $x$ are simple. A constant $w$ would already imply $x=y=0$ by energy and periodicity of $m$. Therefore the zeros alternate between strict maxima and minima of $r$, since $r'=-wx/2$.

At a maximum put $d=x'=E+o(1)$ and $Y=y\ne0$. All the following estimates are uniform even if $|Y|\ll M$. At that point
$$
 \lambda_*=(d+w/4)/Y,\quad
 h=2Y-\lambda_*,\quad S=Y(E+r-d)=o(|Y|),\quad
 h'=S'/Y^2,\quad h''=S''/Y^2.
$$
Since $w'=y'=0$, differentiating the equation for $G_1$ once gives
$$
 (h+S/Y^2+\lambda) S'=-w(\mathcal T'+m'S'+mS'').
$$
The coefficient on the left times $Y$ is $-2E+o(1)$, so $S'=O(M|Y|)$ here. Consequently $Y H''=Y(h''S+2h'S'+hS'')=o(M)$. Differentiate the equation for $G_1$ twice, using $w''=2wd$, $m''=0$, $y''=-(d+w/4)d/Y$. This gives
$$
 -H''-\lambda S''=
    2dG_1+w\{\mathcal T''-C(d+w/4)d/Y+2m'S''+mS'''\}.
$$
Multiply by $Y$ and use $G_1=g+o(1)$. It follows that
$$
                      C=\frac{g}{4E^2}Y+o(M)                     \tag{6}
$$
at **every** maximum. At one of them $Y=\pm M$. Because $|g|$ stays bounded below, all maxima have the same sign of $y$ and $|Y|=M+o(M)$.

**Step 3. Use the mean of the tilt derivative.** Between two consecutive zeros of $x$, $r$ is strictly monotone. Each such interval has length $O(M)$. Here is a bound uniform in their number. Where $|x|/\sqrt r\ge\delta$ with any small fixed $\delta>0$, use $|(\sqrt r)'|=w|x|/(4\sqrt r)$ and monotonicity. Where the ratio is smaller, $xx'+yy'=-wx/4$ gives $|y'|=O(\delta)$, hence $|x'|$ is bounded below by (5). The derivative of the positive ratio is
$$
      \frac{\operatorname{sgn}x}{\sqrt r}\left(x'+\frac{wx^2}{4r}\right),
$$
which has magnitude at least $c/M$ for sufficiently small $\delta$. No component with ratio below $\delta$ can have both endpoints in the interior, since its ratio would have to turn. This proves the length bound.

On each of these monotone intervals the relation $S=2Ey-r\lambda_*$ gives
$$
                (y/r)'=x(S-2r y)/r^2 .
$$
Integrate using $r'=-wx/2$ from the maximum value $r_*=Y^2$ down to any $r>0$. It follows that
$$
 \left|y-\frac{r}{r_*}Y\right|
   \le \frac2\kappa\left(\|S\|_\infty+2M r\log(r_*/r)\right)=o(M).
$$
By continuity the same bound holds at an endpoint with $r=0$. Thus the part of $y$ opposite to the common sign is uniformly $o(M)$. At the maximum end, a subinterval of length at least $c_1M$ has magnitude at least $c_2M$ with the common sign. Indeed $|y'|$ is bounded by (5), and the entire interval has length at least $c_3M$ because $x'$ changes sign at its ends, so somewhere $|x|/\sqrt r\ge\delta$. If the ratio is large only when $r<M^2/2$, the travel from $r_*$ already takes length at least $c_3M$ by $|r'|=O(M)$. Otherwise $|x|$ reaches a fixed multiple of $M$ and $|x'|$ is bounded. The positive contribution in the common orientation therefore dominates the opposite one on **each** interval. This contradicts $\int y/w=0$ and finishes the argument.

**Why the physical $g$ works.** In 09 put $\tau_0=\lambda_0/2$, $k_0=2\sqrt E$. For the Frenet frame, $(\tau_0 T+k_0\mathbf L)'=(\tau_0 k-k_0\tau)\mathbf N=O(M)$. Thus this vector varies by $O(M)$ along a period. Its dot product with $T$ equals $\tau_0$, while the tangent has zero mean by spatial closure. Hence $\tau_0=O(M)$ and $g=2E^2-\lambda_0^2E/2$ stays positive away from zero. The origin of $m$ may be fixed by its mean. This gives a direct small-amplitude proof for bounded physical parameters. It leaves large-amplitude data and the abstract regime $g\to0$ to [X156](../X156/rigidity.md).
