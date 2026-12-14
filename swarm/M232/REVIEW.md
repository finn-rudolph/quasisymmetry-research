# M232 proof review · Binormal kernel with mixed cubic (14)

**ACCEPTED for the reduction. Statement 14 remains open in Lean.**
[The proof](../../lean-pressure/QS/Proofs/BinormalMixedRigidity.lean)
has five new named obligations in `QS.RankMixed` and one inherited dependency,
`QS.RankOneDisk.proof`. The main outstanding argument is X157's exclusion
of a moving arc. The lane reported no mathematical GAP. I found one
overstatement about the hypotheses of a row identity in [result.md](result.md#L72).
It does not affect the reduction.

## Check

I ran `SW_CORES=4-7 SW_MEM_GB=4 swarm/sw lean-pressure M232 check.sh`
in the clean worktree at `ba458301934bb6268572425a7697a4b4beab6a69`.
**PASS**, exit 0, in the 4096 MiB scope. No comparator was requested or run.

| Check | Result |
|---|---|
| Register and hashes | 169 rows, 124 frozen, 566 project files. All frozen hashes matched. |
| Forbidden constructs | 0 hits |
| Build including tests | Exit 0. 56 declarations use `sorry` across the package. |
| Axiom audit | 9,882 declarations outside tests. Only `Classical.choice`, `Quot.sound`, `propext` and the development allowance for `sorryAx` in proofs and library modules. |

The seven notes about review entries without files predate M232. They concern
`CoreRotation` and three statement and witness pairs for `BinormalKernelRotation`,
`BinormalTraceRotation` and `FormalRotation`. Relative to launch `0bf0c3b`,
the only register change is the draft `RankMixedRowData` row. I verified its
SHA-256 and the generator digest in the file.

Of 637 declarations in the ten affected Lean modules, 628 are free of
`sorryAx` in the audit. The other nine are the five new open lemmas and
the last four entries of the table below.

## Scope and dependencies

[Statement 14](../../lean-pressure/QS/Statements/BinormalMixedRigidity.lean)
retains the full local quantifiers. `RegularOn J` supplies openness, smoothness
and $k>0$. Together with nonemptiness and preconnectedness this covers any
open real interval including the whole line. There is no spatial or period
hypothesis. [The use in 16](../../lean-pressure/QS/Proofs/OneCircleBranch.lean#L52)
takes $J=\mathbb R$ and obtains precisely the seven rows from `HasRows`.
The separate witness of 14 was outside the assignment and remains open.

In the following table, names are in `QS.RankMixed` unless qualified.
“Proved” retains the stated hypotheses of each theorem.

| Declaration | Status |
|---|---|
| [`const_of_ode`](../../lean-pressure/QS/Proofs/RankMixedConstant.lean#L118) | Proved from the three scalar equations at constant $w$. The degree-12 eliminant has leading coefficient $(1024v/(ew^2))^2$ when $\gamma=3vw$. The proof allows $y=0$. |
| [`row21_eq`](../../lean-pressure/QS/Proofs/RankMixedRows.lean#L28), `constant_ode`, [`rigidity_of`](../../lean-pressure/QS/Proofs/RankMixedMain.lean#L144) | Proved as implications. The first uses the recentered identity in part 2 of 12. The second also takes `Row32Identity`. The last additionally takes `NoMovingArc`. |
| `Tab.rep_row`, `Tab.rep_sources` | Proved given the input table certificates. The concrete instances and final comparisons needed for 14 are open. |
| `reducedRows_of`, `noMovingArc_of` | Proved with the indicated row and exclusion hypotheses. |
| `isMovingArc_taylor`, `movingArcAlgebra_of_formal`, `IsMovingArc.flow`, `movingArc_laurent_flow` | Proved. These transfer the equations and give the six-state flow under their explicit premises. |
| `reduced_rows` | `row20_identity`, `row31_reduced`, `row4_reduced` |
| `moving_arc_algebra` | `formal_moving_arc` |
| `no_moving_arc` | All five new lemmas, with 12 as a hypothesis |
| `QS.BinormalMixedRigidity.proof` | All five and the existing [`QS.RankOneDisk.proof`](../../lean-pressure/QS/Proofs/RankOneDisk.lean#L5) |

## Verdict on the five new open lemmas

**All five are acceptable as open steps.** Each `sorry` occupies a whole theorem body
in [RankMixedRows](../../lean-pressure/QS/Proofs/RankMixedRows.lean#L47).
The first four are individual identities for the [disk recurrence](../../lean-pressure/QS/Defs/RankOneRows.lean).
Their common premises are `InL`, $e\ne0$, `RegularOn J` and `RiccatiOn J`.
These give $h=1$, $b=j=d_3=0$, $w=k^2>0$ and $Dm=1+2y/w$.
All extra zero-row premises hold on the entire open set by `MixedRowsOn`.
This allows differentiation of the prescriptions.

| Open lemma | Exact task and use |
|---|---|
| [`row20_identity`](../../lean-pressure/QS/Proofs/RankMixedJets.lean#L102) | Evaluate $R_{20}=2w(Df_2-\mathrm{fd}_2)$ before imposing any row. `reducedRows_of` uses $R_{20}=0$ and cancels $2w$. |
| [`row31_reduced`](../../lean-pressure/QS/Proofs/RankMixedJets.lean#L108) | Given $R_{20}=0$ alone, identify $R_{31}$ with `Data.r31`. The free $f_2$ has coefficient $-6we$. No $R_{30}$ prescription is needed here. |
| [`row4_reduced`](../../lean-pressure/QS/Proofs/RankMixedJets.lean#L114) | Given $R_{20}=R_{30}=0$, identify $R_{42},R_{43}$ with `Data.r42`, `Data.r43`. The second prescription uses $3w$. The values of $f_3,f_4$ disappear. Neither $R_{40}$ nor $R_{41}$ is assumed. |
| [`row32_identity`](../../lean-pressure/QS/Proofs/RankMixedJets.lean#L77) | Given $R_{20}=0$, show that the left side below vanishes. Both `constant_ode` and `noMovingArc_of` then use $R_{32}=Q=DQ=0$ to obtain $Da=\phi$. No division by $G$ occurs. |

$$
 R_{32}+4(Da-\phi)+2I\,DQ+
 \frac{2y\,DQ-(2xy-Dy)Q}{3}
 =\frac{w}{6}D^2R_{20}.
$$

### Symbolic checks of the row identities

I reproduced [the generator log](rank_mixed_rows_check.txt) byte for byte
with `swarm/sw run M232 lean-pressure/gen/rank_mixed_rows.py --check`.
The lane's [disk comparison](xcheck_disk.py) samples three rational jets.
For a polynomial check I read the four [committed expressions](../../lean-pressure/QS/Data/RankMixedRowData.lean)
directly and used [X157's recurrence](../X157/disk.py), retaining independent
derivatives of $f_2,f_3,f_4$ until after taking each curl. I worked over
$\mathbb Q$ modulo $K r-1$, with $(K,r,s,p_i,t_i)=(w,1/w,-m,D^i x,D^i y)$.

All four differences vanished symbolically under the precise hypotheses
in the table, including $R_{31}$ before any $Df_3$ substitution.
I also recovered $R_{21}=Q$, the displayed $D^2R_{20}$ multiplier and the
three pivots. X157's original recurrence with the derivatives prescribed
during the solves gave the same four polynomials. This supports plausibility.
The Lean connection from `RankOne.Data.row` to these polynomials is still open.

<details>
<summary>Reproduce the symbolic checks and the example below from the checkout root</summary>

```sh
SW_CORES=4-7 SW_MEM_GB=4 SW_THREADS=1 swarm/sw run M232 - <<'PY'
import re
import sys
from pathlib import Path

sys.path.insert(0, "swarm/X157")
from disk import Disk
from flint import fmpq

# Use X157's degree solves with free derivatives through the curl.
jets = " ".join(f"F{j}_{i}" for j in (2, 3, 4) for i in range(1, 9))
r = Disk("L", 4, extra=jets)
g = r.g
rows = {}
for j in (2, 3, 4):
    r.der[f"f{j}"] = g[f"F{j}_1"]
    for i in range(1, 8):
        r.der[f"F{j}_{i}"] = g[f"F{j}_{i+1}"]
    r.last.append(f"F{j}_8")
    a, c = r.pair(j-1)
    t = -r.red(r.x*a + r.z*c)/j
    r.put(j, (r.zero, r.zero, t))
    n = r.norm(j)/2
    r.put(j, (n, r.zero, t))
    b = -r.jac(j-1).integral(r.idx["z"])
    r.put(j, (n, b + g[f"f{j}"]*r.x**j, t))
    assert not r.norm(j) and not r.jac(j-1)
    curl = r.curl(j)
    for i in range(j):
        rows[j, i] = r.sub(r.coeff(curl, x=j-i-1, z=i), h=1, d=0)

def D(poly):
    return r.sub(r.D(poly), h=1, d=0)

w, iw, s, f, x, y, e, I, P, v = r.get("K r s f2 p0 t0 e I P H04")
m = -s
G = x*x + y*y
E = G + w/4
Q = 4*D(E) + 2*e*w*m
S = x*D(y) - y*D(x) + (E+G)*y
a = D(S) + 3*e*(w*m*y-x)/2
phi = (w*(g["H22"]/2 + 3*g["H13"]*m/2 + 3*v*m*m) + 3*v*iw
       + e*(2*w*y + w*(2*I+P/2-r.one/2) - I*I + G)/4)
lhs = rows[3,2] + 4*(D(a)-phi) + 2*I*D(Q) + (2*y*D(Q)-(2*x*y-D(y))*Q)/3
assert not r.red(rows[2,1] - Q)
assert not r.red(lhs - w*D(D(rows[2,0]))/6)
example = dict.fromkeys(r.names, 0)
example.update(K=1, r=1, h=1, e=1, H04=fmpq(1,8), t0=fmpq(-1,2))
values = [rows[2,0], rows[3,2], D(a), Q, D(Q), phi, lhs]
assert [r.sub(p, **example) for p in values] == [8, fmpq(1,4), 0, 0, 0, fmpq(1,16), 0]

# Parse the sums and monomials of the generated Lean file at this revision.
src = Path("lean-pressure/QS/Data/RankMixedRowData.lean").read_text()
defs = dict(re.findall(r"^def (\w+) [^\n]*:=\n(.*?)\n\n", src, re.M | re.S))
atom = {"w":w, "iw":iw, "m":m, "f":f, "c.a₃":g["a"], "c.P₁":g["P1"], "c.A₁":g["A1"]}
atom.update({"c."+n:g[n] for n in "eIP"})
atom.update({n:g[n] for n in g if n.startswith("H")})
for i in range(10):
    atom[f"(x {i})"] = g[f"p{i}"]
    atom[f"(y {i})"] = g[f"t{i}"]

def read(name):
    result = r.zero
    for term in re.split(r"\s*\+\s*", defs[name].strip()):
        if term.endswith(" c w iw m f x y"):
            result += read(term.split()[0])
            continue
        term = re.sub(r"\(c\.higher (\d) (\d)\)", r"H\1\2", term)
        pat = r"algebraMap ℝ R \(\((-?\d+)(?: / (\d+))? : ℝ\)((?: \* [^()]+)?)\)((?: \* .+)?)"
        num, den, constants, state = re.fullmatch(pat, term).groups()
        p = r.const(fmpq(int(num), int(den or 1)))
        for factor in (constants+state).split(" * ")[1:]:
            base, _, exp = factor.partition(" ^ ")
            p *= atom[base]**int(exp or 1)
        result += p
    return result

fd = read("fd2")
assert not r.red(rows[2,0] - 2*w*(g["F2_1"]-fd))
assign = {"F2_1":fd}
for i in range(2, 7):
    assign[f"F2_{i}"] = D(assign[f"F2_{i-1}"])
R31 = r.sub(rows[3,1], **assign)
assert not r.red(R31 - read("r31"))
assert r.diff(R31, "f2") == -6*w*e
R30 = r.sub(rows[3,0], **assign)
assert r.diff(R30, "F3_1") == 3*w
assign["F3_1"] = r.red(-iw*r.sub(R30, F3_1=0)/3)
for i in range(2, 5):
    assign[f"F3_{i}"] = r.sub(D(assign[f"F3_{i-1}"]), **assign)
for i in (2, 3):
    assert not r.red(r.sub(rows[4,i], **assign) - read(f"r4{i}"))

# Cross-check the original recurrence with prescriptions in place.
disk = Disk("L", 4)
disk.run()
pairs = [(disk.der["f2"], fd)]
pairs.extend((disk.rows[j,i], read(f"r{j}{i}")) for j,i in [(3,1), (4,2), (4,3)])
for p, target in pairs:
    image = disk.sub(p, h=1, d=0).compose(*[g[n] for n in disk.names], ctx=r.ctx)
    assert not r.red(image - target)
print("Row checks passed")
PY
```

</details>

### [`formal_moving_arc`](../../lean-pressure/QS/Proofs/RankMixedFormal.lean#L97)

This is the substantial fifth obligation. It rules out real formal series
$w,iw,m,f,x,y$ satisfying [`IsMovingArc`](../../lean-pressure/QS/Proofs/RankMixedFormal.lean#L82)
with $w(0)>0$, $x(0)\ne0$, `InL` and $e\ne0$. The system includes $w\,iw=1$,
$Dw=2wx$, the tilt law, $Q=0$, $Da=\phi$, $Df=\mathrm{fd}_2$ and all three
reduced vanishing rows. It is a genuine subproblem. It concerns only the
moving case at one center after removing the disk recursion. The passage from
smooth data, treatment of constant curvature and global constancy on $J$ are
separate proved implications.

If $Dk\ne0$ at a point, continuity gives an open subinterval on which
$Dk\ne0$ throughout. The Taylor map at its midpoint supplies the series
with $w(0)=k^2>0$ and $x(0)=Dk/k\ne0$ there.
Real coefficients give $G(0)=x(0)^2+y(0)^2>0$, so both $w$ and $G$ are units.
The [flow](../../lean-pressure/QS/Proofs/RankMixedFormal.lean#L385) agrees
with [X157 (1)](../X157/lproject.md). The six first derivatives are
rational functions of the states $w,m,x,y,T,A$ regular at the
center after expanding $D(wmy-x)$. Their recursion determines each next
coefficient uniquely in characteristic zero. The local analytic solution
of this regular ODE thus has the same Taylor series. The pivot $-6we$
recovers $f$ from $r_{31}=0$, and $w$ determines its inverse $iw$.
The remaining identities therefore hold on a real arc as well.
No convergence premise is required of the caller.

In particular $Df=\mathrm{fd}_2$ remains a condition after solving for $f$.
This gives $B$ and $DB$, with $R_{43},R_{42}$ the other two rows of
[X157 (2)](../X157/lproject.md#L39). The leading coefficient $8/(3w^2eG)$
is invertible here. The [projection](../X157/lproject.md),
[surface](../X157/lsurface.md) and [curve](../X157/lcurve.md) arguments
of [X157 review §4](../X157/REVIEW.md#L111) remain to be formalized.
The transfer to complex Laurent series supplies a setting for them.
Neither the moving-arc premise nor the constant-curvature argument drops
the boundary $v=e^2/8>0$.

## GAPs and frozen statements

No mathematical GAP in the source argument was reported or found. No frozen
change was proposed or made. Two qualifications matter for reuse.

* [Result, item 4](result.md#L72) calls $R_{20}=0$ necessary and sufficient.
  With $w>0$, the exact condition for the displayed left side to vanish is
  $D^2R_{20}=0$. For example, set $k=h=e=1$, $\tau=-1/2$, $H_{04}=1/8$,
  with all other profile entries, $s$ and all $f_i$ zero. These smooth L
  data satisfy the tilt law. I get $R_{20}=8$, $R_{32}=1/4$, $Da=Q=DQ=0$
  and $\phi=1/16$. The left side vanishes. The Lean lemma asks only for
  sufficiency, which is exactly what both callers need.
* The pivot $2w$ is canceled in `reducedRows_of`. The $3w$ solve belongs to
  the open degree-four evaluation and the $-6we$ solve to the open moving-arc
  argument. The hypotheses justify both. The public proof has yet to discharge
  those steps.

## Package status from the check

All 77 listed proofs have frozen statements. 26 are proved and 51 still
depend on `sorry`. The checker shortens a direct `QS.X.proof` stub to `QS.X`
in the dependencies column. In particular 16 inherits all six dependencies
of 14 and adds 13 and 15.

| Declaration | Status or named `sorry` dependencies |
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
| `QS.BinormalMixedRigidity.proof` | `QS.RankMixed.formal_moving_arc`, `QS.RankMixed.row20_identity`, `QS.RankMixed.row31_reduced`, `QS.RankMixed.row32_identity`, `QS.RankMixed.row4_reduced`, `QS.RankOneDisk` |
| `QS.BinormalMixedRigidity_witness.proof` | `QS.BinormalMixedRigidity_witness` |
| `QS.BinormalSliceRigidity.proof` | `QS.BinormalSliceRigidity` |
| `QS.BinormalSliceRigidity_witness.proof` | `QS.BinormalSliceRigidity_witness` |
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
| `QS.IndependentClockDimension.proof` | `QS.IndependentClockDimension` |
| `QS.IndependentClockDimension_witness.proof` | `QS.IndependentClockDimension_witness` |
| `QS.IndependentClockExclusion.proof` | `QS.IndependentClockExclusion` |
| `QS.IndependentClockExclusion_witness.proof` | `QS.IndependentClockExclusion_witness` |
| `QS.JointBoozerAtlas.proof` | proved |
| `QS.JointBoozerAtlas_witness.proof` | proved |
| `QS.MagneticTimeAnalytic.proof` | proved |
| `QS.MagneticTimeAnalytic_witness.proof` | `QS.MagneticTimeAnalytic_witness` |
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
| `QS.RankOneCircle.proof` | `QS.BinormalSliceRigidity`, `QS.RankMixed.formal_moving_arc`, `QS.RankMixed.row20_identity`, `QS.RankMixed.row31_reduced`, `QS.RankMixed.row32_identity`, `QS.RankMixed.row4_reduced`, `QS.RankOneDisk`, `QS.TransverseKernelRigidity` |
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

## Graph evidence

These lines cover the constant-curvature ODE and the six-state flow for
the mixed branch of [59416ee3](../../knowledge/graph/59416ee3.md).
The full rigidity theorem remains conditional.

Lean: QS.RankMixed.const_of_ode, commit ba458301934bb6268572425a7697a4b4beab6a69, check passed

Lean: QS.RankMixed.movingArc_laurent_flow, commit ba458301934bb6268572425a7697a4b4beab6a69, check passed
