# M166 result: the (T⁰) probe (is $\mathcal E_0$ empty?)

DRAFT (being completed)

## 1. Summary

- **No jumped fibre found.** At every constant vector tested, all 15 coordinate-pair cuts of
  $Z(\kappa)=V(R_0,R_1,R_2,R_3,DR_1,DR_2)$ are the unit ideal modulo 65521 (msolve, `-l 44`; CLAIM): so
  $Z(\kappa)$ has no component of dimension $\ge2$ at those $\kappa$. The constants come from planted points of the
  strata the brief names: the polar strata $\mathcal B_3^a$ and $\mathcal B_2$; $\theta$-fixed points with
  rank $J=4$; $\theta$-fixed points with rank $J=5$ and $q\equiv0$ (the stratum where S4's test is inconclusive);
  symmetric Killing points with rank $J=4$; and M163's resonant Killing data (mod $p$). The second prime and more
  points per stratum (also free fall, $g=k=0$, symmetric $g=k=0$) are the cluster census w1 (pending at writing).
- **A sharper local criterion (Lyapunov–Schmidt).** At a point $P\in Z(\kappa)$ with rank $J=5$, near $P$
  $Z(\kappa)=\{v\in\ker J:\ g(v)=0\}$ for one analytic function $g$ of two variables
  ($g(v)=\ell\cdot N(P+v+w(v))$, $w$ solving the $\operatorname{Im}J$-part). A component of dimension $\ge2$
  passes through $P$ iff $g\equiv0$. Its 2-jet is S4's form $q$; the code computes $g$'s Taylor coefficients to any
  order by power series mod $p$. At $\theta$-fixed points $g$ is even (parity), so the cubic vanishes identically
  there and the first test beyond $q$ is the **quartic**: it is nonzero at every $\theta$-fixed $q\equiv0$ point
  tested. At rank-4 points, $Z(\kappa)$ is locally the common zero set of two functions on the 3-dim kernel; their
  quadratic parts have no common factor at every rank-4 point tested (θ-fixed, Killing, resonant), so the local
  dimension is 1 there.
- **Structure.** (i) On $\mathcal B_2=\{Da=Db=0\}$ the rows $DR_1$, $DR_2$ do not contain $m$ at all (rank $A=2$):
  $P\in Z$ needs $r_{DR_1}(P)=r_{DR_2}(P)=0$, free of the six high constants, and the $m$-fibre is a plane.
  (ii) The top forms of the six generators in $(a,u,v,\eta)$ (weights $1,1,1,2$) depend on the constants and on
  $t,c,d$ only through $G=(\omega_F-4)/(tcd)$ (so the free-fall parameter $g=\omega_F-4$ appears at the ends);
  $R_0$'s top part at $a=0$ is $-(tcd)^2(\eta-u(u+v))(\eta+v(u+v))$, and all six top forms vanish on the two
  parabolic cylinders $\{a=0,\eta=u(u+v)\}$, $\{a=0,\eta=-v(u+v)\}$ for every $G$. So the asymptotic test does not
  exclude components with $t,c,d$ constant at this order.
- **Where a counterexample can still live.** I did not reduce $\mathcal E_0$ to an explicit computed locus. What is
  shown: every tested stratum is not contained in $\mathcal E_0$ (mod $p$), and at the tested points the jet of $g$
  is nonzero at order 2 (generic), 4 ($\theta$-fixed, $q\equiv0$), or the two quadrics are coprime (rank 4). A
  counterexample needs, at the generic points of a 2-dim component, rank $J\le5$ and $g\equiv0$ (all orders).

(to be completed)
