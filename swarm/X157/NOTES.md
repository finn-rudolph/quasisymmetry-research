STATUS 05:17 | now: binormal kernel, nonzero e | since last: CLAIM circle also for binormal e=0 incl flat by actual slice propagation | next: classify variable-energy arcs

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
