# X191 · Companion 18

**Proved in Lean, internally checked.** [QS.RadialTransport.proof](../../lean-pressure/QS/Proofs/RadialTransport.lean)
has exactly the [frozen statement](../../lean-pressure/QS/Statements/RadialTransport.lean).
There are no open lemmas, GAPs or proposed statement changes. I continued
M254's preserved proof on X191. Commits `43158bd` and `e3d6e2c` close the
two remaining holes, `shift_c03` and `transported_pairs`, respectively.

## What is proved

1. [Force](../../lean-pressure/QS/Proofs/DiskRadialForce.lean) holds on the
   whole given disk. M254 pulled back the curl equation, combined both
   transverse components at positive flux and extended by continuity to
   the core. The mean uses both full periods. Differentiating the
   combined longitudinal profile restores the term $+\omega_\psi I$.
   Smoothness of the radial mean at zero follows from even restriction
   to a diameter and repeated smooth division of the derivative by radius.
2. [The gauge change](../../lean-pressure/QS/Proofs/DiskRadialStep.lean)
   gives a second normalized disk of the same equilibrium with all the
   specified profiles. On the inverse image of the new vertical diameter,
   $z(v)=v(\sin(cv^2),\cos(cv^2))$, the derivatives at zero are $(0,1)$,
   $0$, $(6c,0)$. The third derivative chain rule and $db(0)=du$ give
   $\widetilde c_{03}=c_{03}+c$. Thus take $c=-c_{03}$. M254's construction
   integrates $V_\psi=(\langle\beta\rangle-2cI)/G$ with $V(0)=0$ after
   shrinking to $G>1/2$. Its frame calculation verifies the translated
   disk, including the signed Jacobian and both covariant pairings.
3. [The split](../../lean-pressure/QS/Proofs/DiskRadialSplit.lean) holds
   for **every** disk in the two gauges. The weighted angular primitive
   gives the particular term. No division by a pressure derivative occurs.
   At each zero of the slope $H=\beta$, including constant pressure.
   Periodicity and transport make the longitudinal integral rotation
   invariant. Averaging once more and exchanging integrals proves it is
   zero. [The jet theorem](../../lean-pressure/QS/Proofs/DiskRadialJets.lean)
   supplies one family for all degrees, both phases, and all real longitudes.
   Flatness gives a zero family without any assertion that $H$ vanishes
   on a neighborhood.

## Route for the jets

I replaced the double Fourier argument of [X162 §2](../X162/disk.md#2-transport-including-accumulating-plateaus)
by two steps.

* [Return and persistence](../../lean-pressure/QS/Proofs/DiskRadialReturn.lean).
  A nonzero derivative on one signed diameter excludes zeros on a whole
  short positive ray by repeated applications of Rolle’s theorem. On each circle meeting that ray,
  characteristics and longitudinal periodicity give angular periods
  $2\pi$ and $2\pi g\omega$. An irrational ratio makes the periods dense.
  Continuity and centering would then force zero on the circle. The
  intermediate value property fixes the rational speed on a full initial
  interval including its endpoint zero. Separate accumulating plateaus
  cannot suffice.
* [Circle jets](../../lean-pressure/QS/Proofs/DiskRadialCircle.lean)
  inherit centering by repeated differentiation of a zero integral.
  The degree-$j$ transverse differential restricted to the unit circle
  has [harmonics](../../lean-pressure/QS/Proofs/DiskRadialHarmonics.lean)
  of parity $j$ and index at most $j$ by induction on multilinear slots.
  [A finite average](../../lean-pressure/QS/Proofs/DiskRadialAverage.lean)
  over the $h$ returns for $g\omega=p_*/h$ in lowest terms, minus the
  angular mean, fixes the jet and retains precisely the permitted positive
  indices divisible by $h$. Translating $\theta$ by $-nl$ rotates the
  coefficients by $mnl$. This gives the signed oscillator law, full
  period and constant squared length, positive for each present pair.

## Scope and reuse

The abstract plateau proof needs only continuity of the speed and its
nonvanishing at zero. It uses angular centering without the longitudinal
mean. The latter is separately established on the whole disk.
The centered split uses only the mean part of the gauge. The cubic
condition is available for the later rows. The proof assumes
`IsBoozerDisk` directly. Constructing that chart belongs to 17 and
reconstructing the physical rows from these same pairs belongs to 19.
The witness, frozen modules, library and vacuum project are unchanged.

## Verification

`SW_MEM_GB=4 swarm/sw lean-pressure X191 lake build QS.Proofs.RadialTransport`
passed. A separate `#print axioms` check of `hasRadialForce`, `gauge_step`,
`transported_pairs`, `split` and `QS.RadialTransport.proof` returned only
`propext`, `Classical.choice` and `Quot.sound` for each.

`SW_MEM_GB=4 swarm/sw lean-pressure X191 check.sh` passed on proof commit
`e3d6e2c`. All 136 frozen hashes passed, there were zero forbidden hits,
the project built and 14,768 declarations were audited. The status line
is `QS.RadialTransport.proof frozen proved`. Other statements, including
the separate witness, still have placeholders outside this proof.

The sandbox mounted the Git index read-only. I used the preapproved Git
commands for named commits and ran `swarm/sw sync X191` on a scratch copy
of the clean index, as in X175.
