# A quantitative alternative to analytic parameter dependence

**CLAIM for review.** This concerns actual sequences, with a
stronger uniform complex **spatial** domain in place of parameter
regularity. It gives both exact helicities, excludes all resonant
or mixed pairs, and gives a relative exponential bound for the
symmetry-breaking part. In particular a counterexample in this
class needs very high orders even if its amplitude is arbitrarily
flat.

## 1. Hypotheses and conclusions

Use the force-free periodic product and gauge (4) in [spin.md](spin.md),
$\sigma/u\to b>0,\ \kappa=O(u)$, $u\downarrow0$. Set
$$
  Y=(R(-t)U-y)/u,\quad V=Z/u+Jy\cdot Y,\quad T=\partial_t,\qquad
  F=(h-1)/(2\kappa),\quad S=\Pi F,\quad g=Q F/u .
$$
Here $V$ is the scalar variation variable and $h$ the squared
length of $X_\tau$. Assume $Y,V$ bounded holomorphic in a fixed
bidisk $|z|,|w|<R_*$ of **independent** $z=y_1+i y_2$ and
$w=y_1-i y_2$, and $|\Im t|<L_*$ with $L_*>0$. Real data are
on $w=\bar z$, $t$ real. The two angular tori have nested smooth
Jordan sections in $|z|\le R_0<R_*$. No rate of approach, lower
size bound, spacing control or parameter expansion is required.

Then for sufficiently small members of the sequence with these
pairs, **both levels are transverse QA**. For any
$R_0<R_1<R_2<R_*$ and $0<L_1<L_2<L_*$ there is $c>0$ such that
$$
                \mathcal N(R_1,L_1)\le
           e^{-c u^{-1/4}}\mathcal N(R_2,L_2) .                    \tag{1}
$$
Here $\mathcal N$ is the norm of the nonequivariant parts of $Y,V$.
For scalars equivariance means invariance under
$(z,w,t)\mapsto(e^{-i a} z,e^{i a}w,t+a)$, for $Y$ the corresponding
rotation of the vector by $-a$. Use the sum of coefficient norms
$$
        \|f\|_{R,L}=\sum_{p,q\ge0,\ n\in\mathbb Z}
                      |f_{pqn}|R^{p+q}e^{L|n|}
$$
in powers of $z,w,e^{it}$, and for vectors take the components
in $e_\pm=(1,\pm i)$ as in double.md. Subtracting the group
average selects the nonequivariant coefficients. Positivity of
the constant in (1) matters, not optimization of the exponent.

Consequently genuine rotation follows if, when nonzero, the
outer norm is at most $\exp(o(u^{-1/4}))$ times the inner norm.
For example this holds if all nonequivariant terms have
$p+q+|n|=o(u^{-1/4})$, or if an interior norm is bounded below
by a power of $u$ whenever nonzero. The conclusion for a vanishing
norm is as in spin §2, including invariance of the two selected
tori. Without a relative condition (1) leaves an exponentially
small possibility, even for individual spatially analytic fields.

## 2. Establishing the leading form

Take converging subsequences on smaller bidisks and strips, using
uniform boundedness, and $\kappa/u\to c_0\ge0$ on a subsequence.
[annulus.md](annulus.md) excludes all cases with resonance.
Center by the positive Hessian construction for $S$ from
[limits §2](limits.md), so $S=S_{\min}+r^2/2$. The centering
and its inverse extend holomorphically near the identity on
smaller bidisks, as also quantified in §3. Write $\widetilde g$
for the signal in these labels. The actual two sections are
circles. In particular the radius intervals used below stay
inside every fixed $R>R_0$ for small $u$.

For both positive limiting radii, separated or merging,
double.md and limits §2 give
$\widetilde g_1\to b z/2$, where the subscript denotes time
frequency. If both shrink, the divided angular coefficients
in limits §2 do the same. For one shrinking circle and one
positive limiting radius the same argument first gives a
holomorphic limit $P(z)$ with $P(0)=0,\ P'(0)=b/2$.
Here is a replacement for the parameter argument in limits §3.
At squared shrinking radius $v>0$ the identity
$$
         \widetilde g_1(z,v/z)\widetilde g_1^*(z,v/z)
                          =\text{positive constant}
$$
holds on the complex annulus $v/R<|z|<R$ by continuation,
where the star conjugates coefficients and interchanges $z,w$.
Positivity was shown for shrinking circles in limits §2.
Thus the first factor has no zeros there. It converges to
$P(z)$ on compact subsets of the punctured disk. By the argument
principle about any purported nonzero zero of $P$, there is
none. The constant modulus on the positive outer limiting
circle now gives $P=bz/2$ by the maximum principle for $P/z$
and its reciprocal.

The winding is therefore one on both circles, including shrinking
ones by limits §2, hence the two QA helicities by spin §1.
As in limits §4 all other limiting time coefficients are
equivariant, and so are the limiting $Y,V$ by spin (2).
Thus $\mathcal N(R,L)\to0$ on every smaller bidisk and strip.
Indeed on compact subsets of the real disk the first variation
satisfies the same limiting equations, the holomorphic extensions
are unique, and convergence in the indicated norm follows by
Cauchy estimates from convergence on slightly larger domains.
This conclusion applies to all subsequences.

## 3. Estimates on a shrinking analytic domain

In the proof take $R,L$ in fixed compact intervals strictly
inside the upper bounds and with $R$ bounded away from $R_0$,
$L$ away from zero. Allow finitely many domain losses of size
$\delta$ in both variables, with $0<\delta<1$ small and
$u\le\delta^4$. Write $N=\mathcal N(R,L)$. In what follows
constants are uniform on these intervals. Ordinary derivatives
of the full data of any fixed order are uniformly bounded here
from the larger original domains. The norm is an algebra norm.
Each derivative costs at most $C/\delta$ after a loss, also for
the angular operator $D_s=i(z\partial_z-w\partial_w)$. The
projections to time modes, equivariant modes, or angular indices
have norm at most one. For complex conjugation on real arguments
use the star operation extended by time frequency reversal.

Write superscript $\perp$ for the nonequivariant projection.
The bulk equations and the scaled strength have the form
$$
 \begin{split}
   \operatorname{div}Y&=f,\qquad \nabla V+(T+2J)Y=p,\\
   g&=TV+y\cdot Y+(\sigma/u)\Re(ze^{it})+e_0,\\
   \|f^\perp,p^\perp,e_0^\perp\|&\le C u\delta^{-1}N .             \tag{2}
 \end{split}
$$
The expressions on the right in the bulk rows have zero time
mean, since the left sides do by gauge. To check the estimate,
take the Taylor expansion at the seed of the regular equations
in spin §1 and double §1, keeping the exact linear terms and
dividing by $u$. A variation of $Y,V$ then enters the remainders
with a factor $O(u)$ and at most one derivative, since $\sigma/u$
and $\kappa/u$ are bounded. Terms depending only on parameters
are equivariant. Taking the difference from evaluation on the
equivariant projection gives (2) by the algebra estimate. All
uses of analytic functions near constants here follow by
absolutely convergent power series on smaller domains.

For the centering, $S=zw/2+u^2 S_2$ where $S_2$ is uniformly
bounded with all fixed derivatives and
$\|S_2^\perp\|\le C\delta^{-1}N$. This follows by averaging
the strength expansion in (2) before applying $Q$, since the
first-order variation has zero mean. The critical centre
has displacement $O(u^2 N)$, by evaluating the nonequivariant
first derivative at zero with a fixed radius margin. The matrix
under the square root of the Hessian construction differs
from the identity by $O(u^2)$ and from its equivariant counterpart
by $O(u^2\delta^{-3}N)$ in norm. Indeed compare with the same
construction made on the rotation average of $S$, using two
derivatives of the preceding estimate, integration along line
segments from the centre, and the displacement bound. The
same estimates hold after taking the matrix square root and
forming the near-identity coordinate map.

For clarity, composition by the identity plus a displacement of
norm $C u^2$ on a smaller domain is bounded by the larger norm
after a further $\delta$ loss. This follows by substitution in
the power series using $R-\delta+C u^2\le R$ in each independent
argument. For inversion iterate the negative displacement composed
with the identity plus the preceding inverse displacement.
On the ball of radius $C' u^2$ for a sufficiently large fixed
$C'$ this is a contraction by the uniform $O(u^2)$ derivative
bound on the whole displacement. Thus the estimates for the
map and its difference with the equivariant one hold for
the inverse as well. It follows that
$$
             \|\widetilde g^\perp-g^\perp\|
                          \le C u^2\delta^{-3}N .                 \tag{3}
$$
Indeed the nonequivariant part of $g$ from (2) costs one more
derivative when evaluated at shifted points, and its shift
is $O(u^2)$. For the equivariant part use the inverse map
difference and the uniform derivative bound. These operations
use only a fixed number of losses as above.


## 4. Separating the harmonic part

Applying planar curl to (2) gives
$T\operatorname{curl}Y^\perp=\operatorname{curl}p^\perp-2f^\perp$.
The mean-zero inverse $T^{-1}$ is bounded. Therefore divergence
and curl of $Y^\perp$ are bounded by $C u\delta^{-2}N$.
The same bound holds for their time derivatives by (2).
In the two vector components of $Y^\perp$ this controls
$\partial_w Y^\perp_+$ and $\partial_z Y^\perp_-$, and likewise
after $T$. Integrate from zero in those variables. The resulting
part $Y^M$ and $TY^M$ have this same bound since integration
of one power series variable costs a bounded factor. The
remaining field $Y^H$ has its $+$ component holomorphic in $z$
only and its $-$ component holomorphic in $w$ only. These
operations keep precisely the indicated nonequivariant type.

Let $V^H$ be the solution of
$\nabla V^H=-(T+2J)Y^H$ with the same centre value as $V^\perp$.
It exists by separate-variable integration. By (2),
$\|V^\perp-V^H\|\le C u\delta^{-2}N$, integrating the small
gradient along radial segments. Equations (2),(3) then give
$$
    \widetilde g^\perp=D+E,\qquad
    D=TV^H+y\cdot Y^H,\qquad \|E\|\le C u\delta^{-3}N,\qquad
    \|D\|+\|\widetilde g^\perp\|\le C\delta^{-1}N .                \tag{4}
$$
Here $D$ is harmonic in space. Also in the same norms
$$
                    \|Y^H,V^H\|\le C\|D\| .                     \tag{5}
$$
Indeed for the harmonic potential of $Y^H$ at spatial index
$j\ne0$ and time index $n\ne0$ use the multiplier in spin (2).
Dividing by it absorbs both $|j|$ from the spatial gradient
and $|n-2\operatorname{sign} j|$ from $V^H$, with a bounded
factor $1/R$ if needed. The only zero multipliers are equivariant.
At $j=0$ the constant in $V^H$ is recovered via $T^{-1}$.

## 5. Uniformly in the sizes and separation of the two circles

For angular index $j$, take the trace at squared radius $v$
and divide its coefficient by $v^{|j|/2}$. Denote the result by
$\mathcal T_j(v)$. For $j\ge0$ this is summation of the coefficients
of $z^{j+q}w^q$ against $v^q$ and the rule for $j<0$ interchanges
$z,w$. Uniformly for $0\le v\le v_*$ where $v_*<R^2$ with a
fixed margin and both circles are included, the sum of these
absolute values with weights $R^{|j|} e^{L|n|}$ over angular
and time indices is bounded by the analytic norm. So is the
sum after **one $v$ derivative**, up to a constant, since
$q v^{q-1}/R^{2q}$ is bounded. The same bounds apply with
supremum in $v$ taken termwise. Here $R,L$ denote the current
radii after any losses.

Write the equivariant part of $\widetilde g_1$ as $z a(zw)$.
The function $a(v)$ tends to $b/2$ in $C^1$ on $[0,v_*]$
by §2. For $j\ge1$ take $\mathcal T_j$ of the squared modulus
of $\widetilde g_1$. At both selected squared radii the result
is zero. The terms linear in the harmonic $D_1$ are
$$
              \bar a(v) v\, d_{1+j}+a(v)\bar d_{1-j}
$$
where $d_k$ is the coefficient of $z^k$ for $k\ge0$ or
$w^{-k}$ for $k<0$ in $D_1$. All other nonconstant contributions
in this row have weighted sum, including first $v$ derivatives,
bounded by
$$
                C (u\delta^{-3}+\delta^{-2}N) N
$$
by (4) and the algebra norm, since they are linear in $E$
or quadratic in $\widetilde g^\perp$. Divide by $a(v)$ and
difference between the two radii, dividing by the difference
of the squared radii. The real part of the corresponding
divided difference of $v\bar a(v)/a(v)$ is at least $1/2$
for small $u$. Thus $d_{1+j}$ is bounded by the indicated
error and then so is $d_{1-j}$, in weighted sum (the shift by
one costs a fixed factor). There is no $d_1$ by projection.
We obtain
$$
              \|D_1\|+\|\widetilde g_1^\perp\|
                        \le C\delta^{-3}(u+N)N .                 \tag{6}
$$

For $n\ge2$ use just one circle. The common translated profile
on it gives the exact identities
$$
\begin{split}
 \widetilde g_1 D_s\widetilde g_n
          -n(D_s\widetilde g_1)\widetilde g_n&=0,\\
 \widetilde g_1^* D_s\widetilde g_n
          +n(D_s\widetilde g_1^*)\widetilde g_n&=0.
\end{split}
$$
Here the star on the individual coefficient is spatial conjugation.
Replace the first mode by its equivariant part and the $n$-th
mode by its equivariant part plus $D_n$. By (4),(6), all the
errors summed with the indicated space and time weights are
bounded by $C\delta^{-4}(u+N)N$ after one further domain loss,
absorbing $D_s$ and $n$ by the corresponding strip or radius
loss. This uses uniform bounds on the full signal. Products
of the equivariant terms in each equation cancel identically.
For every spatial $j\ge0$, $j\ne n$, in $D_n$, take
$\mathcal T_{j+1}$ in the first row. Its multiplier is
$i(j-n)a(v)$. For $j<0$ take $\mathcal T_{j-1}$ in the
second row giving $i(j-n)\bar a(v)$. In both cases the
modulus is bounded below and the shift costs a bounded
weight ratio, even for radii arbitrarily close to zero.
The index $j=n$ is absent. Conjugation covers negative times.
This proves the same error bound for the full norm of $D$.

## 6. Iteration

Combining (4)–(6) and the bounds on the remaining pieces of
$Y^\perp,V^\perp$, for fixed constants $C,C_0$ we have
$$
    \mathcal N(R-C_0\delta,L-C_0\delta)
           \le C\delta^{-4}(u+\mathcal N(R,L))\mathcal N(R,L) .    \tag{7}
$$
The estimates used a bounded number of losses and all narrower
radii can be kept in the specified compact intervals.

Start at $R_2,L_2$ and write $N$ for the current norm. While
$N>u$ take $\delta=K N^{1/4}$, for $K\ge1$ fixed with
$2C/K^4<1/2$. This halves the norm by (7), with total loss
$O(\mathcal N(R_2,L_2)^{1/4})=o(1)$. Then take
$\delta=K u^{1/4}$. Each step again halves the norm,
and at least a fixed positive multiple of $u^{-1/4}$ such
steps fit in the remaining margins down to $R_1,L_1$.
This proves (1).

A uniform complex bidisk is stronger than local real analyticity
even when the latter holds uniformly on compact subsets of the
real chart. Establishing an estimate such as (7) in ordinary
smooth norms would have to address the very weak control of a
high angular Fourier coefficient on a much smaller real circle.
Here the comparison of the *divided* traces is possible because
the full power series converges in the indicated norm.

