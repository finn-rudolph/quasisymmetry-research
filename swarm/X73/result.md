# R5 forces constant-curvature solutions to be Killing and confines every remaining real counterexample

**R5 remains open.** Every solution through level five with \(w_0\ne0\) and constant nonzero curvature is Killing, including axes initially allowed arbitrary torsion. For varying curvature, every real counterexample lies on an explicit proper determinantal locus for **every** choice of the seven lower constants and \(w_0\). There are further restrictions on its upper constants and on all the zeros and poles of curvature if its orbit is algebraic. No closedness or stellarator symmetry is assumed. I found no non-Killing solution through level five.

**Evidence.** The results below have written proofs with exact, internally checked polynomial certificates. They await independent referee review. The finite-field determinants certify specific nonzero characteristic-zero minors by good reduction. The uniform parameter statements use the leading equations before specialization. The pole and conic calculations use rational arithmetic.

## The locus in state and profile space

Fix \(h_F,h_{FF},\omega_F,\omega_G,l_{FF},l_{FG},l_{GG}\), and use M126's rational level-four flow \(D\) in the eight-dimensional quotient by constant frame rotations. Put \(a=g/K,\ b=\bar g/\bar K\). Work first on \(K\bar K Q\bar Qw_0\ne0\). Every moving real or complex solution on this chart has a subarc where \(Da\,Db\ne0\). In particular, having just one stationary slope on an entire arc is impossible already at level four. [Stationary-slope proof and certificate](one_slope.md)

The two mixed cubic \(W\) rows prescribe two components of the symmetric trilinear form \(m=\nabla^3\log w\) in the basis \((1,a),(1,b)\). Their arclength derivatives prescribe the other two. Call the resulting rational form \(M\), and let \(L\) be the quartic profile derivative obtained from \(H_{22}\). The vacuum identity for \(\mathbf B(W)\) proves that the remaining four \(H\) rows follow. In fact the original seven rows on the five new constants have pointwise coefficient rank \(3+\mathbf1_{Da\ne0}+\mathbf1_{Db\ne0}\). They are consistent at every point where both slopes move. Along a guarded orbit, level five is equivalent to the constancy of
\[
 \Phi=(w_0,\Xi_4,M_{FFF},M_{FFG},M_{FGG},M_{GGG},L).
\]
This proves the pointwise recovery and consistency measured in the brief. [Geometric proof](fibers.md) and [direct raw-row controls](compatibility_check.txt)

Define \(E_j=\{\operatorname{rank}d(\Phi,D\Phi)\le j\}\), with the state differential taken at fixed lower parameters before fixing \(w_0\). Equivalently, take all \((j+1)\)-rowed minors in the section \(K=1\) and clear the nonzero denominators. Then

* Every moving solution belongs to \(E_7\) on the guard. This is proper in **each** fixed-\(w_0\) chart. It is also proper on the stellarator-symmetric section at symmetric constants, using full-state differentials. Even M132's exceptional level-four point \(P_*\) has prolonged rank eight at its symmetry point.
* Every moving orbit meeting the complement of \(E_6\) has an algebraic curve as its Zariski closure in the frame quotient. An orbit with closure of dimension at least two lies wholly in \(E_6\) on the guard.
* For every fixed lower vector and \(w_0\), the Zariski closure of the six upper values \((h_{FFF},m,h_{FFFF})\) supporting a moving orbit has dimension at most **four**. For orbits with closure of dimension at least two, the bound is **three**. The two constraints \(D\Xi_4=D^2\Xi_4=0\) already cut the source dimension from seven to at most five uniformly. The proof makes the first numerator an irreducible quadratic in \(iJ/(Q\bar Q)\), then uses fiber dimension.

The properness proof uses a state scaling that removes every lower constant from the highest parts. Nonzero rank-eight determinants are \(2575051\) on the ordinary section and \(55513663\) on the symmetric section modulo \(67108837\). The separate \(P_*\) determinant is \(35282989\bmod67108709\) in the full equations. [Proofs and exact inputs](fibers.md)

## What curvature must do

**Constant curvature.** At fixed \(k=K\bar K\ne0\), write \(x=(a+b)/2\) and let \(u\) be the difference of the two Frenet quadrupoles. Two level-four equations make \(u\) algebraic over a moving \(x\) for every choice of constants. Their leading resultant is \(398856092112\) after multiplication by a unit. At a place over \(x=\infty\), the acceleration and the trace exclude a superlinear \(u\). The mixed cubic excludes the remaining bounded-spin directions, including the cases where one quadrupole is smaller than its nominal order. This proves constant-curvature rigidity without assuming the axis helical or the orbit algebraic. [Proof](constant_curvature.md) and [certificate](constant_curvature_certificate.txt)

**Varying curvature on an algebraic orbit.** Define \(\ell=Dk/k,\ \beta=k(a-b)/2\ne0\). The limits below are taken on the compact normalization of the orbit. Nonconstant \(k\) necessarily has both a zero and a pole there.

| Place | Necessary behavior |
|---|---|
| Every zero of \(k\) | \(A=\lim kx/\beta,\ B=\lim Dk/\beta\) are finite and satisfy \((A^2-1)((B-A)^2-1)=0\). At least one \(k\)-scaled Frenet quadrupole vanishes there. |
| A pole of \(k\) with bounded \(x,\ell\) | \((\lim x)^2=h_F\). For \(h_F\ne0\), \(\lim\ell/x\) is \(1,4/3\), or \(2\). At fixed lower constants this alternative permits at most six values of \(h_{FFF}\). For \(h_F=0\), both \(x,\ell\) tend to zero. |
| A pole of \(k\) with bounded \(x\) and unbounded \(\ell\) | \(\ell^2/k\to-1\) and torsion is bounded. In particular the pole has even order. |
| A pole of \(k\) with unbounded \(x\) | \(Dx/x^2\to-1,\ \ell/x\to-2\). The pairs \((\lim k/x^2,\omega_F)\) are confined to \((-9,40/9),(583/5,-200/583),(-57904/3711,-145/8)\). Also \(2l_{FG}+\omega_F\omega_G=0\) and \(m_{FGG}=-l_{GG}\omega_F\). |

The proof uses \(D=\ell k\,d/dk\) on the function field. It collects the equations in intrinsic variables before taking leading orders. The certificate checks the convex weight regions, including their boundaries, so the restrictions cover arbitrary Puiseux ramification. [Zeros of curvature](small_curvature.md) and [poles of curvature](curvature_ends.md)

For **real elliptic profiles** (\(h_F<0\)), a pole with bounded \(x,\ell\) requires
\[
 81h_Fl_{FG}+23(h_F\omega_F+h_{FF})\omega_G=0.
\]
This applies even at a nonreal place because the inferred \(h_{FFF}\) is real and the limiting \(x\) is one of \(\pm\sqrt{h_F}\). Outside this hypersurface and the three lower-parameter possibilities for unbounded \(x\) in the table, **every pole** of any algebraic counterexample has bounded \(x,\tau\) and \((Dk)^2/k^3\to-1\). Such poles can occur only off a physical real branch with positive \(k\). A real germ can have exclusively nonreal poles. [Elliptic corollary and proof](curvature_ends.md)

## Scope and remaining cases

The real statements cover the brief's analytic vacuum data at all \(w_0\ne0\) and all \(h_F\). Nonzero \(w_0\) forces \(k>0\) along a real arc. Isolated zeros of \(Q\) can be avoided on a subarc. If \(Q\equiv0\), then \(\bar Q\equiv0\) on real data. The level-two invariant conic for this case proves real rigidity already at level four for all signs of \(h_F\). Over \(\mathbb C\) its only moving level-four case, up to exchanging bars and choosing frame, has \(h_F=0,\ g=0,\ \bar g\ne0\). A universal nonzero coefficient in \(H_{04}\) excludes it at level five. [Conic proof](zero_quadrupole.md) and [exact check](zero_quadrupole.txt)

Over \(\mathbb C\) the rank and profile-space theorems use \(K\bar K Q\bar Q\ne0\) on a subarc. The constant-curvature theorem and the algebraic end restrictions need only \(K\bar K\ne0\) on the germ. A complex arc identically in \(K\bar K=0\), or in just one of \(Q=0,\bar Q=0\), is outside the full rank classification. These extra complex strata do not give exceptions to the real statements.

**What remains open.** The invariant part of \(E_6\) may still contain a moving orbit with higher-dimensional closure. On an algebraic curve the listed boundary equations are necessary, and I have neither excluded all their continuations nor produced a level-five solution realizing them. Poles where \(k\) has a finite nonzero limit were unnecessary for these arguments. The vacuum closed-axis conjectures (N) and (N_sigma) remain undecided.

**Routes tested.** Applying X64's three-resultant height argument directly to the parameter-independent highest parts leaves common factors supported on \(tcd=0\) on its affine test line. A polynomial with such a leading monomial can be a nonunit in the full localized system. That test supplies no further uniform dimension bound. On the one-sided complex \(Q=0\) divisor, level three gives a three-variable rational flow with \(D(g/K)=h_F-(g/K)^2\), but the remaining finite-level constraints have not been classified there. [Height diagnostic](height_three.py), [output](height_three.txt), and [one-sided flow](isotropic_quadrupole.py)

**Ideas left for a next lane.** First study the remaining elliptic pole with \(t=k^{-1/2}\), where \(Dt\to\pm i/2\) and \(x,\tau\) are bounded. The vacuum residual identity reduces the necessary independent \(H\) equations to one scalar. A symbolic calculation of the local compatibility conditions at this pole should fit a few hours on 4 cores and 2 GB. A second route is to eliminate the invariant part of \(E_6\) using the two pure components of \(DM\), \(DL\), and the derivatives of \(\Xi_4\) in the fixed-\(w_0\) quotient. Test degree and support locally first. A full exact decomposition would be a separate cluster job, provisionally 32 cores, 128 GB and one day, subject to calibration.

**Run status.** All ten main checks were rerun locally, including the ordinary, symmetric, and \(P_*\) rank checks. No workstation runs or cluster requests are outstanding. A reproduction command from the repository root is `SW_MEM_GB=2 swarm/sw run X73 swarm/X73/curvature_ends_certificate.py`. The proofs use X64's flow and the supplied [level-five export](brief/res_L45.json).
