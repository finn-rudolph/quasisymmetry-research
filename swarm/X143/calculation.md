# Physical traces on the closed-line branch

These conventions apply to [the fixed-germ argument](germs.md) and [the one-radius argument](one_radius.md). Both are CLAIMs for review. The coefficient checks below use exact rationals.

## Coordinates and equations

I use [de Lacy and Sato](https://arxiv.org/pdf/2611.16688), Lemma 2.1, Definition 2.2 and Remark 3.2. Let $z=y_1+i y_2=r e^{i\alpha}$, $\zeta=a_1+i a_2=e^{2it}z$, and take $X$ in the frame $(e_R(t),e_\phi(t),e_z)$. The first terms are $(1,0,0)$ and $(a_1,-a_2,a_2)$. Derivatives in magnetic time hold the labels fixed and include differentiation of the frame. Use the orientation $(y_1,t,y_2)$ for volume. The equations are
\[
 \det(X_{y_1},X_t,X_{y_2})=1,\qquad
 X_{tt}\cdot dX-X_t\cdot dX_t=dp,\qquad p_t=0 ,
\]
where $d$ here differentiates the labels. Write $B=X_t$, $F=B\cdot B$, $b=B\cdot dX$. Thus $\partial_t b=d(F+p)$ and
\[
 \langle F\rangle_t=1-p,\qquad
 W=X_{y_1}\cdot B_{y_2}-X_{y_2}\cdot B_{y_1}
\]
is independent of $t$. The normalization of the average follows from the axis. I call $k=m-2n$ the sector of a scalar term $r^d e^{i(n\alpha+mt)}$. In frame components the sector is the frequency of $t$ with $a$ fixed. Sectors add under products and are preserved by the recursion in $a$, including the pressure correction. Sector zero alone gives an axisymmetric field since changing $t$ at fixed $a$ rotates $X$ and $B$ together.

Use independent complex columns
\[
 H_{N,k,+}=(1,i)c\,e^{ikt}\zeta^N,\qquad
 H_{N,k,-}=(1,-i)c\,e^{ikt}\bar\zeta^N .
\]
These pairs are planar (radial and vertical) components. For the brief's real potential $c_{N,k,+}=g_{N,k}/2$ and $c_{N,-k,-}=\overline{c_{N,k,+}}$.

## The trace in an unnormalized angle

Set $s=\sqrt{-p/2}$. Write the contour as $r=sR(s,\alpha)$ in the original labels. A fixed orientation-preserving linear change of the two labels before this polar parametrization changes volume by a constant that cancels below. For a quadratic pressure maximum this graph exists for small $s>0$. The same formulas for normalized density hold if a different monotone radial coordinate is used throughout. Define
\[
 j=R(R+sR_s),\qquad J=j/\langle j\rangle_\alpha,\qquad
 A=X_t\cdot\partial_\alpha X
\]
on this graph. Here $\partial_\alpha$ includes the contour derivative. The normalized label has differential $J\,d\alpha$ on the torus. The transverse test of [S5, §1](../../rounds/R21/strategy/strategy.tex) in the old angle therefore reads
\[
 F_\alpha+v F_t=0,\qquad A+v F=C J .
\]
Indeed $v$ here equals $J$ times the normalized time component, and $A_t=F_\alpha$. A parallel symmetry with nonconstant strength is excluded by $\langle F\rangle_t=1-p$.

The leading term of the time coefficient $f_2$ is $-r e^{i\alpha}$ in the original polar coordinates, or minus the complex label after a linear change. It never vanishes on sufficiently small contours and winds once. From $f_2'=-2ivf_2$ the mean of $v$ must be $-1/2$. Writing $f=1-p$ on the torus, averaging the second equation now determines the only candidate
\[
 C=\langle A\rangle_{\alpha,t}-f/2,\qquad
 v=(CJ-\langle A\rangle_t)/f .
\]
Thus test
\[
 S=(F_\alpha+v F_t)/i,\qquad
 T=A-\langle A\rangle_t+v(F-f).
\]
The second equation is exactly $T=0$ with this choice, and $\partial_t T=iS$, $\langle T\rangle_t=0$. In particular it suffices to use $S=0$ after the indicated averaging. This incorporates label dependence even for perfectly translated line profiles. Equivalently one can start by extracting the phase from harmonic two. With $\Lambda=\partial_\alpha/i$ and $H=f_2 f_{-2}$, constancy of amplitude gives $\Lambda H=0$, and agreement with the above $v$ requires
\[
 4vH+f_{-2}\Lambda f_2-f_2\Lambda f_{-2}=0.
\]
Both expressions are checked against the two second-harmonic rows of $S$ in the code. Clearing the nonzero denominator keeps the result Laurent polynomial at each degree.

## Exact computation

From repository root run

~~~sh
swarm/sw run X143 swarm/X143/ninth.py
swarm/sw run X143 swarm/X143/corner.py
swarm/sw run X143 swarm/X143/trace.py linear 10
swarm/sw run X143 swarm/X143/trace.py control 10
swarm/sw run X143 swarm/X143/trace.py mixed 10
swarm/sw run X143 swarm/X143/trace.py ellipse 10
~~~

The saved outputs are [ninth](ninth.txt), [corner](corner.txt), [linear](linear.txt), [control](control.txt), [mixed](mixed.txt) and [ellipse](ellipse.txt). Add `--dump` to a trace command for every coefficient. Each table digest is SHA256 of the sorted rows alone, one space between columns, newline at each end of row. Columns are degree, label frequency, time frequency, variation tag and rational coefficient. Tag zero is the ordinary solution, other tags are independent complex derivatives. The pressure table uses the radius before the contour substitution (after the linear change if any). $R,J,v$ go through degree $D-1$, $p$ through $D+1$, $F,A,S,T$ through $D$ and the cleared amplitude and phase tests through $D+1$. The unknown degree $D$ of $v$ cancels out of $T$.

[Ninth check](ninth.py) constructs Cartesian positions from the published quadratic input and its periodic primitive and differentiates all three Cartesian coordinates before squaring. The cubic pressure of Appendix A gives $r=s+7\epsilon^2 s^2\sin\alpha/24+O(s^3)$. With $u=e^{i\alpha}$ the result through degree two is
\[
 f_2=-ru+O(s^3),\qquad f_9=i\epsilon s^2 u^2/4+O(s^3).
\]
A nonzero ninth harmonic would have to wind $9/2$ times. This reproduces the reviewed fixed-$\epsilon$ test.

[Equilibrium engine](laurent.py) uses $(z,\bar z,e^{it})$ Laurent monomials with $X=(u,iv,iw)$ and $B=(ia,b,c)$ in the rotating frame, allowing rational arithmetic throughout these tests. It solves the determinant, force-potential and $W$ recurrences and checks the two original force equations independently of the radial contraction used in the solve. All differentiated bulk equations are checked through $D$ from $X$ through $D+1$. [Contour engine](trace.py) reverts the pressure, differentiates $X$ after substitution, and checks the mean, density and both phase identities. No angular cutoff or product cutoff in the nonlinear inputs is used apart from the transverse degree. The linear case uses square-zero tags.

* The linear run includes both signs in every sector $0,\pm2,\pm4$ at $N=2,\ldots,11$. All sector-zero columns give zero residual. For the positive sign $m=0$ ($N=2,k=-4$), the first $S$ is $4/3$ at $(d,n,m)=(1,1,-2)$. For $m=2$ ($N=2,3$, $k=2-2N$) it gives $2$ at $(N,N,2)$ and $-2N^2$ at $(N,N-2,-2)$. In other nonzero sectors with $m\ne0,\pm2$ the direct row is $k$ at $(N,N,2N+k)$, sometimes accompanied by second harmonics. Negative signs follow by conjugating the input and negating the reflected $S$ coefficient, as $S$ includes division by $i$. There are 1,960 nonzero residual coefficients through order ten.
* The nonlinear control uses $c_{2,0,+}=1/5$, $c_{3,0,+}=-1/4$ and conjugates. Both tests vanish through order ten.
* The mixed run uses $(N,k,c)=(2,-2,1/3),(2,2,1/5),(3,-4,-1/7),(3,4,1/2),(2,0,1/6)$ in the positive sign, with conjugates. At degree two the $(n,m)=(2,6),(0,2)$ rows of $S$ are $2/5,4/3$, with opposite reflected rows. The $(2,2)$ residual cancels at that degree. Through degree ten there are 764 nonzero terms of $S$ with time support reaching $\pm38$.
* The ellipse run puts all four sectors into $H_2$, in increasing $k$ with positive-sign amplitudes $252/625,1/3,1/5,1/7$, plus conjugates. The first forces $p_2=-2[(31y_1/25)^2+(17y_2/25)^2]$. Use polar labels in this scaled plane. The $(1,-2)$ row at degree one is $350/527$, with opposite reflected row. Through degree ten there are 3,962 nonzero terms of $S$ with time support reaching $\pm56$.

These jet checks stand separately from any claim about a converged trace at a selected radius.

[Corner check](corner.py) verifies the pure-term extraction of the inputs, the exceptional second-harmonic transfer in [band4.md](band4.md) and the additional time $-4$ compatibility row. One check treats the sector-zero amplitudes as independent complexified inputs, the others pair them to make real backgrounds. It also verifies the $m=-2$ relabeling column through the first two possible trace orders for $N=2,\ldots,6$. Higher powers or other degrees of such an input need not be pure gauge unless the relabeling is prolonged.
