# Scales with nonzero limiting speed

Use the notation and equations of [scales.md](scales.md).
All arguments concern algebraic functions of $R$ over
$\overline{\mathbb C(S)}$.

**Proposition 4. CLAIM.** Suppose $P\to P_0\ne0$, $T\to T_0\ne0$
at $R=0$. The following are all the inputs needed in
[proof.md](proof.md).

1. $G\sim H/4$ with $H=hR\ne0$ and the unforced leading
   $\mathcal Q,\mathcal C$ of (5).
2. $G\to C\ne0$, $\kappa=1$, (3) holds, and the leading
   $\mathcal Q,\mathcal C,\mathcal M$ hold.
3. $G\to C\ne0$, either $\kappa$, with the unforced leading
   $\mathcal Q,\mathcal C$ and $\ddot T-2P\dot T=0$.

In all three cases
$$
          G=C+H/4,\qquad T=T_0,\qquad P^2=T_0^2+\kappa G ,
$$
where $C=0$ in case 1. In case 2 also $F=0$.

## 1. Small incoming norm

Recall
$$
 EG=H/2+2aR/P,\qquad
 J=P G E(E+2)T+aR(ET-4T+T\,EP/P)=\text{constant}.
$$
In all three cases $J=0$ at $R=0$. In case 1 the first equation
gives $a=0$ by the coefficient of $R$, so $G=H/4$.
When $a=0$ in general we get $G=C+H/4$ and $E(E+2)T=0$.
A bounded $T$ is then constant as claimed.

## 2. Comparable components under (3)

Take case 2. At order zero the third equation is
$$
                -32 P_0^2(P_0^2-T_0^2)(P_0^2+T_0^2)=0 .
$$
Since $P_0^2-T_0^2=C\ne0$, rescale to $P_0=1$, $T_0=j_0$ with
$j_0^2=-1$, $C=2$. For fixed $a$, the two displayed equations
for $EG,J$ determine all coefficients uniquely. For a first
difference at exponent $r>0$ in $R$ the first gives the coefficient
of $G$ with multiplier $2r$. In $J$ the multiplier on the new
coefficient of $T$ is $P_0 C (2r)(2r+2)$, and $P$ follows by
$P^2=T^2+G$. This also excludes fractional powers.

At first order, with $H=hR$,
$$
       T_1=j_0 a/4,\qquad P_1=h/8+a/4,\qquad
       [R]\mathcal M=32a+2F/R .
$$
Here $T_1,P_1$ denote series coefficients. If $H\ne0$ then
$\delta\le m$ by the first inequality of (3), hence $F=0$ and
$a=0$. If $H=0$ and $a=0$ the same equation gives $F=0$.

Suppose $H=0$ and $a\ne0$. The first two equations have the solution
$$
        T=j_0 P,\qquad P^3=1+3aR/4,\qquad
        z=\dot P/P^2=aR/(2P^3),
$$
as one checks by substitution in $EG,J$. By uniqueness it is the
only solution with these initial values. Write $A=A' zP^3$,
$F=F' zP^3$ for constants $A',F'$. The full third equation on
this curve is
$$
 P^6(64z+128z^2-8z^3+32z^4-j_0 A' z^3)+2F' z P^4=0.
$$
Since $P^{-2}=(1-3z/2)^{2/3}$ is not rational in $z$ over the
constant field (its cube has a zero of multiplicity two), this
requires $F'=0$. The nonzero linear coefficient then contradicts
the equation. The third-row coefficients and the conic substitution
are verified by [structure.py](structure.py) and recorded in
[structure.txt](structure.txt).

## 3. A dominant first harmonic

In case 3 write $\dot T=\lambda R$, since $\dot R=2P R$.
Let $v=EP/P$. The equation $J=0$ gives
$$
             (4-v)(\lambda G-aT)+a\lambda R/P=0 .
$$
In particular $\lambda C=a T_0$. If $a\ne0$, then $\lambda\ne0$
and the first integral gives
$$
              G=C+H/4+2a(T-T_0)/\lambda .
$$
Hence $\lambda G-aT=\lambda H/4+a(T-T_0)$. With $H=hR$ the
coefficient at $R$ gives $h=-3a/P_0$. If the first correction
of $P/P_0$ is $u R^q$ with $q>0$, then
$$
 T-T_0=\frac{\lambda R}{2P_0}
             \left(1-\frac{u R^q}{1+q}+o(R^q)\right).
$$
At $R^{1+q}$ the equation requires $q/2-1-2/(q+1)=0$.
Its only positive root is $3$. Thus even allowing constant $P$,
we have $P=P_0+O(R^3)$,
$T=T_0+\lambda R/(2P_0)+O(R^4)$, and $G$ has no quadratic term.
This contradicts $T=P$ if $\kappa=0$, and the quadratic coefficient
of $P^2=T^2+G$ if $\kappa=1$. This proves $a=0$ also here.

## 4. When the first bound is crossed

The following observation supplies the equations of case 3.
Suppose that at some weight $\beta_0>0$ the first inequality of
(3) is an equality and that for the second pair when present
the inequality is strict there. Keep $m$ constant and let $g$
be nondecreasing as $\beta$ increases. As long as
$\beta\le g\le2m$, the first two rows still have the leading
form (5), since
$$
 \delta=m+g(\beta_0)-\beta_0<m+g,\qquad
 2\delta<3m+g\quad\text{if the second pair is present}.
$$
This uses the stronger all-phase bounds of [scales.md](scales.md).
If the first inequality of (3) now fails, put
$\eta=\delta-m-g+\beta>0$. The first oscillator in the enhanced
column exceeds its scale by $t^{-\eta}$. Relative to it the
enhanced second oscillator, if present, has loss $2m-\delta>0$
by the strict comparison at $\beta_0$. The terms quadratic in the
first oscillator are already small without removing any $K$ from
their coefficient, by the stronger bound and $\delta<m+g$.
Therefore multiplying the normalized $\mathcal M$ by $t^\eta$
leaves just
$$
         -(S+e)\frac{a_0}{(jn)^3} R(\ddot T-2P\dot T).
$$
The factor in front is nonzero. No cubic occurs in these three
rows, so we need no bound on the cubic at this step.
