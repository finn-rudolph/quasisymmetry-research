# M233 proof review · Binormal slice rigidity (15)

**ACCEPTED for the reduction and the proved intermediate results.**
[Companion 15](../../lean-pressure/QS/Statements/BinormalSliceRigidity.lean#L14)
remains **open in Lean**. Its entry point reaches three new named
`sorry` lemmas and the existing `QS.RankOneDisk.proof` stub. The
[witness](../../lean-pressure/QS/Proofs/BinormalSliceRigidity_witness.lean)
remains a separate stub, outside M233's assignment. No mathematical GAP found.

## Check

I ran `SW_CORES=14-15 SW_MEM_GB=4 SW_TIMEOUT=3600 LEAN_NUM_THREADS=1 swarm/sw lean-pressure M233 check.sh`
on the clean worktree at `00ed9ae1890b9986cd2bc9efa0896f8f00c2bfcc`.
**PASS**, exit 0 in 25m25s, in the 4096 MiB scope. No comparator was
requested or run.

| Check | Result |
|---|---|
| Register and hashes | 168 rows, 131 frozen, 581 project files. All frozen hashes matched. |
| Forbidden constructs | 0 hits |
| Build including tests | Exit 0. 56 declarations use `sorry` across the package. |
| Axiom audit | 9,516 declarations outside tests. Only `propext`, `Classical.choice`, `Quot.sound` and the development allowance for `sorryAx` in proofs and libraries. |

Relative to launch `61c7b16`, M233 replaced the single 15 stub, added
eight `RankSlice` proof modules and added [one interface test](../../lean-pressure/QS/Tests/RankSliceInterfaces.lean).
No frozen module changed.

## What is proved

The checker's `axioms.out` lists 226 declarations across the nine
affected proof modules, counting generated declarations. **212 are
free of `sorryAx`**. The other 14 comprise the three open lemmas and
the eleven dependent declarations below. I checked the calls against
the audit. Names are in `QS.RankSlice` unless qualified.

| Declaration or result | Status or reachable open lemmas |
|---|---|
| `energy_deriv_row`, `d₃_eq_zero`, `energy_const` | Proved with the free identities of 12 explicit. At $e=0$ periodicity and $R_{21}=0$ force $d_3=0$ and constant energy. |
| `energy_pos`, `constantOn_of_k_const`, `wave_rates` | Proved. Constant energy gives constant torsion for constant curvature and the wave parametrization on $r>0$. |
| `local_wave`, `conic_coeffs_zero`, `tests_independent` | Proved under their stated arc or wave hypotheses. |
| `IsDriftSystem.dd_S_zero`, `IsDriftSystem.deriv_S_zero` | Proved given $p_1=p_2=p_3=0$. The second uses periodic $x,y$. |
| `refVector_const`, `hasDerivAt_screw`, `killing_on_curve`, `axis_reference`, `not_slice_vanishes` | Proved. The reference results concern the axis. The last lemma uses the strict minimum. |
| `row_identities`, `moment_laws`, `driftSystem` | `row_jets` |
| `IsDriftSystem.exists_stationary_arc` (private), `IsDriftSystem.forcing_zero`, `IsDriftSystem.travelling_wave` | `drift_arc_S_const` |
| `part_one` | `row_jets`, `drift_arc_S_const` |
| `part_two`, `binormalSliceRigidity_of_free`, `binormalSliceRigidity_of` | `row_jets`, `drift_arc_S_const`, `slice_vanishes` |
| `QS.BinormalSliceRigidity.proof` | All three plus `QS.RankOneDisk.proof` |

**Reporting correction.** [The heading in result.md](result.md#L100)
overstates which proofs are complete. The last five rows of this table
have proof bodies but still reach `sorryAx`. In particular the test
assembling 16 from 12–14 checks the interface while retaining all three
open lemmas of 15. The [opening summary](result.md#L5) gives the correct
dependencies.

[The entry point](../../lean-pressure/QS/Proofs/BinormalSliceRigidity.lean#L28)
projects the second conjunct of 12. Only `FreeIdentitiesOn.recentered`
is used to obtain $R_{21}=4E'+K d_3$. I compared the type of
`QS.RankDisk.freeIdentitiesOn` in M225 at `b00cdf8e`
(`QS/Lib/RankDiskFree.lean`) with the argument of
`binormalSliceRigidity_of_free`. They match. That library is absent at
this revision. After integration a direct application would remove
the dependency of 15 on 12's physical proof. The check here covers
the committed call to 12. Companion 16 also uses 12 directly to obtain
the disk.

## The three new open lemmas

**ACCEPTED as open lemmas.** Each `sorry` is the whole body of a named theorem.
Each has a specific mathematical task, a plausible derivation and callers that
supply its premises. The last two still contain substantial arguments.

### 1. [`row_jets`](../../lean-pressure/QS/Proofs/RankSliceJets.lean#L158)

For regular L data on the line with $e=d_3=0$ and the tilt equation,
the three claims at each $l$ are
$K R_{20}=n_{20}$, $3K R_{31}=n_{31}$ and $6K R_{32}=n_{32}$.
Here $K=k^2>0$. The prescribed jets are those of $x=k'/k$ through order
three, $y=\tau-I$ through four and $f_2$ through three, together with
$k,s$ and the profile constants. [Regularity](../../lean-pressure/QS/Defs/RankOneSources.lean#L69)
supplies smooth $f_2,f_3$ because L gives $b=0$. [`row_identities`](../../lean-pressure/QS/Proofs/RankSliceRows.lean#L134)
supplies all five assumptions, with $d_3=0$ obtained earlier from
$4E'=-K d_3$ and periodicity. There is no assumption of vanishing rows,
constant energy or a wave in the jet evaluation itself.

I independently expanded the [sources](../../lean-pressure/QS/Defs/RankOneSources.lean#L94)
and [rows](../../lean-pressure/QS/Defs/RankOneRows.lean#L19) over the
rationals with Python-FLINT via `swarm/sw run M233 -`. I parsed
[`n20`, `n31`, `n32`](../../lean-pressure/QS/Proofs/RankSliceJets.lean#L79)
directly and used neither lane generator. I left both free functions
unconstrained and reduced modulo $k k^{-1}-1$ with an independent
inverse variable. The three differences were **identically zero**,
with 14, 57 and 47 terms respectively in the targets. The control
$R_{21}-4E'$ also vanished. This is evidence for the evaluation.
The Lean proof linking these polynomials to the frozen rows is open.

For reproduction, I used $Dk=kx$, $Ds=-1-2y/K$, ordinary jet shifts,
$H$ through degree four, and these source truncations in $u,v$.

$$
\begin{aligned}
 q_{\le3}&=1+Pu^2/2+((P-I)a_3/6-2P/3)u^3,\\
 \Lambda_{\le2}&=I+2Pu/3+(-3P-P_1/2+(2I+P)P/2-A_1/2)u^2/4 .
\end{aligned}
$$

With $F=(1+u)^2$ and displacement $X$, take the Euler pairing with the velocity $V$
for the tangent solve and $q(\det(X_u,X_v,X_l^{\rm phys})-F^{-1})$
for the area residual. Here $X_l^{\rm phys}$ includes the moving frame
and the unit tangent. Advection along the two other columns drops out
of the determinant. For $d=2,3$ the curl is the degree $d-1$ part of

$$
 \langle V_u,X_v\rangle-\langle V_v,X_u\rangle-(d+1)\Lambda F^{-1}
$$

in the diagonal metric $(K^{-1},K,1)$. Mixed derivatives cancel.
I kept $V$ through degree $d$ before differentiating and formed only
the required homogeneous components of products.

The [two row identities](../../lean-pressure/QS/Proofs/RankSliceRows.lean#L134)
then use $R_{20}=0$ and constant energy on the line and $r>0$ at the
point. With $m=-s$ they retain the $2mR_{32}$ term in $R_{31}$ before imposing
$R_{32}=0$. They need no $R_{30}=0$.

### 2. [`drift_arc_S_const`](../../lean-pressure/QS/Proofs/RankSliceForcing.lean#L51)

For smooth $w,x,y,m$ and arbitrary real $g,\lambda,C,p_i$, this asks
only for $S'=0$ on a nonempty open interval with $w>0$, $xy\ne0$,
$E>0$, $x^2+y^2=E-w/4$, $w'=2wx$, $m'=1+2y/w$, the two drifting
[moment laws](../../lean-pressure/QS/Defs/BinormalMoments.lean#L19) and $(p_1,p_2,p_3)\ne(0,0,0)$. The latter is nonconstancy
of the polynomial $p_0+3p_1t+3p_2t^2+p_3t^3$. In particular the linear
case is included. [`exists_stationary_arc`](../../lean-pressure/QS/Proofs/RankSliceForcing.lean#L108)
restricts the drift system to just such an interval in the mixed case.
There $x\ne0$ gives $r>0$ for both laws. The case $y$ identically zero
on the moving interval is handled separately.

With $a=S'$ and $\nu=1/w$ the defining formula for $\mathcal T$ gives

$$
 \mathcal T'+mS''+a=(\nu G-Cy)'-2\nu y a.
$$

Thus the extra $-S'$ in the second law cancels the unit drift in the
combination used in [X156 §2](../X156/rigidity.md#L56). In the next
chart, $+4a/N$ from $\dot{\mathcal T}$ cancels $-4a/N$ from
$\dot\zeta a$. The energy relation becomes
$(m_\nu\nu'-1)^2+(\nu')^2=4E\nu^2-\nu$ with positive leading
coefficient on the real arc. These are the changes in
[X157 §1](../X157/constant.md#L66) and [its review](../X157/REVIEW.md#L86).
The local argument allows arbitrary $g,\lambda,C$ and involves no
periodic closing condition. The conic exclusion, extension through
$r=0$ and the global wave are separate steps. Companion 10's periodic
theorem has a different drift.

### 3. [`slice_vanishes`](../../lean-pressure/QS/Proofs/RankSlicePhysical.lean#L96)

The [physical caller](../../lean-pressure/QS/Proofs/RankSlicePhysical.lean#L162)
retains the filling, core, rank-one signature, any covering disk and
its rows in L with $e=0$. It takes the **varying** curvature branch,
obtains the moments and the single global wave from part one, and
establishes independence of $1,s,s^2+K^{-2}$ by `tests_independent`.
The requested conclusion is $H(0,t)=0$ for all sufficiently small
$|t|$. This isolates the analytic exclusion on the wave branch.
It leaves the periodic reduction, the constant-curvature case and
the final contradiction outside the lemma.

[The disk](../../lean-pressure/QS/Defs/RankOneDisk.lean#L76) supplies
the true covector, transport, zero mean and `RelativeBounds`.
Taking exponent one already bounds each required derivative of
$\rho$ on the slice by a constant times $|H_x|+|H_y|$
([X162 §2](../X162/geometry.md#L78)). The actual work left includes
building the comparison flow from the axis data, changing the radial
gauge, proving [the recentered estimate (8)](../X157/constant.md#L267)
with controlled errors, and [the energy and propagation estimates
(9)–(11)](../X157/constant.md#L295). With $w=K$ and $u(t)=H_y(0,t)$, the pure cubic at the new center
contributes $(ws^2+w^{-1})u''$ even though $j=0$ on the axis.
Applying the central row on the moving curves requires error bounds
after recentering. With those estimates the fixed tests give an invertible
matrix near zero and two-sided Gronwall forces vanishing. Strict
positivity at $t=\min(\delta,\mathrm{radius})/2$ then contradicts it,
irrespective of the order of the minimum. [The central relation](../../lean-pressure/QS/Defs/PhysicalRankOneRows.lean#L70)
$a_H(0)=-2I-P$ permits $P=0$, including arbitrary constant pressure
([X164 review](../X164/REVIEW.md#L52)).

## GAPs and frozen statements

No mathematical GAP was reported or found. No frozen change was proposed
or made. Both implications in [the source audit](../X177/result.md#L167)
remain intact. The periodic data yield moment laws and, for varying
curvature, a necessary travelling wave. Only the physical implication
claims constancy of curvature and torsion. Both implications remain
conditional in this formalization.

One algebraic clarification to [result.md lines 174–176](result.md#L174)
is that $a_3$ cancels after the $R_{20}$ substitution. The parameters
$I,P$ still occur in the second moment. For example, holding $x,y$
and the other jets fixed in the reduced wave expression, the coefficient
of $P$ in $R_{31}$ is $-8y'$ from $-(2I-P)y$ in $\mathcal T$.
This is consistent with allowing $P=0$.

## Frozen statement status

The check reported **83 frozen proof declarations, 30 proved and 53 open**.
The right column uses the checker's names for all reachable `sorry`
declarations. A matching statement name denotes its own stub.

<details>
<summary>Full status table at 00ed9ae</summary>

| Proof | Status or named `sorry` dependencies |
|---|---|
| `QS.ActiveClockField.proof` | `QS.ActiveClockField` |
| `QS.ActiveClockField_witness.proof` | `QS.ActiveClockField_witness` |
| `QS.AngularDefect.proof` | proved |
| `QS.AngularDefect_witness.proof` | proved |
| `QS.AngularRigidity.proof` | `QS.AngularRigidity` |
| `QS.AngularRigidity_witness_resonant.proof` | proved |
| `QS.AngularRigidity_witness_varying.proof` | proved |
| `QS.AxialStrength.proof` | proved |
| `QS.AxialStrength_witness.proof` | proved |
| `QS.BinormalKernelRotation.proof` | `QS.BinormalKernelRotation` |
| `QS.BinormalKernelRotation_witness.proof` | proved |
| `QS.BinormalMixedRigidity.proof` | `QS.BinormalMixedRigidity` |
| `QS.BinormalMixedRigidity_witness.proof` | `QS.BinormalMixedRigidity_witness` |
| `QS.BinormalSliceRigidity.proof` | `QS.RankOneDisk`, `QS.RankSlice.drift_arc_S_const`, `QS.RankSlice.row_jets`, `QS.RankSlice.slice_vanishes` |
| `QS.BinormalSliceRigidity_witness.proof` | `QS.BinormalSliceRigidity_witness` |
| `QS.BinormalTraceRotation.proof` | `QS.BinormalTraceRotation` |
| `QS.BinormalTraceRotation_witness.proof` | proved |
| `QS.ClockCurveExclusion.proof` | `QS.ClockCurveExclusion` |
| `QS.ClockCurveExclusion_witness.proof` | `QS.ClockCurveExclusion_witness` |
| `QS.ClosedFrenetCircle.proof` | proved |
| `QS.ClosedFrenetCircle_witness.proof` | proved |
| `QS.CoreActionExtension.proof` | proved |
| `QS.CoreActionExtension_witness.proof` | proved |
| `QS.CubicFirstExclusion.proof` | `QS.CubicFirstExclusion` |
| `QS.CubicFirstExclusion_witness.proof` | `QS.CubicFirstExclusion_witness` |
| `QS.DefiniteBoozerDisk.proof` | `QS.DefiniteBoozerDisk` |
| `QS.DefiniteBoozerDisk_witness.proof` | `QS.DefiniteBoozerDisk_witness` |
| `QS.DefiniteCircle.proof` | `QS.DefiniteCircle` |
| `QS.DefiniteCircle_witness.proof` | `QS.DefiniteCircle_witness` |
| `QS.ForceFreeProfile.proof` | `QS.ForceFreeProfile` |
| `QS.ForceFreeProfile_witness.proof` | proved |
| `QS.FormalRotation.proof` | `QS.FormalRotation` |
| `QS.FormalRotation_witness.proof` | proved |
| `QS.IndependentClockDimension.proof` | `QS.IndependentClockDimension` |
| `QS.IndependentClockDimension_witness.proof` | `QS.IndependentClockDimension_witness` |
| `QS.IndependentClockExclusion.proof` | `QS.IndependentClockExclusion` |
| `QS.IndependentClockExclusion_witness.proof` | `QS.IndependentClockExclusion_witness` |
| `QS.JointBoozerAtlas.proof` | proved |
| `QS.JointBoozerAtlas_witness.proof` | proved |
| `QS.MagneticTimeAnalytic.proof` | proved |
| `QS.MagneticTimeAnalytic_witness.proof` | proved |
| `QS.NonzeroPairingJoin.proof` | `QS.NonzeroPairingJoin` |
| `QS.NonzeroPairingJoin_witness.proof` | proved |
| `QS.ParticularAlgebraicity.proof` | `QS.ParticularAlgebraicity` |
| `QS.ParticularAlgebraicity_witness.proof` | `QS.ParticularAlgebraicity_witness` |
| `QS.ParticularConics.proof` | `QS.ParticularConics` |
| `QS.ParticularConics_witness.proof` | `QS.ParticularConics_witness` |
| `QS.ParticularPlaces.proof` | `QS.ParticularPlaces` |
| `QS.ParticularPlaces_witness.proof` | `QS.ParticularPlaces_witness` |
| `QS.PeriodicMomentRigidity.proof` | `QS.PeriodicMoment.IsMixedArcState.false_of_place_mw` |
| `QS.PeriodicMomentRigidity_witness.proof` | proved |
| `QS.PreferredHelicity.proof` | `QS.PreferredHelicity` |
| `QS.PressureP6Rigidity.proof` | `QS.PressureP6Rigidity` |
| `QS.PressureP6Rigidity_witness.proof` | `QS.PressureP6Rigidity_witness` |
| `QS.PressureRigidity.proof` | `QS.PressureRigidity` |
| `QS.PressureRows.proof` | `QS.PressureRows` |
| `QS.PressureRows_witness.proof` | `QS.PressureRows_witness` |
| `QS.PrimitiveRanks.proof` | proved |
| `QS.PrimitiveRanks_witness.proof` | proved |
| `QS.PropagateRotation.proof` | `QS.PropagateRotation` |
| `QS.PropagateRotation_witness.proof` | proved |
| `QS.QuarticRigidity.proof` | `QS.QuarticRigidity` |
| `QS.QuarticRigidity_witness.proof` | `QS.QuarticRigidity_witness` |
| `QS.RadialTransport.proof` | `QS.RadialTransport` |
| `QS.RadialTransport_witness.proof` | `QS.RadialTransport_witness` |
| `QS.RankOneCircle.proof` | `QS.BinormalMixedRigidity`, `QS.RankOneDisk`, `QS.RankSlice.drift_arc_S_const`, `QS.RankSlice.row_jets`, `QS.RankSlice.slice_vanishes`, `QS.TransverseKernelRigidity` |
| `QS.RankOneCircle_witness.proof` | `QS.RankOneCircle_witness` |
| `QS.RankOneDisk.proof` | `QS.RankOneDisk` |
| `QS.RankOneDisk_witness.proof` | `QS.RankOneDisk_witness` |
| `QS.RegularAngularAction.proof` | proved |
| `QS.RegularAngularAction_witness.proof` | proved |
| `QS.ResonantAzimuthal.proof` | `QS.ResonantAzimuthal` |
| `QS.ResonantAzimuthal_witness.proof` | proved |
| `QS.SingularDefectBounds.proof` | proved |
| `QS.SingularDefectBounds_witness.proof` | proved |
| `QS.TransverseKernelRigidity.proof` | `QS.TransverseKernelRigidity` |
| `QS.TransverseKernelRigidity_witness.proof` | `QS.TransverseKernelRigidity_witness` |
| `QS.ZeroHessianCircle.proof` | `QS.PeriodicMoment.IsMixedArcState.false_of_place_mw`, `QS.ZeroMoment.bracket_second_order`, `QS.ZeroMoment.first_moment`, `QS.ZeroMoment.second_moment`, `QS.ZeroMoment.trace_core` |
| `QS.ZeroHessianCircle_witness.proof` | proved |
| `QS.ZeroHessianMoments.proof` | `QS.ZeroMoment.bracket_second_order`, `QS.ZeroMoment.first_moment`, `QS.ZeroMoment.second_moment`, `QS.ZeroMoment.trace_core` |
| `QS.ZeroHessianMoments_witness.proof` | `QS.ZeroHessianMoments_witness` |
| `QS.ZeroPairingJoin.proof` | `QS.ZeroPairingJoin` |
| `QS.ZeroPairingJoin_witness.proof` | proved |

</details>

## Independent polynomial check

<details>
<summary>Reproduce the three jet residuals and the energy control from the checkout root</summary>

The first attempt expanded the full determinant and exceeded the
1 GB limit I set for this auxiliary calculation. Taking the needed
homogeneous parts before multiplication completed in under two seconds.
The three printed residuals and the asserted energy residual were zero.

```bash
SW_CORES=14-15 SW_THREADS=1 SW_MEM_GB=1 SW_TIMEOUT=30 swarm/sw run M233 - <<'PY'
from flint import fmpq_mpoly_ctx
from pathlib import Path
import re

# f0 and b0 stand for the free functions of degrees two and three.
names='u v k inv x0 x1 x2 x3 x4 y0 y1 y2 y3 y4 y5 s f0 f1 f2 f3 f4 b0 b1 I P a3 H04 H13 H22 H31 H40 P1 A1'.split()
ring=fmpq_mpoly_ctx.get(tuple(names))
G=dict(zip(names,ring.gens()))
u,v,k,inv,x,y,s,I,P,a = (G[n] for n in 'u v k inv x0 y0 s I P a3'.split())
K=k**2
tau=I+y
one=ring.constant(1)

def hom(f,n):
    return ring.from_dict({e:c for e,c in f.to_dict().items() if e[0]+e[1]==n})
def reduceK(f):
    return f % (k*inv-1)

ds=-1-2*y*inv**2
rates=dict(k=k*x, inv=-inv*x, s=ds)
for h,j in [('x',4),('y',5),('f',4),('b',1)]:
    rates.update({h+str(i):G[h+str(i+1)] for i in range(j)})

def D(f):
    for n in ['x4','y5','f4','b1']:
        assert not f.derivative(names.index(n))
    return sum(f.derivative(names.index(n))*val for n,val in rates.items())

def du(f): return f.derivative(0)
def dv(f): return f.derivative(1)
def d(i,V): return [f.derivative(i) for f in V]
def bilinear(f,V,W,n):
    return sum(f([hom(t,j) for t in V],[hom(t,n-j) for t in W]) for j in range(n+1))
def dot(V,W):
    return inv**2*V[0]*W[0]+K*V[1]*W[1]+V[2]*W[2]

def area_part(X,n):
    A,B,C=d(0,X),d(1,X),axial(X)
    def entry(i,a,b):
        j,h=(i+1)%3,(i+2)%3
        return a[j]*b[h]-a[h]*b[j]
    return sum(bilinear(lambda a,b:entry(i,a,b),A,B,j)*hom(C[i],n-j) for i in range(3) for j in range(n+1))

# F denotes the reciprocal of squared strength here.
H=u**2/2+a*u**3/6+sum(G[f'H{4-i}{i}']*u**(4-i)*(v-s*u)**i for i in range(5))
q=1+P*u**2/2+((P-I)*a/6-2*P/3)*u**3
Lam=I+2*P*u/3+(-3*P-G['P1']/2+(2*I+P)*P/2-G['A1']/2)*u**2/4
F=1-2*u+3*u**2-4*u**3

def axial(X):
    N,L,T=X
    return [D(N)-x*N-K*tau*L+K*T, D(L)+x*L+tau*inv**2*N, D(T)+1-N]

def vel(X,m):
    return [sum(hom(f,j) for j in range(m+1)) for f in
            (reduceK(q*A-dv(H)*du(Z)+(du(H)+ds*u*q)*dv(Z)) for A,Z in zip(axial(X),X))]

X=[u,v,0*u]
rows={}
for m in [2,3]:
    X[2]-=bilinear(dot,vel(X,m),[u*du(f)+v*dv(f) for f in X],m)/m
    V=vel(X,m)
    X[0]+=reduceK((bilinear(dot,V,V,m)-hom(F,m))/2)
    area=area_part(X,m-1)-hom(F,m-1) # q=1 + O(u²) and degree zero vanishes
    X[1]+=G['f0' if m==2 else 'b0']*u**m-reduceK(area.integral(1))
    V=vel(X,m)
    R=reduceK(bilinear(dot,d(0,V),d(1,X),m-1)-bilinear(dot,d(1,V),d(0,X),m-1)-(m+1)*hom(Lam*F,m-1))
    for i in range(m):
        rows[m,i]=ring.from_dict({(0,0)+e[2:]:c for e,c in R.to_dict().items() if e[1]==i})
assert reduceK(rows[2,1]-4*D(x**2+y**2+K/4))==0

# Read the actual right sides using their sum-of-monomials syntax.
src=Path('lean-pressure/QS/Proofs/RankSliceJets.lean').read_text()
for m,i,factor in [(2,0,1),(3,1,3),(3,2,6)]:
    name=f'n{m}{i}'
    rhs=src.split('public def '+name+' ',1)[1].split(':=',1)[1].split('\n\n',1)[0]
    acc=one*0
    for term in rhs.replace('-','+-').split('+'):
        if not term.strip(): continue
        z=one
        for atom in term.split('*'):
            atom=atom.strip()
            if atom.startswith('-'):
                z=-z
                atom=atom[1:].strip()
            if atom.isdigit(): z*=int(atom)
            else:
                match=re.fullmatch(r'j\.(\w+)(?: \^ (\d+))?',atom)
                assert match, atom
                z*=G[match[1]]**int(match[2] or 1)
        acc+=z
    diff=reduceK(K*factor*rows[m,i]-acc)
    print(name,len(acc.to_dict()),'residual',diff)
    assert diff==0
PY
```

</details>

## Graph evidence

These entries support the conic exclusion, independence of the slice
tests and reference field along a travelling wave in
[59416ee3](../../knowledge/graph/59416ee3.md). The full 15 and the
downstream `QS.RankOneCircle.proof` remain open.

Lean: QS.RankSlice.conic_coeffs_zero, commit 00ed9ae1890b9986cd2bc9efa0896f8f00c2bfcc, check passed

Lean: QS.RankSlice.tests_independent, commit 00ed9ae1890b9986cd2bc9efa0896f8f00c2bfcc, check passed

Lean: QS.RankSlice.killing_on_curve, commit 00ed9ae1890b9986cd2bc9efa0896f8f00c2bfcc, check passed
