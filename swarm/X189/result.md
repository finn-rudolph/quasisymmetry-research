# X189 · Local continuation by weighted estimates

**Proved** [`QS.NonzeroJoin.carleman_unique_continuation`](../../lean-pressure/QS/Proofs/NonzeroJoinCarleman.lean)
with its original type, on both sides of the joining surface. The last Lean commit
is `090b73c`. No mathematical GAP, no open lemma in this assignment, and no
frozen change made or proposed. The vacuum package, the witness and the other
proofs of 33 are untouched.

## Verification

A targeted build of `QS.Proofs.NonzeroJoinCarleman` and `QS.Proofs.NonzeroPairingJoin`
succeeded. Lean's `#print axioms` lists only `propext`, `Classical.choice`, and
`Quot.sound` for the assigned theorem, `QS.JoinCarleman.System.continuation`,
`QS.NonzeroJoin.local_cauchy` and `QS.NonzeroJoin.nonzeroPairingJoin_of`.
The last takes other companion statements as explicit hypotheses.

**PASS, exit 0** for `SW_MEM_GB=4 SW_TIMEOUT=3600 swarm/sw lean-pressure X189 check.sh`
at `8fc48cd` (same Lean files). All 136 frozen hashes matched, there were zero
forbidden hits, and the build including tests passed. The audit checked 15,568
declarations. All 268 entries from the 13 new modules and the assigned file are
free of `sorryAx`.

In this checkout the only remaining dependencies of `QS.NonzeroPairingJoin.proof`
are [`QS.ResonantBand.jet_energy` and `QS.ResonantBand.jet_moment`](../../lean-pressure/QS/Proofs/ResonantBandJets.lean)
through 32. These are the separate Frenet moment identities. The witness of
33 remains proved. No comparator run was requested.

## Proof and differences from S6 lines 577–616, Q5 §5c

The following steps are separate Lean lemmas in `QS.JoinCarleman`.

1. **Pointwise reduction.** Set $D=B\cdot\nabla$, $u=U\cdot G$, $L=B\times G$,
   with $G=\nabla H$ in the application. The triple product trace identity
   (`QS.ZeroMoment.inner_cross_trace`) gives
   $$
   D_L U=(\operatorname{div}U)L
       - B\times(\nabla u-(DG)^\top U) - G\times (DB)^\top U,
   $$
   where $DG,DB$ in the transposes denote spatial Jacobians. This is
   [`System.binormal_eq`](../../lean-pressure/QS/Proofs/JoinCarlemanEquations.lean#L60).
   It avoids division by frame lengths. Write $v=(U,\partial_1U,\partial_2U,\partial_3U)$,
   $P=|v|^2$, $Y=|Dv|^2$, $X=|\nabla u|^2+|\nabla^2 u|^2$.
   [`System.bounds`](../../lean-pressure/QS/Proofs/JoinCarlemanBounds.lean#L119) bounds
   $|D_Lv|^2, |D^2v|^2$ by $C(X+P+Y)$ and $|\Delta u|^2$ by $C(P+Y)$.
   For the smaller bound, commute each spatial column with $D$. The only extra
   derivative of $\nabla u$ needed is along $B$, controlled because $Du$ is
   linear in $U,DU$ with smooth coefficients. This is formalized in
   [`Track`](../../lean-pressure/QS/Proofs/JoinCarlemanTrack.lean) and
   [`System.lap_bound`](../../lean-pressure/QS/Proofs/JoinCarlemanEquations.lean#L148).

2. **Directional estimates.** Put $s=1/t$. Each inequality carries a flux
   $\mathcal D_s V=s\operatorname{div}V+2d\varphi(V)$ on its right.
   [`Gain`](../../lean-pressure/QS/Proofs/JoinCarlemanBase.lean) keeps the
   neighbourhood uniform in $s$ and records regularity and vanishing on the
   known side. For each real component $f$, the
   [transport and magnetic estimates](../../lean-pressure/QS/Proofs/JoinCarlemanFirst.lean)
   use fluxes $l f^2L$ and $(2afq+\beta q^2)B$ with $q=Df$ and
   $\beta=D\varphi$. The latter completes squares in $\beta q$ and uses
   $\operatorname{div}B=0$. This controls $s|Df|^2$ by a constant times
   $f^2+s^2|D^2 f|^2$ up to its flux.

3. **Elliptic gain.** In [`squares_flux`](../../lean-pressure/QS/Proofs/JoinCarlemanRellich.lean#L169)
   put $w=\nabla u$ and $g=\nabla\varphi$. The multiplier flux is
   $$
   4\left(s^2((g\cdot w)w-|w|^2g/2)+s|g|^2uw+|g|^2u^2g+s^2cuw\right).
   $$
   Here $c$ is constant in space. Completing squares controls $s^3|w|^2$.
   The [Hessian flux](../../lean-pressure/QS/Proofs/JoinCarlemanHessian.lean)
   $\nabla^2u\,w-\Delta u\,w$ supplies the second derivative bound directly.
   Together they give [`elliptic_gain`](../../lean-pressure/QS/Proofs/JoinCarlemanElliptic.lean#L105),
   $A s^5X\le s^4|\Delta u|^2+\mathcal D_s V$, for any prescribed $A>0$
   once the phase curvature along its gradient is sufficiently large.

4. **Order of choices and absorption.** With the oriented label $\rho$ zero
   at $o$ and negative on the known side, use
   $\varphi=-\rho-|x-o|^2+b\rho^2$. Both $D_L\varphi(o)$ and $D^2\varphi(o)$
   are independent of $b$. The former is nonzero and fixes the transport
   multiplier. The latter fixes the magnetic multiplier. The
   [absorption lemma](../../lean-pressure/QS/Proofs/JoinCarlemanAbsorb.lean#L42)
   first obtains $s(P+Y)\le K s^2(X+P+Y)$ modulo a flux. Choose
   $A=2(C+1)K$ before [choosing $b$](../../lean-pressure/QS/Proofs/JoinCarlemanPhase.lean#L160).
   For small enough $s$ the resulting bound is $s^4P\le\mathcal D_s V$.

5. **Localization.** [`localize`](../../lean-pressure/QS/Proofs/JoinCarlemanLocal.lean#L193)
   applies one smooth bump $\chi$ to the total flux. If its inner radius is $R$,
   put $z=2\varphi+R^2$. The derivative error in
   $s\operatorname{div}(\chi e^{z/s} V)$ costs at most $sM|d\chi|$,
   since either $\rho<0$ and $V=0$, or $\varphi\le-|x-o|^2$.
   This covers $\rho=0$ too. The degree-four term of the exponential
   series gives
   $
   0\le\int\chi\max(z,0)^4|U|^2/24\le sM\int|d\chi|
   $
   for all sufficiently small positive $s$. The integral on the left is
   independent of $s$, so it is zero. Its integrand is continuous and
   nonnegative. Thus $U=0$ where
   $\chi$ and $z$ are positive, a neighbourhood of $o$. All regularity is
   local to the given open set.

## Reuse

[`System.continuation`](../../lean-pressure/QS/Proofs/JoinCarlemanContinuation.lean#L45)
works with an arbitrary smooth vector $G$ and needs $Br(o)=0$ only at the
centre. It treats $r-r(o)$ and $r(o)-r$ separately before applying one common
lemma. $B\ne0$ is redundant. The original parameter `hBne` is retained to
preserve the exact signature, hence Lean's unused-parameter warning.
The zero-divergence hypothesis is used in the magnetic estimate.
The proof is independent of the radial continuation result in X192.
