# Which radial pressure derivatives rule out a high mode?

**CLAIM, internally checked.** A local answer for the [current-carrying cylinder](cylinder.md) and its [finite-jet realizations at angular supports](turning.md). It complements the general [rotation theorem](endpoint/theorem.md), whose proof does not use a symmetry of the background near a test orbit.

**Result.** Take $C^{19}$ radial references
$$
 B=\rho^{-1}e_\phi+Z(\rho)e_y,\quad K=\partial_\phi,\quad
 p=-Z^2/2,\quad \Psi'=-\rho Z
$$
and evaluate at $(\rho,y)=(1,0)$. Consider a sequence with
$$
       0<|Z|=o(|Z'|),\qquad |Z'|\to0,\qquad
                            |Z''|/|Z'|\longrightarrow\infty . \tag{B1}
$$
These are the small-slope and large-current-gradient conditions in this model. Indeed $s\asymp |Z'|$ and $J=-Z'/(\rho F)$ with $F=\rho^{-2}+Z^2$ here. For every sufficiently late reference the following linearized test kills the **value** of every $C^{18}$ mode $|n|\ge2$ at the support. No axial Fourier ansatz is needed.

Write $W=e^{in\phi}(a,b,c)$ in physical cylindrical components depending on $\rho,y$. Below suppress the phase and put
$$
 \kappa=-i\partial_y,\quad \mu=n+\rho^2 Z\kappa,\quad
 \nu=2\mu-n,\quad \mathcal P=\rho^2\kappa^2+\nu^2-\mu^4.
$$
These are polynomials in the axial operator. Primes differentiate radially at fixed $\kappa$. Put $S_W=\mathcal L_W g_{\rm Euc}$,
$(A_\rho,A_\phi,A_y)=\rho^2 S_W(B,\cdot)$ in physical slots, and $D_0=\rho\operatorname{div}W$. Use $U=W-(B\cdot W)K$, $V=[B,W]$, $u=UH$, $H=p+F/2$. Write $e,e_5$ for the left minus right residuals in the Cartesian pressure rows (4), (5) as in [the support calculation](turning.md#3-the-pressure-rows-in-version-ii).

Require the following entries to vanish, along with their axial derivatives **through 14**, at the support.

| entry | radial derivatives included, starting at zero |
|---|---:|
| $D_0$ | through 2 |
| $A_\phi,A_y,\mu A_\rho$ | through 1 |
| $e,e_5$ | through 1 |

The strain rows allow a transported angular defect. Indeed $S_W(B,\cdot)=-n_0\,d\Psi$ with $B n_0=0$ implies these rows since the magnetic derivative on a scalar mode is $i\mu/\rho^2$. The radial strain itself need not vanish. Count at most 18 ordinary derivatives on $W$ and 19 on the background $B$, including the differentiated pressure rows. The toroidal realizations may therefore use contact $2N\ge24$ in [the shell construction](turning.md#1-the-radial-reference-and-its-angular-extension). On a separated mode $e^{i(n\phi+\kappa y)}$ with complex number $\kappa$, only the listed radial derivatives need be tested, since all the axial conditions are then automatic.

The root obstruction is precise. A nonzero value requires a common complex root of $\mathcal P,\mathcal P',\mathcal P''$ at $\rho=1$. The first two equations force the axial scale $|\kappa|\sim n^2$ on the small-slope branch and the third forces $Z''/Z'\to-9/2$. Conversely a common root permits a nonzero separated mode for this test. Even under (B1), one can satisfy all the rows except $e_5'$ while keeping the **undifferentiated** (6) and (7), as §4 shows.

## 1. Algebra without division by a frequency

Use $D=B\cdot\nabla$, $M=\nabla B$ with the derivative index second, and put
$$
 L=DV+MV+\nabla u,\qquad T_L=\operatorname{tr}(M\nabla L).
$$
By divergence, $\operatorname{div}V=D\operatorname{div}W$. Thus
$$
 \begin{split}
  e&=\operatorname{div}L-D^2\operatorname{div}W,\\
  e_5&=D e-2T_L,\\
  T_L&=-\rho^{-2}\left(L_\phi'+(in L_\rho-L_\phi)/\rho\right)
                                      +i\kappa Z' L_\rho .     \tag{B2}
 \end{split}
$$
Here and below $L_\rho$ denotes the **component** of $L$, with $L_\rho'$ its derivative. The identity for $e_5$ follows by commuting $D$ through $\Delta$ in $e=\Delta u+2\operatorname{tr}(M\nabla V)$.

Define three scalar variables $t,p_*,v$ by
$$
 t=-(b+2\rho Z c)/n,\qquad
 a=i\mu^2 t+p_*,\qquad c=\rho\kappa t+v,
       \qquad b=-\nu t-2\rho Z v .
$$
The last equality follows from the first and third. Put $H_0=3\mu-2n-\mu^3-2\rho\mu'$. Direct differentiation gives
$$
 \begin{split}
  A_y&=in v,\\
  A_\phi&=2p_*-i(n+2\mu)\rho Z v,\\
  A_\rho&=-\rho\mu t'+H_0 t+i\mu p_*-2\rho^2 Z'v-\rho^2 Z v',\\
  D_0+i\mu A_\rho&=i\mathcal P t+\rho p_*'+(1-\mu^2)p_*\\
      &\hspace{20mm}{}+i\rho(\kappa-2nZ-2\rho\mu Z')v-i\mu\rho^2 Z v'. \tag{B3}
 \end{split}
$$
For example $A_\rho=\rho b'-b+i\mu a+\rho^2 Z c'$. The radial derivative of $a$ in the force can be eliminated by the divergence. This gives
$$
 \begin{split}
   \rho^4 L_\rho+D_0&= -\mu^2 a-i\nu b+i\rho\kappa c
                  =i\mathcal P t-\mu^2 p_*+i\rho(\kappa+2\nu Z)v,\\
   \rho^4 L_\phi&=i\nu p_*+2\mu^2\rho Z v,\\
   \rho^4 L_y&=-i\rho\kappa p_*-\mu^2 v .                    \tag{B4}
 \end{split}
$$
In particular no $Z'$ occurs in (B4). The formulas hold for arbitrary $W$ in this mode.

## 2. Elimination on one finite jet

In this section a zero **at cost $j$** means zero at the point through $14-j$ axial derivatives, including order zero. Multiplication by a polynomial of degree $l$ in $\kappa$ increases this cost by at most $l$. In sums take the maximum. All reductions of radial derivatives are explicit below. No equation known only at the point is differentiated there without a corresponding input.

By (B3), $v,v'$ vanish at cost zero and $p_*,p_*'$ at cost one. The last two equations of (B3) give
$$
     \mathcal P t=0,\qquad
     E=b_0 t'-h_0 t=0,\qquad b_0=\rho\mu^2,\quad h_0=\mu H_0   \tag{B5}
$$
at cost three, using $\mu A_\rho$. By (B4), $L_\phi,L_y$ and their first radial derivatives vanish at cost two, and $L_\rho$ at cost three. As $D$ on scalars is $i\mu/\rho^2$, the first equation of (B2) gives $L_\rho'=0$ at cost three, hence $(\mathcal P t)'=0$ at cost three by (B4). The first radial derivatives of (B2) now give
$$
         L_\rho''=0\quad\text{at cost three},\qquad
         L_\phi''=0\quad\text{at cost four}.
$$
Indeed use $e'$ first, then solve for $T_L'$ from $e_5'$ and use the displayed formula for $T_L$. The only axial loss on $L_\rho'$ here is one.

Using $(\mathcal P t)'=0$ in the derivative of the last row of (B3), and the second derivative of the middle row of (B4), we obtain at $\rho=1$
$$
     p_*''-i\mu Z v''=0,\qquad i\nu p_*''+2\mu^2 Z v''=0
$$
at costs three and four. Elimination gives $n\mu Z v''=0$, so $\mu v''=p_*''=0$ at cost four. This uses only $nZ\ne0$. Consequently the derivative of the third row of (B3) multiplied by $\mu$, including the product rule for $\mu A_\rho$, gives $E'=0$ at cost four. The second derivative of the first row of (B4) multiplied by $\mu$ gives $\mu(\mathcal P t)''=0$ at cost seven.

To collect the result use
$$
 \begin{split}
 b_0\mathcal P' t&=b_0(\mathcal P t)'-h_0\mathcal P t-\mathcal P E,\\
 b_0^2 t''&=H_2 t+b_0 E'+(h_0-b_0')E,\qquad
          H_2=b_0 h_0'+(h_0-b_0')h_0 .
 \end{split}
$$
The first expression vanishes at cost seven. The second modulo $H_2 t$ also vanishes at cost seven. Expanding $b_0^2(\mathcal P t)''$ gives $b_0^2\mathcal P''t=0$ at cost eleven. Indeed the full product costs ten, the mixed term is $2 h_0 b_0\mathcal P't+2 b_0\mathcal P'E$, and $H_2$ has degree at most eight.

We have therefore annihilated $t$ by the polynomials
$$
             \mathcal P,\qquad b_0\mathcal P',\qquad
                     b_0^2\mathcal P''                       \tag{B6}
$$
at respective costs three, seven, eleven. Their degrees are at most $4,6,8$, with the first exactly four since $Z\ne0$. A root with $\mu=0$ is impossible since $\mathcal P=n^2(1+1/Z^2)$ there. If there is no common root, the last two generate the unit ideal modulo the first. For each of $1,\kappa,\kappa^2$, choose a representation by the last two modulo $\mathcal P$, reducing their multipliers to degree at most three. The missing multiple of $\mathcal P$ then has multiplier of degree at most seven. These orders fit the costs exactly or with room. Thus $t,\kappa t,\kappa^2t$ vanish at the point. The change of variables now gives $W=0$ there.

## 3. What a common root forces

Let $\kappa$ now be a complex number, $R=\rho^2 Z$, $G=\mu^3-2\mu+n$. At a common root, $\kappa\ne0$ since $|n|\ge2$. Evaluating the first and second radial derivatives of $\mathcal P$ at $1$ gives
$$
 \kappa=2G R',\qquad
         R''/R'=1-2(3\mu^2-2)(R')^2.                        \tag{B7}
$$
These identities follow from $\mu'=\kappa R'$ and
$\mathcal P'=2\kappa^2\rho-4G\kappa R'$.

Suppose such roots existed along a subsequence with $Z=o(|Z'|)$ and $Z'\to0$. From $\mathcal P=0$,
$$
          \mu^4=\kappa^2+(\mu+\kappa Z)^2,\qquad
                        |\kappa|\le C(|\mu|^2+|\mu|) .
$$
The bound follows by isolating $(1+Z^2)\kappa^2$ and absorbing the mixed term. If $\mu$ stays bounded on a subsequence then so do $\kappa,n$, so $\kappa\to0$ by (B7). This contradicts $\mathcal P=0$ at a fixed integer $|n|\ge2$ in the limit. Hence $|\mu|\to\infty$. We get $\kappa^2/\mu^4\to1$ and $G/\mu^3\to1$, since $n=\mu-\kappa Z$. Thus $\mu^2(R')^2\to1/4$ by (B7). As $R'\sim Z'$, we have $\kappa Z=o(|\mu|)$, $\mu/n\to1$, $|\kappa|\sim n^2$ and $|n Z'|\to1/2$. Finally $R''/R'\to-1/2$ gives
$$
                   Z''/Z'\longrightarrow-9/2 .
$$
This excludes (B1), proving the stated uniform high-mode test. The argument also covers complex axial frequencies and bounded angular integers other than $0,\pm1$.

Conversely, for a common root use the separated mode of [the cylinder](cylinder.md#an-identity-with-arbitrary-pitch) with $m=\mu$, $k_z=\kappa$ **fixed as a wave number**, and $\mu$ varying with radius by the given $Z$. Use (C1) since $\mu(1)\ne0$. Its strain is zero and its divergence is $O((\rho-1)^3)$ by (C2). Correct the latter exactly by adding $\delta a$ to the radial component with $(\rho\delta a)'=-\rho\operatorname{div}W$ in mode amplitudes and $\delta a(1)=0$. This correction is $O((\rho-1)^4)$. It preserves the tested strain rows, and (B4) gives $L=O((\rho-1)^3)$ so (B2) gives $e,e_5=O((\rho-1)^2)$. The mode retains its nonzero value. This sufficiency is for the table of equations above.

## 4. A mode passing even the first radial derivative of (4)

Use the **changed** pitch $Z=Z_*$ in [version II](turning.md#1-the-radial-reference-and-its-angular-extension), $\kappa=n^2$. Here $\mathcal P(1)=\mathcal P'(1)=0$ and
$\mathcal P''(1)=-4 G(1)\kappa\epsilon\ne0$ by (T1). We now adjust the displacement as well. All denominators below are nonzero even on the interval of radii of the shell. Indeed $\mu\sim n$, $Z=O(n^{-7/6})$ on $|\rho-1|\le 2 n^{-1/3}$ for these pitches. Let $A(1)=1$, where $A$ in this paragraph is a mode amplitude, and use
$$
 \begin{split}
 \delta&=-\frac{\mathcal P A}{\kappa\rho^2(\kappa+\nu Z)},\\
 \frac{A'}{A}&=-2\frac{\mu'}{\mu}+\frac{2\nu-\mu^3}{\mu\rho}
                       -\frac{2 Z\mathcal P}{\rho\mu(\kappa+\nu Z)},\\
 (a,b,c)&=\left(\frac{i\mu^2 A}{\kappa\rho},
            -\frac{\nu A}{\kappa\rho}-\rho Z\delta,\ A+\delta\right)
                                  e^{i\kappa y}.             \tag{B8}
 \end{split}
$$
Divergence is zero identically, and with the phase suppressed
$$
 \rho^2 S_W(B,\cdot)=\delta(-R',-i\mu\rho Z,i\mu),\qquad
             \rho^4 L=\mu^2\delta(0,\rho Z,-1).
$$
These follow directly from the physical strain and (B4). In particular the strain annihilates $B$ twice identically, and the strain and force errors vanish through first order. The exact pressure defect is now
$$
             e=-i\mu^2(\kappa-nZ)\delta/\rho^4 .
$$
Thus $e'=0$ at $1$. But $e_5'=2L_\phi''=2\mu^2 Z\delta''\ne0$ there by (B2). This also gives $e_5=0$. Both (6) and (7) hold at the support by [the two cancellations](turning.md#3-the-pressure-rows-in-version-ii), which use only $L,\nabla L=0$ and the radial-radial shape of its second derivative. The value of the transported angular defect is again zero as in that example. No derivative of the centered current equation is claimed. The power of the first radial derivatives in the table comes from using **both** pressure tests.

The [exact algebra script](checks/radial.py) and [its retained output](checks/radial.txt) check (B2)–(B4) directly on arbitrary mode amplitudes, the two radial products and polynomial degrees, the derivatives of the dispersion, and (B8). They do not test the analytic estimates in the rotation theorem.
