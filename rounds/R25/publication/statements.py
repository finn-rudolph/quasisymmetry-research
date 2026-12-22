from leanedit import *
data=catalog()
s=Batch(data,'Statements')
s.several("""@ActiveClockField At P4, P5 or P6 an active pair of the tested degrees forces nonconstant Taylor
curvature and makes the clock algebraic over the field of curvature derivatives.
If curvature is algebraic over the clock, the data lie in one finite extension.
@ActiveClockField_witness At a turn with A = 2, negative frequency and I₂/n = 1/6, the quadratic pair is
active at P4 despite a zero cosine coefficient. The pressure jets and shifted norm
vanish and curvature is algebraic over the clock.
@AngularDefect The current defect is transported by the field and has a smooth potential
given by a weighted orbit integral. A free extension of the action gives the
spatial identities on the whole solid.
@AngularDefect_witness Two fillings with explicit extended actions. One has zero speed throughout.
The other has a varying parallel current coefficient on each leaf.
@AngularRigidity The axis of an angular filling is a circle. Every rotation about the normal
through its centre preserves the domain, the field and each given torus.
@AngularRigidity_witness_resonant The vacuum example has a preferred joint chart with zero phase speed
on each torus at any constant pressure.
@AngularRigidity_witness_varying With `p = p₀ - 10s` the pressure gradient is nonzero everywhere on the punctured solid.
@AxialStrength Strength is constant and pressure is critical on the axis. The pairing is
nonzero on all sufficiently small tori of the punctured solid.
@AxialStrength_witness The two examples give an action with zero speed and another with
nonzero pressure differential throughout the punctured solid.
@BinormalKernelRotation Given agreement to all orders on a circle, a rank-one primitive Hessian
with binormal kernel gives rotation near the whole circle.
@BinormalKernelRotation_witness In the radial example the primitive Hessian has rank one and kills
the vertical binormal.
@BinormalMixedRigidity In gauge L with nonzero mixed cubic, the given rows force constant curvature
and torsion on an open interval, including the equality case H₀₄ = e²/8.
@BinormalSliceRigidity In gauge L with zero mixed cubic the periodic lower rows give drifting
moments and a possible travelling wave. An actual filling forces constant
curvature and torsion even for an arbitrarily flat residual minimum.
@BinormalSliceRigidity_witness A physical radial disk and a separate local moving wave before imposing
periodicity or a strict transverse minimum.
@BinormalTraceRotation Given agreement to all orders on a circle, a nonzero binormal entry of the
primitive Hessian at one point gives rotation near the whole circle.
@BinormalTraceRotation_witness The definite example and the vertical rank-one example have nonzero
binormal entries of opposite signs.
@CircleRotation Given a circular core, one oriented rotation of unit angular speed has
generator K on the core and all levels below some cutoff, forming an open tube.
@CircleRotation_witness The given normal is opposite to the direction of rotation in two fillings,
one with speed zero and the other with speed minus one.
@ClosedFrenetCircle For a closed curve with constant positive curvature and constant torsion,
the torsion vanishes and the image is a whole circle. On a given circle a
constant-speed primitive orbit of period 2π selects the unit rotation.
@ConicCubicFrequency On a conic with the indicated lower pairs, C₄₃ = 0 excludes any cubic
frequency that fails the period test.
@ConicFifthSlots On a compatible P5 conic of type 1 or 2 with its lower wave, the fifth rows
admit representations realizing the stated polynomials in the lower inputs.
@CoreActionExtension One orientation extends the angular action freely and its primitive
smoothly across the axis, with positive axial pairing and curvature.
@CoreActionExtension_witness Squaring the label of the varying-pressure filling gives unbounded speed
near the axis. The chosen input action must be reversed.
@CubicFirstConic With a cubic as the first active degree on a smooth P5 interval, a moving
type 2 subarc has active index one. Index three vanishes throughout the interval.
@CubicPairConic On an analytic subarc as in `ParticularAlgebraicity`, a first cubic at P5
requires a type 2 or 4/3 conic with its corresponding nonzero wave.
@DefiniteBoozerDisk A definite Hessian of the action primitive gives a normalized flux disk
covering the same small tori.
@DefiniteBoozerDisk_witness The varying-pressure example and its reflection in the equatorial plane
realize both signs of the definite primitive.
@DefiniteCircle With either sign of the definite action primitive, the closed magnetic axis
is a whole circle in physical units, even at constant pressure.
@DefiniteCircle_witness Force-free examples of both signs at constant pressure with axial strength
four and radius two.
@EarlyPairConic At a P5 centre with curvature algebraic over the clock and an early pair
active, the linear and high cubic pairs vanish. Both shifted variables have
zero Taylor series.
@FamilyTranslation Every primitive direction gives a translation preserving B/F and F times
volume, with smooth pairing and speed profiles that never vanish together.
@FamilyTranslation_witness On the resonant band the vertical rotation translates the second angle
on every surface, and strength varies on each surface.
@FillingBand Every joint chart is smooth, the current is tangent, and the punctured
filling is a regular band with pressure constant on each level. The label
interval starts at zero.
@FillingBand_witness The varying-pressure example has a smooth strength profile on each surface
and a nonzero pressure gradient off the axis.
@FiniteOrderCommonLine Strength varies on nearby surfaces off the join. Translation preserves
strength on a collar and its generator agrees with rotation to all orders at the join.
@FiniteOrderCommonLine_witness The vacuum collar has agreement on the lower side and a join of order one.
@FiniteOrderFrontier Agreement with rotation continues at an isodynamic surface of finite transverse order.
@FiniteOrderFrontier_of The common translation line and the two isodynamic joins imply finite-order continuation.
@FiniteOrderFrontier_of_witness The three premises together with the order-one vacuum collar of `FiniteOrderCommonLine`.
@FiniteOrderFrontier_witness Circular vacuum data give a unit-strength join of order one with zero
pairing and zero pressure.
@FlatFrontier Agreement with rotation continues when every transverse strength jet is a flux jet.
@FlatFrontierEstimates The maximum departure on each shorter slab controls the fields and sources.
The rotating mean has a quadratic bound. The six error rules hold uniformly.
@FlatFrontierEstimates_witness The unit-strength shell with poloidal flux as label has zero departure.
@FlatFrontier_witness An entire unit-strength band with nonvanishing pairing realizes the flat case.
@FormalRotation At a circular axis with nonzero phase speed on a dense set of nearby levels,
K agrees to all orders with one oriented rotation and the current defect is flat.
@FormalRotation_witness In the relabeled filling of `CoreActionExtension` the given normal points down
and the nonzero phase speed is unbounded below near the core.
@FullSpeedTest Every full-speed representation at P5 with the selection rule has H ≠ 0 or L ≠ 0.
@HalfSpeedTest Every half-speed representation at P5 with the selection rule has B ≠ 0.
@IndependentClockDimension At a real P4 centre with early transport, both clocks give the same
independence test. Under independence the differential field is finite over two
or three independent coordinates, with x third.
@IndependentClockDimension_witness A first-degree pair is active at P4 on a clock curve with zero pressure slope.
Under the Riccati equation alone, joint independence can occur with all six pairs.
@IndependentClockExclusion For real Taylor data, P4 and C₄₃ = 0 force curvature to be algebraic
over both clocks if either early pair is active.
@IndependentClockExclusion_witness With dependent clocks either early pair can survive the four rows.
With the first pair and a cubic, both remaining P5 tests can fail.
@InnerFilling If strength varies below an attained cutoff, the strict sublevel together
with the axis is an angular filling on that part of the original label interval.
@InnerFilling_witness In the varying-pressure example every label in (0, 1/4) is attained and
strength varies on every level, so every cutoff in this interval works.
@InnerVariation With constant pressure on each level, strength varies on every sufficiently
small enclosing level. No angular hypothesis is needed.
@InnerVariation_witness Constant pressure on each level is compatible with a nowhere-zero pressure
gradient off the core.
@IsodynamicContinuation The same rotation preserving the field and prescribed surfaces on an open
subinterval extends to the whole regular band, even across isodynamic levels.
@IsodynamicContinuation_of The atlas, translation results and three local continuations imply
`IsodynamicContinuation`.
@IsodynamicContinuation_of_witness The seven premises together with a closed-line example of the initial symmetry.
@IsodynamicContinuation_witness An interior subinterval carries the prescribed rotation even with closed
field lines in the resonant example.
@IsodynamicJoinFixedModes At nonzero pairing each fixed nonzero mode has the full five-component bound
with exponent 3/2 up to losses, even at infinite transverse order.
@IsodynamicJoinFixedModes_witness The pairing-one vacuum has an adapted reference with constant profile one.
@IsodynamicJoinGeometry A flux jet through order one forces nonzero speed, force coefficient and
pairing. A cubic describes the two reflected meridian arcs and simple turns.
@IsodynamicJoinGeometry_witness The unit-strength shell agrees with rotation below zero and realizes the
flux jet through order one.
@IsodynamicJoinInputs A single adapted profile and neighbourhood work on both sides for every
sufficiently small radius, regardless of pairing and transverse order.
@IsodynamicJoinInputs_witness Vacuum collars with unit joining strength and flux value zero realize
both the zero and nonzero pairing cases.
@IsodynamicJoinShear A flux jet through order two forces nonzero shear of the second Boozer row.
@IsodynamicJoinShear_witness The unit-strength shell agrees with rotation below zero and realizes the
flux jet through order two.
@IsodynamicJoinTests At every point of a finite-order isodynamic join with nonzero pairing,
each of the four high-mode coefficients has a nonvanishing mixed derivative.
@IsodynamicJoinTests_witness The pairing-one vacuum realizes the orbit, joining jets and order-one test.
@IsodynamicNonzeroPairingJoin At nonzero pairing and finite transverse order, flat agreement gives a
two-sided rotation collar. The given translation includes the joining torus.
@IsodynamicNonzeroPairingJoin_witness The pairing can be one throughout a vacuum collar with a join of order one.
@IsodynamicZeroPairingJoin At zero pairing, flat agreement on an isodynamic join gives a two-sided
rotation collar with no order assumption.
@IsodynamicZeroPairingJoin_witness Pairing can vanish throughout a vacuum collar with a unit-strength join.
@JointBoozerAtlas Joint charts form a smooth local atlas with integral affine transitions.
On angular bands the primitive line is fixed in transported markings.
@JointBoozerAtlas_witness In the resonant example, all shears of the marking in a smooth family
give the same waveform on each fixed leaf.
@MagneticTimeAnalytic In a smooth scalar-pressure equilibrium, interior trajectories and the full
derivative of a local flow in its initial point are real analytic in magnetic time.
@NonzeroPairingJoin At a torus of nonzero pairing, agreement from either side with a fixed
unit rotation extends through a collar, including when phase speed vanishes.
@ParticularAlgebraicity On a moving analytic arc with particular data through degree two, P4 and a
finite Fourier residual for particular C₄₃ give algebraic lower germs.
Smooth data give such an analytic subarc.
@ParticularConics One of the two conics describes the entire moving smooth particular P5 arc.
@ParticularPlaces Every complex place of a moving algebraic particular P5 germ with real
data obeys the finite bounds and pole table. Only bounded poles survive.
@PeriodicMomentRigidity Periodicity of all four functions, including m, forces x and y to vanish
for all real coefficients in the two moment equations.
@PeriodicMomentRigidity_witness Arbitrary forcing coefficients admit stationary data when both means are
chosen accordingly.
@PreferredHelicity For any circle and rotation supplied by `AngularRigidity`, each leaf admits
the preferred marking. Every primitive phase agrees with linking up to sign,
giving helicity ±(1,0) in that marking.
@PressureP5Rigidity P5, the transport selection rule and the local tests Π force constant curvature,
torsion and tilt on the entire connected interval.
@PressureP5Rigidity_witness The helix satisfies P5 and Π. Without Π a conic satisfying P5 can have
nonconstant curvature.
@PressureRows A gauged equilibrium disk gives the Riccati equation and all ten level-six
rows. For smooth inputs the newest pairs give the stated increments.
@PrimitiveRanks The primitive has one transverse signature around the core. Rank zero gives
cubic estimates and identity linear return. Positive rank gives a signed label.
@PrimitiveRanks_witness All three ranks and both directions of the rank-one kernel occur.
@PropagateRotation An oriented rotation agreeing with K on an open shell gives K on the whole
angular band and preserves the field and every prescribed torus.
@PropagateRotation_witness An interior shell with the purely poloidal action or the oppositely
oriented resonant action.
@QuasisymmetricMarking For a given circle and rotation the preferred marking gives helicity ±(1,0)
on varying surfaces and a choice of first-angle phase on constant surfaces.
@QuasisymmetricMarking_witness The resonant filling has preferred phases and helicity. A rotational filling
can also have a nowhere-zero force-free multiplier varying away from the core.
@RadialTransport Force balance gives the mean and two gauges. A nonzero homogeneous Taylor
coefficient forces an initial interval of constant rational transform with a
common clock for all pairs.
@RankOneCircle Either sign of the rank-one primitive Hessian gives a full circle with
zero torsion in the original units, including at constant pressure.
@RankOneCircle_witness Both kernel directions with positive sign and their doubled, reflected
counterparts with negative sign.
@RankOneDisk Rank one gives a normalized strength disk with the actual multiplier and
the shape and curl equations through degree four. The free variation and full
cubic scalar identity also hold before imposing the rows.
@RankOneDisk_witness Both physical gauges occur. A separate example with an unrestricted cubic
illustrates the recentered column before imposing any strict minimum.
@RegularAngularAction The primitive angular translations give a smooth free action on the whole
regular interval, with smooth profiles and primitive, in either orientation.
@RegularAngularAction_witness The difference of the two fields in `FillingExample` is purely poloidal.
On the punctured band it has zero pairing and speed −1.
@ResonantAzimuthal On an interval of zero phase speed one oriented rotation gives K.
The field is a constant times the azimuthal gradient, and current and dp vanish.
@ResonantAzimuthal_witness Reversing the action of the resonant filling gives speed zero and pairing
−1 on the whole regular interval.
@Rigidity_witness The field `∇φ` of `QS.FillingExample` satisfies the hypotheses of `QS.Rigidity`.
See the witness in `statements/Rigidity.md`.
@RotationIsTranslation A rotation preserving the field and the leaves acts by one primitive
translation throughout the chosen joint family.
@RotationIsTranslation_witness The resonant example has full rotation symmetry with the azimuthal
derivative parallel to the field.
@SingularDefectBounds Near any critical orbit of rank at most one, including regular zero-speed
orbits, all derivatives of h and r_h are bounded by every power of |dΨ|.
@SingularDefectBounds_witness The resonant and radial examples give critical orbits both on regular
tori and on a rank-one axis.
@SymmetryOfMatch On an open subinterval where the generators agree, rotation preserves
the field and each leaf and equals the translation at every time.
@SymmetryOfMatch_witness Agreement on a proper interior interval even with zero cross product
everywhere in the resonant example.
@ThirdSpeedExclusion With j₂ = 0, a first cubic in index three alone on a type 4/3 conic fails P5.
@TranslationDefect Two zero-mean scalars govern the bracket, divergence, magnetic form and
strain relative to a rotation, including where the translation speed vanishes.
@TranslationDefect_witness Translation of the first angle in the resonant example gives nonzero σ
somewhere on every leaf.
@TransverseKernelRigidity Periodic real data in gauge V satisfying all six rows after the algebraic
solves have constant curvature and torsion, including the zero-state and flat cases.
@TransverseKernelRigidity_witness A periodic physical example in gauge V with positive G and a separate
example of the lower rows with varying curvature and G = 0.
@VaryingFrontier Agreement with rotation continues at a surface where the strength varies.
@VaryingFrontier_witness In the resonant example strength varies on every leaf and both one-sided
matches hold in one family.
@ZeroHessianCircle In physical units a zero primitive Hessian forces a circular axis.
Both torsion and the parallel current coefficient vanish on it, even for
a flat primitive.
@ZeroHessianCircle_witness In the resonant example a constant primitive and pressure allow every
positive axial field strength.
@ZeroHessianMoments At unit axial strength, a zero primitive Hessian gives periodic moments
for every initial shear, including a vanishing quartic and both current subtractions.
@ZeroHessianMoments_witness Rotational fillings of either sign have two nonzero means at shear one.
The field formula in `RankExamples` applies to any rotation-invariant primitive.
@ZeroHessianRotation On a circle with zero primitive Hessian, agreement with rotation to every
order gives equality with that rotation in a neighbourhood.
@ZeroHessianRotation_witness The resonant family permits formal agreement with a constant primitive
at every positive field scale.
@ZeroHessianRotation_witness_quartic The primitive has rank zero and a nonzero quartic at every core point.
Here `rankOneField` is the field formula for a rotational primitive of any rank.
@ZeroPairingJoin At a regular torus of zero pairing, flat agreement with a fixed unit rotation
gives equality on a two-sided collar, with no condition on nearby pairing zeros.
@ZeroPairingJoin_witness In the poloidal example the pairing vanishes identically and every
regular torus has flat agreement.""")
for name,parts in data.items():
    if not name.startswith('Statements/') or name in front: continue
    base=name.split('/')[1].split('_witness')[0]
    doc='statements/'+base+'.md'
    assert (ROOT/doc).is_file()
    if name.endswith('Rigidity_witness') and base=='Rigidity': continue
    if doc not in parts[0]:
        parts[0]=pack(parts[0],extract(parts[0])+'\nSee `'+doc+'`.')
if __name__=='__main__':
    render(data,'Statements',refs,numbers)
    put_comments(data,{'Statements'})
