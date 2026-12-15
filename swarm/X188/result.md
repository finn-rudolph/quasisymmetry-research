# X188 · Local Boozer disk at a definite critical orbit

## Result

**Proved** [`QS.DefiniteDisk.exists_local_disk`](../../lean-pressure/QS/Proofs/DefiniteDiskConstruction.lean).
This closes the sole remaining input of M246's proof of
[`QS.DefiniteBoozerDisk.proof`](../../lean-pressure/QS/Proofs/DefiniteBoozerDisk.lean), statement 17.
No open helper, mathematical GAP or proposed change to a frozen statement.
I left the witness, all frozen modules, the vacuum package and the other lanes' proofs alone.

## Construction and differences from the sources

The new helpers live in `QS.DefiniteDisk.Chart` in the pressure package.
The construction works in the original units with the prescribed action and $g=1$.
M246 still performs the normalization and proves full leaf coverage.

1. [`exists_morse_data`](../../lean-pressure/QS/Proofs/DefiniteChartData.lean)
   takes the product from `CoreAction.exists_orbitProduct'` inside the region of
   `PrimitiveRank.signedLabel_of`. Pulling the signed Hessian back to the section gives
   a positive form because the derivative of the product is injective, the Hessian
   kills the orbit direction and the primitive is critical. The
   [integrated Hessian](../../lean-pressure/QS/Proofs/DefiniteChartTaylor.lean)
   gives $f(z)=C(z)(z,z)$ for $f=\epsilon(\Psi -\Psi_0)$. I use a
   [triangular completion of the square](../../lean-pressure/QS/Proofs/DefiniteChartMorse.lean)
   in place of the symmetric matrix square root of X162 §4. After inverting locally
   and rescaling to the unit disk, $\Psi=\Psi_0+c t$, $t=|z|^2/2$, $c\ne 0$.
   Pairing and physical pressure are smooth profiles of $t$ by the signed label.
2. [`MorseData.projected`](../../lean-pressure/QS/Proofs/DefiniteChartPrimitive.lean)
   applies the Hamiltonian identity of 06 to both coordinate vectors. With $F=|B|^2$,
   $Y=B/F$, signed density $j$ and longitudinal speed $q$, we get
   $Y=q\partial_\phi+(c/j)R$, where $R=(-v,u)$ is the angular vector.
3. [`exists_straight`](../../lean-pressure/QS/Proofs/DefiniteChartStraight.lean)
   combines the two angular corrections of X162 §4 and X164 §3. Write
   $J_d=\langle j\rangle$, $M=\langle jq\rangle$, $Q=M/J_d$ and let $D(f)$ be the
   [smooth angular primitive](../../lean-pressure/QS/Proofs/DefiniteChartMean.lean)
   of $f-\langle f\rangle$. Add $D(j)/J_d$ to the angle and
   $L=(QD(j)-D(jq))/c$ to the longitude. The second correction uses the weighted
   average $Q$ since both corrections are computed on the **original** disk.
   Choose $\sigma=\pm 1$ with $H=\sigma M>0$ near zero and reflect the second coordinate if
   $\sigma=-1$. The flux is $\psi=\int_0^t H(s)\,ds$. Its ratio to $t$ is smooth positive
   through zero by [integration on a fixed interval](../../lean-pressure/QS/Proofs/DefiniteChartFlux.lean).
   The resulting Cartesian map $T$ of the disk has invertible linear part.
4. With $V$ a local inverse of $T$, the
   [map back to the product](../../lean-pressure/QS/Proofs/DefiniteChartPull.lean)
   is $(l,z)\mapsto(l-L(Vz),Vz)$. Only the disk is shrunk, so the original longitude
   fibers and action hold for all real times. Strict increase of the flux and
   [`smooth_profile`](../../lean-pressure/QS/Proofs/DefiniteChartProfile.lean)
   turn $t(Vz)$ into a smooth profile of $\psi$, including the endpoint. The new
   velocity is $Y=Q(X_l+\omega RX)$ with $\omega=c/H$.
5. [`FieldChart.volume_off`](../../lean-pressure/QS/Proofs/DefiniteChartField.lean)
   pairs $B\times K$ with the radial derivative of the chart. The result is
   $\omega |z|^2 F Q S=\omega |z|^2$ off the axis. By continuity $FQS=1$ everywhere,
   giving the contravariant form with the actual Jacobian.
   [`FieldChart.exists_covariant`](../../lean-pressure/QS/Proofs/DefiniteChartForms.lean)
   uses $B\cdot K=G$ and $B\cdot Y=1$ to get $I=(1/Q-G)/\omega$. Since $I(0)=0$,
   smooth one-sided division gives $I=2\psi J$. The remaining components $a,b$
   obey $ub=va$. [`divide_radial`](../../lean-pressure/QS/Proofs/DefiniteChartDivision.lean)
   divides $a$ by $u$ with parameters, then extends $b=v\beta$ by continuity.
   This proves both Cartesian covariant rows at the center as well.

The planar Morse lemma, smooth radial profiles, one-sided division and parameterized
covector division are reusable independently of the MHD hypotheses. The straightening
step needs only nonvanishing initial speeds and density near the center in addition to
smoothness. Neither pressure variation nor an irrationality assumption enters.

## Verification

Internally checked at Lean commit `63bbe3580fab0116084797dce2bb8bd9c8ca36d4`.
The command `SW_MEM_GB=4 SW_TIMEOUT=3600 swarm/sw lean-pressure X188 check.sh`
passed with exit 0 in the 4096 MiB scope. All 136 frozen hashes matched,
the forbidden-construct scan had zero hits, the package built with tests,
and the audit checked 14,702 declarations. It lists `QS.DefiniteBoozerDisk.proof`
as **frozen, proved**. The axiom sets of both that theorem and
`QS.DefiniteDisk.exists_local_disk` are exactly `propext`, `Classical.choice`
and `Quot.sound`. All 208 audited declarations in the 17 new modules and
`DefiniteDiskConstruction` are free of `sorryAx`. The package has 51 direct
admissions elsewhere, including the separate `DefiniteBoozerDisk_witness`.
No comparator or independent review was run in this lane.

The shared index is read-only inside the sandbox. I committed the named files
using the approved Git commands. The required `swarm/sw sync X188` runs report
an index lock error during staging and find no pending changes after these commits.
