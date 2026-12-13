STATUS 06:26 | now: done, CLAIM rank one forces a circular axis including flat residual | since last: fixed-frame and physical control checks passed, all 18 transcripts reproduced | next: independent review of result.md

Workstation time EST, started 04:13, end by 09:13 on 13 Dec 2026. No previous notes or inbox. Use only this lane, SW_MEM_GB=2 and swarm/sw run X157. No requests pending.

The actual task is in [BRIEF.md](BRIEF.md). Q5 §§2 and 4d justify the smooth disk and invariant jets even for flat residual potential, [X154](../X154/REVIEW.md) and [X155](../X155/REVIEW.md) close everything from a circle. Thus the target can be attacked by finite jets on real smooth closed curves without any control of flat remainders. I will treat the two orientations separately. With nonzero binormal pairing, a singular rescaling of the polar hierarchy keeps the terminal solve. With zero binormal pairing the binormal variation commutes on the axis and the pilot gives a first energy equation. I will derive higher compatibilities, keeping the full area density and constant profile parameters. The [pilot](brief/pilot.md) belongs to the brief and consists of internally checked claims.

## 04:52 EST

Read inbox through 04:50. X156 accepted. No runs live. Checkpoints
below are CLAIMs with internal exact polynomial computations. Reproduction
commands and outputs are in the linked notes.

* [disk.md](disk.md) derives the moving area basis hierarchy, implemented
  in disk.py for both orientations. [vcheck.py](vcheck.py) verifies the
  first four reduced equations (2) for V, the transverse kernel, by
  polynomial identities on free jets. These equations are a weighted
  degeneration of X151 with pressure and residual-minimum corrections.
  Reflection and dilation give $b=1$ in V and $h=1$ in L, both signs.
* [fast.md](fast.md) and [vfast.py](vfast.py) treat the exceptional fast
  point at infinity, including X153's formal graded surface test. A fast
  algebraic pole would force $X=O(k^{-3})$, $d=0,-7/8$.
  [linear.md](linear.md) excludes mixed linear tilt and spin and gives a
  compactness argument for all-linear curves. [bounded.md](bounded.md)
  treats the new bounded-speed/tilt cases (the term $n^2$ of the old
  Riccati equation disappeared). Two additional direct quartic rows are
  useful. The bounded poles give $X,L_0=O(k^{-1})$, $T$ bounded, so
  $KX^2+1/K$ and $D(KX)$ would be global constants. These arguments
  **assume algebraicity, finite-place estimates, and the list of
  unbounded-speed/tilt poles**, to be justified next.
* Plan for V. For $G=p^2+T^2>0$ the polar chart of X151 is available.
  Prove the needed extensions of X153 and X151 by comparing leading
  equations, after the weighted substitution in disk.md and
  $I_4\mapsto\lambda^5 I_4-\lambda E_P/2$. Initial check family.py
  sees only $6K D_4$ extra in M and $-12K^2 X D_4/5-2K X E_P/15$
  in N. In compact charts $x,u,v,a,b,s,z,Y,w$ are fixed, $c$ scales by
  $1/\lambda$, $m,\ell$ by $1/\lambda^2$, $y$ by $\lambda^2$.
  Polynomial identities for arbitrary parameters might thus survive
  directly, after checking exactly which coefficients are used. Examine
  the fixed-curvature case separately. On $G=0$ one gets $k''=1/k^3$.
  Glue on components $DK\ne0$ by X151's argument for $(DK)^2$.
* For L the first computations in L1.py suggest comparison with
  [X156](../X156/rigidity.md), but with $Ds=-1-2T/K$ and
  $D(G+K/4)=Ke s/2$ (gauge $d_3=0$). Rederive the rest carefully.
* Work files outside the named proofs and their imports are exploration
  only. An early vbcases.py run left an unintended free X and timed out
  (exit 124). Its partial transcript has no evidentiary value. vmatched.py
  now handles that face directly and completed. A cleanup command for
  superseded work files was denied by workstation policy, so these
  files remain as history. No cluster requests.

## 05:03 EST

Inbox through 04:50. No runs or requests pending. **CLAIM circle for
the transverse kernel**, both signs, smooth including flat. Read
[transverse.md](transverse.md) as the front door. New pieces
[algebraic.md](algebraic.md) and [poles.md](poles.md) verify and
explain the extensions needed from X153 and X151. The scaled old
polar flow extends exactly with a residual difference of $6KD_4$,
which drops from the critical sections and ranks. The fast log
calculation is different. At fixed $k$, P's directions reduce by
the extra $p=X$ and the finite signed contradiction. At the
curvature zeros, no transfer of the old final $C_{42}$ exception
check is necessary. The exception already precludes fast or
linear poles, so the global norm is bounded and its zero gives
a contradiction. Scripts cited in those proofs all passed, transcripts
local. Need reread all before final return. I am moving to L now,
with about 4 hours 10 minutes left.
## 05:17 EST

Read inbox through 04:50. No runs or cluster requests pending.
**CLAIM circle also for the full binormal kernel with $e=H_{xyy}=0$**
in the strength-area chart, including flat. [constant.md](constant.md)
is the proof, with [momcheck.py](momcheck.py) exact identities. The
quartic two-moment system of X156 persists with drift $m'=1+2\nu y$
but the same $2\nu y$ multiplier in the second moment. Drift cancels
in its chart at infinity. The branch of constant moments yields
Kirchhoff curves, for which pure-strength solutions of the disk
recurrence seem to persist. In exploratory rodtri.py after setting
all mixed coefficients zero, the remaining R31, R41, R51 can be
satisfied one profile derivative at a time and all higher-binormal
rows through R5 cancel. That check does not impose the mean constraints
or closure. The earlier Sympy lrod5.py timed out (124), replaced by
the flint variant. No result rests on either. Instead the actual
action curves on the slice of central strength evolve by binormal
flow up to errors controlled by first derivatives of the potential
on the slice. Recentering the first energy row and testing against
three fixed functions closes an energy estimate, ruling out a strict
minimum for these travelling waves. The angular defect is controlled
by the transport equation differentiated in the correct order,
even on a rational plateau.

Remaining case L $e\ne0$. Use the shear to put $d_3=0$,
$h=1$ by scaling, so $E'=-w e m/2$. See disk.py, disk.txt, L1.py
for first three orders. I will derive the two moments with all
new errors, and seek the algebraicity and pole argument using
derivatives of both higher rows and the quartic+quintic jets.
Recheck all three proofs before finishing. About 3h55 left.
## Binormal variable-energy reduction

**CLAIM [projection lemma](lproject.md)**, with exact internal verifier
[lproject.py](lproject.py) passed. In $e\ne0$ normalize $h=1,d_3=0$,
$v=H_{04}\ge e^2/8$. On a moving arc, $x=D\log k\ne0$,
$w=k^2,\ y=\tau-I,\ m=-s,\ G=x^2+y^2,\ E=G+w/4$. Rational flow (1)
in six variables $w,m,x,y,T,A$ uses $R_{21},R_{32}$ with $T$ the
shifted spin and $A=S'$. $R_{31}$ now solves $f_2$ with coefficient
$-6we$, so $B=Df_2-f_{2,d}$, $C_0=R_{43}$, $D_0=R_{42}$, $b_0=DB$
must all vanish. [lflow.py](lflow.py) pulls these back, [lcomb.py](lcomb.py)
also forms the remainders $C,D_*,b_*$ modulo the quadratic $B$ in $A$,
and optionally $E_*$ from $R_{41}$ solving $f_3$ and differentiating.
All state variables are algebraic over $w,G$ by the projection lemma.
Its highest-weight system and two local implicit expansions are useful
in other charts too. The original exploratory isys.py direct Sympy
Groebner with symbolic L timed out (exit 124), superseded by exact
Singular with one derivative and L as another ring variable in the
cited verifier.
## 05:36 EST

Inbox read through 04:50. No runs or cluster requests pending.
About 3h37 left. For an algebraic surface over $w,G$ I am trying
Puiseux at $R=\sqrt{E}\to\infty$ with $L=w/G$ a free parameter.
Then $w=WR^2,\ G=(1-W/4)R^2$. Need exclude all pole orders
$d=\max(\deg x,\deg y)\ge1$ and $\ell=\deg m$. Using the chain rule
with (1) in lproject.md, $T=O(R^{\max(d,\ell)})$,
$A=O(R^{2+2\max(d,\ell)})$. For $d>1$ use
$y\sim i x$, $U=T/(ix), B_*=A/(i G x^2), Z=Lem/(4x)$ and the
three normalized rows $e G B/x^4,C/(G x^5),e G b_*/x^5$ with
$q=G/x^2,h=1/x$, see [lcomp.py](lcomp.py). All have a regular
expansion. $D_*/(i x^5)$ has just one bad extra term proportional
to $h G Z^4$. The complete [lcomp2.txt](lcomp2.txt) computes
initial corrections, the longer lcomp.py exploratory expansion
timed out at 100s (124) with no result. [inod.py](inod.py)
checks that (3) also forces Z=0 even without $D_*$ after one
more derivative, useful at $d=2$. If $\ell>d$ adapt the last
shear chart, where $G/x$ multiplies the pure defect term
proportional to $v^2$. For $d=1$ try leading limiting curves
with constant energy as in X156: $A'=0$ at leading order and
$f$ constant after subtraction of the cubic. On a moving limit
this should force Kirchhoff rods $Y=(V+c/W)/2$,
$V(V+c/4)=2$ by the no-pole argument of X156. Then $m'=1+2y/w$
should prevent algebraic coefficients at the next orders by the
non-exact differentials $W\,dl$ and $dl$. Need treat the
singular $c=0$ locus and stationary jets $x=o(R)$ as well.
If blocked, try $w\to0$ at fixed $E$ where $wm$ tending to
$-i$ may isolate the only possible angular pole.
For algebraic states seek a global pole obstruction and address
constant $w$ directly. All unsolved suggestions in this paragraph
are heuristics.
## 05:54 EST

Inbox read through 04:50. No runs pending, no cluster requests.
**CLAIM algebraicity for $e\ne0$ on every arc with $x\ne0$**
using [lproject.md](lproject.md), [lsurface.md](lsurface.md).
The surface argument expands at $G\to\infty$ over free $L=w/G$.
At ordinary angles one gets either constant moments with a rod at
leading order or a stationary limit. The moving leading rod requires
an algebraic primitive of the time differential of a cubic. A binary
resultant excludes stationary leading jets. Large angles use the
projection charts with two more small variables $h=1/x,q=G/x^2$.
The most resistant case has $x$ comparable to $G$, $T$ bounded and
$m=O(1/G)$. At fourth order in $1/G$ one linear combination at three
values of the free parameter gives $e k_0^6\ne0$. All exact checks
[lregular.py](lregular.py), [lhigh.py](lhigh.py) and the previous
[lproject.py](lproject.py) passed. The two long exploratory Sympy
printouts ldiag.py and diagonal.py timed out (124). Diagonal's imported
class works in the exact verifier. No result uses their partial logs.

Next consider the compact complex curve of a moving germ. At a
$k=\sqrt w$ pole, if $p=\deg_k x>0$ then usually $m$ bounded,
$G\sim -w/4$. For $0<p<1$ the angular equation $A'$ is dominated
by $S''$ with $S\sim-wy/4$. For $p>1$, $y\sim i x$ and
$S\sim -i p w x/4$ again too large, leaving $p=1,y=o(k)$.
Use local $k=\infty$ power series on x,y,m,T,A to try to force e
and v contradiction. For $p\le0$ first use $m'=1+2y/w$,
$E'=-w e m/2$ to bound torsion and shear. Also treat $w$ constant
directly. Plan at least 30 minutes to audit all claims before final.
Time left 3h19.
## 06:01 EST

Read inbox through 04:50. No runs or requests pending. **CLAIM all
rank-one cases force the circle**, both signs and both orientations,
even for a flat residual minimum. Proposed reading order

1. [disk.md](disk.md) for both cases and the exact recurrence.
2. [transverse.md](transverse.md) and its links when $b\ne0$.
3. For $b=0$ use [constant.md](constant.md) if $e=0$.
4. For $b=0,e\ne0$, [lproject.md](lproject.md) then
   [lsurface.md](lsurface.md) then [lcurve.md](lcurve.md).

New [lcurve.md](lcurve.md) excludes a pole of nonconstant $k^2$
in the function field over $k^2$ and treats constant curvature
directly. [lpole.py](lpole.py) checks the two competing coefficient
identities exactly on free jets at time zero and infinity, also
the free energy identities at constant curvature. It passed in 1.3s.
For the finite-time pole, after $k^2=-4t^{-2}(1+ct+o(t))$ the two
raw rows $R_{43},R_{31}$ give $-160c=0$ at next order, impossible
by the nonzero residue required to cancel the residue in $E'$.
The exploratory lcurve.py uses $2/\sqrt{-w}$ as parameter, its
simultaneous substitution of H22 and H13 leaves H13 in the value
of H22, hence prints apparent R32 residuals. Superseded by the
direct argument in arclength t. All supporting files are internal
checks only. Next audit the reasoning, code and transfers for all
branches, then write result.md and sync. About 3h12 left.
## 06:09 EST

Read inbox through 04:50. No active runs or cluster requests. Claim
unchanged. First audit of [constant.md](constant.md) and the
[transverse proof](transverse.md) passed, with a correction in
[algebraic.md](algebraic.md). The free coefficient $h$ in X153's
two horizon charts has a different offset in the $p$ chart, because
the reference term in horizon.py is computed after setting the scale
component to one. My first draft used $h_X$ for both. X153 uses
the appropriate value in each and covers **all** values. This is no
change to that lane. The correction and both formulas are now written.
New [vcharts.py](vcharts.py) compares the full compact and horizon
polynomials to direct new lifts, checks the two $h$ combinations
and checks the entire signed section polynomial against the cache
used in Proposition S with $h_p$ in both rows. Its initial script
errors on weight normalization and the second chart value were fixed.
The final version passed. Strengthened assertions in vfast, vcompare,
vbound, vmatched passed, including M on the linear face, the second
signed grading as a polynomial, and checking that the Gröbner
rings have no implicit parameters. Next audit the nonzero-$e$ proof,
check the raw disk recurrence by a different implementation if useful
and write the result. Time left 3h03.
## 06:15 EST

Inbox through 04:50. No runs or requests pending. Audited
[lproject.md](lproject.md), [lsurface.md](lsurface.md),
[lcurve.md](lcurve.md). Corrected a missing factor $1/L$ in
one nonrationality argument, no change to the conclusion.
Strengthened the checks of the leading gcd over $\mathbb Q(L)$
and of all rod minors, the cubic discriminant and the regular
and singular support. In initial script edits a test used gcd
one instead of constant gcd (actual integer gcd 4), and a monic
polynomial test used $\mathbb Q$ in place of $\mathbb Q(L)$.
Final scripts lproject, lregular, lhigh passed, including no
triple root and no hidden free profile in those divisions.
The lhigh run now omits the unused fifth row. The exploratory
diagonal.py main printout also completes after limiting symbolic
factorization, checked in diagonal.txt. Plan a different raw
geometric check of disk.py including the fixed area coordinate
and unit Frenet frame, to catch any moving-basis or gauge errors
common to both branches. Then package the reproduction and write
result.md. Time left 2h58.

## 06:26 EST · End

Inbox read through 04:50. **CLAIM rank one forces a circular axis.**
Start with [result.md](result.md) for the complete proof map,
assumptions and limits, then [disk.md](disk.md) for the shared
coordinates. I included the new [geometry.py](geometry.py) check
of every free residual through degree four at fixed disk coordinates
and the general cubic at degree two. It uses the unit Frenet frame
and the original tilt equation, with source equations checked by
multiplication. This still uses disk.py's candidate displacements.
[controls.py](controls.py) instead constructs the two physical
S6 solutions, including the angular gauge, and their reflected
dilates. All displacements and residuals agree through degree four.

The final [replay](recheck.txt) of [check_all.sh](check_all.sh)
returned zero and matched all 18 transcripts byte for byte. All
checks are exact and internal. The new three-branch proof still needs
independent review. The initial plan to use only finite transverse
jets worked on two branches. In the constant-energy binormal case
[the slice estimate](constant.md) is essential to the present proof.
I would start a review with its centered scalar equation (8), then
check the transfer from X153 and the large-angle expansions at free
$L$ in the nonzero mixed cubic case. No outstanding runs, requests
or further scope here.
