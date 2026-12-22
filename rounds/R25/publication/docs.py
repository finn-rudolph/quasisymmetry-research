"""Recast statement notes, retaining mathematical detail and linking to each Lean statement and proof."""
from project import *

def unit(p):
    s=p.read_text()
    head,source,*data=s.split('\n\n')
    assert source.startswith('**Exact source.**'),p
    if data[0].startswith('> '): data.pop(0)
    if p.stem in ('AngularRigidity','JointBoozerAtlas','RegularAngularAction','AngularDefect',
            'AxialStrength','CoreActionExtension','PrimitiveRanks','CircleRotation','PreferredHelicity','ZeroHessianRotation'):
        data.pop(0)
    clean=re.sub(r'^# (?:Proposition |)(?:B4\.\d[a-d]?|B\d|[A-J]\d?|\d\d[πECHF′]?)[.] ', '# ',head)
    name=p.stem
    links = [f'[Lean statement](../QS/Statements/{name}.lean)',f'[Proof](../QS/Proofs/{name}.lean)']
    for w in sorted((ROOT/'QS/Proofs').glob(name+'_witness*.lean')):
        label='Example'+(' ('+w.stem.split('_witness_')[-1]+')' if '_witness_' in w.stem else '')
        links.append(f'[{label}](../QS/Proofs/{w.name})')
    links.append('[Proof guide](../PROOF.md)')
    return clean,' ·\n'.join(links),'\n\n'.join(data).strip()

ids={}
raw={}
for p in sorted((SRC/'statements').glob('*.md')):
    if p.stem=='Rigidity': continue
    head=p.read_text().splitlines()[0]
    key=re.match(r'^# (?:Proposition )?(\S+?)\. ',head)
    if key: ids[key[1]]=p.stem
    raw[p.stem]=unit(p)
ids.update({'B4.4':'FiniteOrderFrontier','B4.4a':'FiniteOrderCommonLine','B4.4b':'IsodynamicZeroPairingJoin',
 'B4.4c':'IsodynamicNonzeroPairingJoin','B4.1a':'FamilyTranslation','B4.1b':'RotationIsTranslation',
 'B4.1c':'SymmetryOfMatch','B4.1d':'TranslationDefect'})
name_id={v:k for k,v in ids.items()}
def label(m):
    text,target=m[1],m[2]
    base=target.split('.')[0]
    if base not in name_id: return m.group()
    key=name_id[base]
    if key==text:
        text=base
    elif text.startswith(key+', '): text=text[len(key)+2:]
    elif text.startswith(key+"'s "): text=text[len(key)+3:]
    elif text.endswith(' of '+key) or text.endswith(' in '+key):
        text=text[:-len(key)-4]
    elif text.startswith(key+' '):
        text=text[len(key)+1:]
    return f'[{text}]({target})'

def standard(s):
    s=re.sub(r'\[([^\[\]]+?)\]\((\w+\.md[^)]*)\)',label,s)
    s=s.replace('Rigidity.md#quasisymmetry-on-a-flux-surface','Rigidity.md#quasisymmetric-fillings')
    s=s.replace('VaryingFrontier.md#common-setting-for-b43-through-b45','VaryingFrontier.md#common-setting')
    s=s.replace('IndependentClockDimension.md#data-for-27-and-28','IndependentClockDimension.md#data-and-clocks')
    s=s.replace('ThirdSpeedExclusion.md#conics-and-lower-waves-d1-and-d2','ThirdSpeedExclusion.md#conics-and-lower-waves')
    s=s.replace('ConicFifthSlots.md#representation-and-tests-d3','ConicFifthSlots.md#representation-and-tests')
    return s

def doc(name, intro='', changes=(), title=None, body=None):
    head,links,source=raw[name]
    if body is None: body=standard(source)
    for old,new in changes:
        if old not in body: raise ValueError(f'{name} missing {old!r}')
        body=body.replace(old,new)
    text='\n\n'.join(x.strip() for x in [('# '+title if title else head),links,intro,body] if x.strip())+'\n'
    # Separate displayed math from prose, while keeping consecutive equations and nested list indentation.
    text=re.sub(r'(?m)^([^\s$].*|[^\s].*\S)\n\$\$\n(?= [^$]|\\)',r'\1\n\n$$\n',text)
    text=re.sub(r'(?m)^(\$\$)\n(?=[A-Za-z*])',r'\1\n\n',text)
    (ROOT/'statements'/(name+'.md')).write_text(text)
    done.add(name)

done=set()
doc('AngularRigidity',r"""This is the part of [rigidity](Rigidity.md) used on the inner solid.
Here the strength varies on **every** torus, and the pressure is assumed
constant on each torus. The label may range over any nonempty open
interval. The general proof obtains such a solid by
[restricting the filling](InnerFilling.md).""",[
    ('Use the [two tests in the plan](../../rounds/R24/formalization/README.md#scope-and-test-cases).',
    'The two [explicit fields](../QS/Defs/FillingExamples.lean) use the same torus and label.'),
    ('In particular $c$ includes the density for the label $s$. Its sign corresponds',
    r"""The two rows are $(I,G)$ and $(-R,O)$ in the notation of the
[main theorem](Rigidity.md#boozer-angles). The second row includes the
density for the label $s$. Its sign corresponds""")])
doc('JointBoozerAtlas',r"""On a regular band, charts given separately on each torus can be chosen
to vary smoothly near any one of them. When the strength varies on
every torus, the primitive phase is fixed up to sign in a continuously
transported marking.""",[
    ('of\n[AngularRigidity]', 'of\n[an angular filling]')])
doc('RegularAngularAction',r"""The symmetry field is the infinitesimal motion in the angle direction
$(N,M)$ that leaves $M\theta-N\phi$ unchanged. Here it is called $K$.
Choosing an orientation makes these local directions into one circle
action throughout the band.""",[
    ('in the forms of [JointBoozerAtlas]', 'using the [two Boozer forms]'),
    ('The coefficient $a$ is $w_s$ of X162 in the given label. It can vanish\non individual tori or entire intervals.',
     'The phase speed $a$ may vanish on individual tori or entire intervals.'),
    ('so this example tests zero pairing on a band only.', 'so this is an example of zero pairing on a band only.')])
doc('AngularDefect',r"""Averaging around the angular action separates the invariant part of the
magnetic one-form from a multiple of $d\Psi$. The coefficient of this
difference stays smooth even where $d\Psi$ vanishes.""")
doc('AxialStrength',r"""Force balance relates the transverse gradient of the squared strength on
the axis to the curvature vector of the axis. The result also controls
the pairing of the field and the action generator on nearby tori.""")
doc('CoreActionExtension',r"""After one choice of orientation, the action extends smoothly through the
magnetic axis. The axis becomes a single orbit, with a transverse disk
on which one can study the primitive $\Psi$.""",[
    ('all of [RegularAngularAction]', 'the [regular action conditions]'),
    ('in the convention of 02.',r'where $[K,B]=DB\,K-DK\,B$.')])
doc('PrimitiveRanks',r"""The Hessian of the action primitive $\Psi$ has one rank and one sign
along the whole magnetic axis. This splits the proof of circularity into
the cases of [rank zero](ZeroHessianCircle.md), [rank one](RankOneCircle.md)
and [rank two](DefiniteCircle.md).""",[
    ('as in [AngularRigidity]','as in the [definition of an angular filling]'),
    ('use the actions\nof [AngularDefect]', 'use the [corresponding actions]'),
    ("""For rank one use both [S6 controls](../../rounds/R22/strategy/strategy.tex#L972)
checked in [X157, disk](../../swarm/X157/disk.md#physical-controls) and
[review §1](../../swarm/X157/REVIEW.md#L56). In cylindrical coordinates""",
    """Two rank-one examples distinguish the vertical and radial directions
of the nonzero part of the Hessian. In cylindrical coordinates""")])
doc('SingularDefectBounds',r"""At a critical orbit of transverse rank at most one, the defect and its
primitive vanish faster than every power of the size of the gradient of
$\Psi$. The estimate holds for spatial derivatives of all orders.""",[
    ('$r_h$ of [AngularDefect]', '$r_h$ from the [defect identities]'),
    (r'$\Psi_r$ of [PrimitiveRanks]', r'$\Psi_r$ in the [rank-one examples]')])
doc('ClosedFrenetCircle',r"""Constant curvature and torsion give a local description of a curve.
Periodicity forces the torsion to vanish and fixes the image as a circle.
The last assertion determines the rotation generator on that circle.""",[
    ('speed $2$ and tests the choice of the opposite normal.', 'speed $2$ corresponding to the opposite normal.')])
doc('ZeroHessianMoments',r"""With unit strength on the axis, the geometry at rank zero yields two
periodic differential equations. Their forcing terms use the actual
quartic of $\Psi$ and its period averages. The quartic may vanish.""",[
    ('as in [AngularRigidity]', 'as in the [axis hypothesis]'),
    ('The additive constant in $m=-s_c$ is free.', 'The additive constant in $m$ is free.'),
    ('The functions solve the full system of\n[PeriodicMomentRigidity]', 'The functions solve the [periodic moment system]'),
    (r'\lambda_{\rm 10}=\lambda_0',r'\lambda_{\rm moment}=\lambda_0'),
    ('In detail, for $S,\\mathcal T$ of 10 define',r"""Here $\lambda_{\rm moment}$ denotes the parameter called $\lambda$ in
that system. With $S$ and $\mathcal T$ as defined there, put"""),
    (r"""In S6's convention $S_{\rm S6}=-2S$, so $4S_{\rm S6}''$ is
$-24/A_0$ times $D(c_4,d_4,e_4)-\langle D(c_4,d_4,e_4)\rangle$.""",r"""For example, the first equation gives
$S''=(3/A_0)(D(c_4,d_4,e_4)-\langle D(c_4,d_4,e_4)\rangle)$."""),
    (r"""Use both signs $\epsilon=\pm1$ of
[X156's rotational control](../../swarm/X156/moments.md#rotational-controls-for-both-signs),
from [X154 (87), exponent two](../../swarm/X154/finite_control.md#L14).""",
    r"""The following rotational examples work for both signs $\epsilon=\pm1$."""),
    ('at unit strength also tests the zero quartic.', 'at unit strength realizes the zero quartic.')])
doc('PeriodicMomentRigidity',r"""Periodicity of all four unknowns, including $m$, forces $x=y=0$.
In the [geometric application](ZeroHessianMoments.md#theorem), the
forcing coefficients come from the quartic of $\Psi$. Here any four
real coefficients are allowed.""",[
    ("""Here $P(t)=p_0+3p_1t+3p_2t^2+p_3t^3$. The coefficients come from
a quartic in [the application of 09](../../swarm/X156/moments.md#the-quartic-and-the-two-constants).
The theorem allows every polynomial of this form, including constants.

""",''),
    ('As in [X156, review §2](../../swarm/X156/REVIEW.md#2-controls-and-the-pilot),\ntake any', 'Take any')])
doc('ZeroHessianCircle',r"""When the transverse Hessian vanishes, [periodic moment rigidity](PeriodicMomentRigidity.md)
and [closure of the axis](ClosedFrenetCircle.md) give the circle in the
original physical units.""",[
    ('They test arbitrary field units and a completely flat primitive.', 'They allow arbitrary field units and a completely flat primitive.')])
doc('PreferredHelicity',r"""The rotation identifies the direction along which the strength is
constant. The winding numbers below express the complementary phase
in any choice of joint angles.""")
doc('RankOneDisk',r"""Use field strength as one coordinate on a disk transverse to the action.
The other coordinate fixes the area form. There are two ways the Hessian
can meet the binormal, and they lead to different equations for the
undetermined binormal displacement.""",[
    ('See the [physical checks](../../swarm/X157/controls.txt).\n',''),
    ('This tests $R_{21}=2$ before\nimposing the extremum and permits a varying trial $f$.', 'Then $R_{21}=2$ before\nimposing the extremum, and the trial function $f$ can vary.')])
doc('TransverseKernelRigidity',r"""In the transverse case, the disk equations determine the free binormal
coefficient algebraically. Periodicity of curvature, torsion and tilt
then rules out every solution with varying curvature or torsion.""",[
    ('Use [RankOneDisk]', 'Use the [rank-one disk recurrence]'),
    ("""four raw equations give the four **corrected** equations of
[X157, disk (2)](../../swarm/X157/disk.md#L201) by differential
combinations. In the notation there $b_{20}=e/4$, $b_{11}=j/3$,""",
    """four equations yield [four differential combinations](../QS/Proofs/TransverseInvCorrect.lean)
on arcs with $G>0$. Write $b_{20}=e/4$, $b_{11}=j/3$,"""),
    ("""See the [substitutions](../../swarm/X157/vcheck.txt). Both further
raw rows are retained for the bounded pole analysis.""",r"""The analysis at bounded poles also uses $R_{42}$ and $R_{40}$."""),
    ('This nonperiodic test satisfies', 'This nonperiodic example satisfies'),
    ('It tests only the indicated lower equations.', 'Thus the lower equations alone allow nonconstant curvature.')])
doc('BinormalMixedRigidity',r"""In the binormal case a nonzero mixed cubic coefficient makes one of the
equations determine $f_2$ itself. Its prescribed derivative supplies an
extra compatibility condition, strong enough for local rigidity.""",[
    ('Here is a rotational control at the equality', 'Here is a rotational example at equality'),
    ("""For each pressure offset this admits the rank-one filling of 06
with radial Hessian and the unit disk normalization of 12. It has""",
    """For each pressure offset this gives a rank-one filling with radial
Hessian and the [disk normalization](RankOneDisk.md) in the original
units. It has""")])
doc('BinormalSliceRigidity',r"""When the mixed cubic vanishes, the periodic equations alone lead to a
possible travelling wave. A strength slice of the actual disk rules it
out, even if the remaining minimum is flat to all orders.""",[
    ('periodic L data of 12', 'periodic data in gauge L'),
    ("""On the recentered curves take the local radial gauge of
[X157 §2](../../swarm/X157/constant.md#L176). With each curve's own
arclength derivative and Frenet quantities the scalar estimate there is""",
    """Recenter the radial gauge along these curves. With the arclength
derivative and Frenet quantities of each curve the scalar estimate is"""),
    ("""bounds of [SingularDefectBounds](SingularDefectBounds.md) supply the multiplier control
on this slice. The three fixed tests and tangent energy estimate of
[X157 §3](../../swarm/X157/constant.md#L295) would force $H(0,t)=0$""",r"""[defect bounds](SingularDefectBounds.md) control the multiplier
on this slice. The [three independent tests](../QS/Proofs/RankSlicePhysical.lean)
$1,s,s^2+w^{-2}$ and the [energy estimate](../QS/Proofs/SliceDriftClose.lean)
would force $H(0,t)=0$"""),
    ("""To test the travelling wave before imposing periodicity and strict
nesting, use [X157's local test](../../swarm/X157/REVIEW.md#L110).
On some open interval about zero there are smooth L data with""",
    """A local example illustrates the travelling wave before imposing
periodicity and strict nesting. On some open interval about zero there
are smooth data in gauge L with"""),
    ('No period, closure or filling is asserted for this test.', 'No period, closure or filling is asserted for this example.')])
doc('RankOneCircle',r"""The three rigidity arguments on a rank-one disk give a common geometric
conclusion after undoing the similarity used to normalize the disk.""",[
    ('For the similarity of 12,', 'For the disk similarity $S(u)=\\epsilon d u$,'),
    ('zero torsion by 08.', 'zero torsion by the [closure theorem](ClosedFrenetCircle.md).')])
doc('DefiniteBoozerDisk',r"""At rank two, flux through a meridian gives a radial variable on a smooth
disk. In the resulting coordinates, the symmetry acts by translation in
longitude and the strength depends only on the two disk coordinates.""")
doc('RadialTransport',r"""Two changes of angle origins fix a cubic strength coefficient and the
mean of the radial coefficient. The difference between the remaining
coefficient and a particular solution satisfies a homogeneous transport
equation. Its Fourier modes obey a common selection rule.""",[
    ('Use the negative-sign example of 17 with flux translations.', 'Use the [negative-sign example](DefiniteBoozerDisk.md#witnesses) with flux translations.'),
    ('To test the homogeneous equation separately take','For the homogeneous equation alone take'),
    ('It tests transport alone, without asserting a physical\ndisk realizing that mode.', 'This example concerns transport alone. It makes no claim that a\nphysical disk realizes the mode.')])
doc('PressureRows',r"""The Taylor expansion of a flux disk gives ten necessary equations,
in addition to the Riccati equation. The systems P4, P5 and P6 retain
successively more of these equations. P6 reaches physical order five.
The last section gives the effect of introducing each new transported
mode in the step where it first appears.""",[
    ('transport conclusions of 18.', 'conclusions of the [transport theorem](RadialTransport.md#the-centered-difference).'),
    ("""This tests
the inputs to the increment identities. No assertion of P6 for that
test is made.""","""These
data illustrate the increment identities without requiring P6.""")])
doc('DefiniteCircle',r"""In rank two the necessary pressure equations imply rigidity on an
arclength interval. Only the last step uses spatial closure to turn
constant curvature and torsion into a circle.""",[
    ('Use the same six pairs supplied by 19 for the', 'Use the same six pairs from that construction for the'),
    ('Thus Π holds, even across a turn.',r'Thus the local test condition $\Pi$ holds, even across a turn.'),
    ("""Use the unperturbed force-free [control of X165](../../swarm/X165/rough.md#construction)
with $C=1$, doubled lengths and quadrupled field strength, allowing
reflection in the equatorial plane. In cylindrical coordinates put""",
    """The following force-free examples use doubled lengths and quadrupled
field strength, with either choice of reflection in the equatorial
plane. In cylindrical coordinates put""")])
doc('ParticularAlgebraicity',r"""Even a finite Fourier residual in one of the higher equations is enough
to force algebraic dependence on curvature. For smooth data the result
first selects an analytic subinterval. This is the starting point for
the [analysis of places](ParticularPlaces.md).""",[
    ('Use [finite equations]','Use the [finite pressure equations]'),
    ('In\n[disk]', 'On the\n[normalized disk]'),
    ('mean equations of 19,', 'mean equations in the reconstruction,'),
    ('Here $p_d,Y$ are the $p,T$ of X151 and X153. The lower state is', 'The lower state is'),
    ('of [centered homogeneous difference]', 'of the [centered homogeneous difference]'),
    ('by\n[increments]', 'by the\n[increment formulas]'),
    ("""Both tests use moving analytic data on the whole line and satisfy P4.

1. The [particular zero-slope examples](../../swarm/X164/controls.md#exact-root-count-and-lifting)
   give particular degrees through three,""",
    """Both examples use moving analytic data on the whole line and satisfy P4.

1. The [zero-slope solutions](ParticularConics.md#witnesses) have
   particular degrees through three,"""),
    ("""2. [X158 S](../../swarm/X158/sharpness.md) and its
   [review](../../swarm/X158/REVIEW.md#c-and-s--accepted) give P5""", """2. The [cubic example](CubicFirstConic.md#witnesses) satisfies P5"""),
    ('This example tests the distinction between the two\n   residuals.', r'The full residual $C_{43}$ nevertheless vanishes.')])
doc('ParticularPlaces',r"""At zeros and poles of the curvature germ the differential equations
restrict the leading coefficients of the lower state. Comparing all
places of one function field, with the same real profile coefficients,
excludes four of the five local possibilities at a pole.""",[
    ('Use [notation and arclength data]', 'Use the [notation and arclength data]'),
    ("""In [X87's units](../../swarm/X87/zeros.md#coordinates-and-leading-coefficients)
the corresponding derivative is $D/n$, the tilt and logarithmic rate""",
    """If the independent variable is rescaled from $l$ to $nl$, the
corresponding derivative is $D/n$, the tilt and logarithmic rate"""),
    ('The necessary local\nalternatives of H are as follows.', 'There are five possible local behaviors.'),
    ('in [strength convention]', 'in the [strength convention]'),
    ("""The [half-speed P5 example](../../swarm/X31/fourth_complete_theorem.md)
checked in [X151 §5](../../swarm/X151/REVIEW.md#L47) gives moving""", """The [half-speed P5 example](ParticularConics.md#witnesses) gives moving"""),
    (" See [X87's controls](../../swarm/X87/exporter.md#algebraic-controls-at-individual-places).",''),
    ("""Take the local example in
[X151 B](../../swarm/X151/constant_T.md#L166) and
[review §8](../../swarm/X151/REVIEW.md#L84).
There $Y=t""", """In this local example $Y=t""")])
doc('ParticularConics',r"""For moving curvature with no transported modes through degree three,
P5 allows just two frequencies. The conic description extends through
turning points, with the same constants on both sides.""",[
    (r'In 19 the letter $\omega$ denotes a function of flux.',r'In [the disk equations](PressureRows.md) the letter $\omega$ denotes a function of flux.'),
    (""" Use the particular solutions of
  [X164, exact root count](../../swarm/X164/controls.md#exact-root-count-and-lifting)
  with reflection as in [X151 P](../../swarm/X151/level5.md#L216).""",''),
    ('as in\n  [example]', 'as in\n  the [half-speed example]')])
doc('PressureP5Rigidity',r"""The equations through physical order four still allow moving curvature.
Three quantities from the next order suffice to rule it out. Only
subintervals with one of two specified conic geometries need to be tested.""",[
    ('to the centered particular radial coefficient of 19, where','to the [centered particular radial coefficient](PressureRows.md#the-data-and-source-polynomials), where'),
    ('Use [mean equations and full reconstruction]', 'Use the [mean equations and full reconstruction]'),
    ('The particular [X87 helix](../../swarm/X87/helix.txt)', 'The [particular helix](../QS/Proofs/QuarticExampleHelix.lean)'),
    ("""tested subinterval. See [the derivation](../../swarm/X87/controls.py)
and use the gauge $B_{03}=0$.""","""tested subinterval. The gauge here is $B_{03}=0$."""),
    ("""Use either quadratic solution of
[X164's zero-slope test](../../swarm/X164/controls.md#exact-root-count-and-lifting).
There $K=""", """In the [quadratic example](../QS/Proofs/PressureP5Rigidity_witness.lean),
$K=""")])
doc('ConicFifthSlots',r"""A conic relation reduces each of three fifth-order rows to two
polynomials in $K$. Particular linear combinations of their coefficients
are independent of the highest inputs. These are the tests $H,L,B$ used
in [interval rigidity](PressureP5Rigidity.md).""",[
    ('## Representation and tests (D3)','## Representation and tests'),
    ('defined by\n[full reconstruction]', 'defined by the\n[full reconstruction]'),
    ("""Use the [three raw polynomials](../QS/Defs/ConicFifthValues.lean) of
[X313's evaluation](../../swarm/X313/evaluation.md#a-finite-adjoint),
before any lower equations are used to eliminate coefficients.
In its notation take $V_1=""",
    """The [three polynomials](../QS/Defs/ConicFifthValues.lean) are specified
before using any lower equations to eliminate coefficients.
For their evaluation take $V_1="""),
    ('Use [PressureRows]', 'Use the [pressure recurrence]'),
    ("""Compute the four forcing polynomials $T,X,d,f$ of
[the evaluation](../../swarm/X313/evaluation.md#why-a-physical-disk-passes).
Apply the stated finite linear functionals, including the factor $1/6$.
Equivalently use [the coefficient algorithm](../../swarm/X313/projection.py)
with the uneliminated parameters. The resulting polynomials have rational""",
    """The [linear fifth step](../QS/Proofs/FifthLinear.lean)
separates the unknown displacement from the four forcing terms.
[Transposing the response](../QS/Proofs/FifthTransfer.lean) applies the
linear functionals above to the forcing terms, including the factor
$1/6$ in the curl. The resulting polynomials have rational""")])
doc('FullSpeedTest',r"""On a full-speed conic the fifth-order coefficients cannot pass both
tests $H=0$ and $L=0$, even with a free quadratic wave.""")
doc('HalfSpeedTest',r"""On a half-speed conic the single fifth-order test $B=0$ is impossible,
even with a free index-one cubic wave.""",[
    ("""$V=b_C>0$, as in
[X158](../../swarm/X158/sharpness.md#existence-and-uniqueness-at-p5).""",'$V=b_C>0$.'),
    ('Both controls admit', 'Both examples admit')])
doc('ActiveClockField',r"""A nonzero transported mode puts an exponential, called the clock,
in an algebraic extension of the field generated by curvature and its
derivatives. This statement concerns formal Taylor series at a single
point and includes turns of the curvature.""",[
    ('Use [equations]', 'Use the [pressure equations]'),
    ("Use 19's selection\nrule.",'Use the [selection rule](RadialTransport.md#the-centered-difference).'),
    ('of the indicated rows of 19 to vanish','of the indicated pressure rows to vanish'),
    ('Use the [X164 control](../../swarm/X164/controls.md#the-two-tests-on-one-conic)\nwith $A=2$', 'Take $A=2$'),
    ('This example tests the finite field\nalternative at the first level of the theorem.', 'This realizes the finite extension\nat the first level of the theorem.')])
doc('IndependentClockDimension',r"""If an early transported pair is active, the pressure equations already
restrict the transcendence degree of the field of Taylor series. In the
independent case only two dimensions remain for the
[exclusion argument](IndependentClockExclusion.md).""",[
    ('## Data for 27 and 28','## Data and clocks'),
    ('Keep all six slots of 19','Keep all six [transport slots](ActiveClockField.md#real-taylor-data)'),
    ("Use 19's selection rule.","Use the same selection rule."),
    ("""  Take [X165's family](../../swarm/X165/examples.md#the-family)
  at $A^2=112/85$.""","""  The [first example](../QS/Proofs/IndependentClockDimension_witness.lean)
  uses $A^2=112/85$."""),
    ('This second test imposes no reconstructed row.', 'This second example imposes no reconstructed row.')])
doc('IndependentClockExclusion',r"""Four of the pressure rows force algebraic dependence between curvature
and the clock as soon as the first or second degree carries a nonzero
transported pair. This leaves the [dependent case](EarlyPairConic.md).""",[
    ("""Use the
  [X165 specialization](../../swarm/X165/examples.md#how-far-the-four-rows-go)
  at""", 'Use the [first example](../QS/Proofs/IndependentClockExclusion_witness.lean)\n  at'),
    ("""(PressureP5Rigidity.md#active-quadratic) from
  [X164](../../swarm/X164/controls.md#the-two-tests-on-one-conic).""", '(PressureP5Rigidity.md#active-quadratic).'),
    ('tests Riccati and simultaneous transport','satisfies Riccati and simultaneous transport')])
doc('EarlyPairConic',r"""When curvature is algebraic over the clock, any activity in the first
two degrees must be quadratic. The remaining relations constrain
curvature, tilt and torsion even at a turning point.""",[
    ('Use [real Taylor data]', 'Use the [real Taylor data]')])
doc('ConicCubicFrequency',r"""A frequency comparison in one equation rules out cubic modes whose
oscillations are incompatible with those of the conic.""",[
    ('[type $4/3$ control]', '[type $4/3$ example]')])
doc('CubicPairConic',r"""On an analytic subinterval, algebraicity of the lower state restricts
the first active cubic to one of two waves. The
[type $4/3$ exclusion](ThirdSpeedExclusion.md) then rules out one of them.""",[
    ('of [analytic subinterval]', 'of the [analytic subinterval]'),
    ('in [lower state]', 'in the [lower state]'),
    ("""The [exact check](../../swarm/X325/frequency_witness.txt) also gives
a nonzero constant even coefficient of $C_{42}$, so this is short of P5.""",
    """The constant even coefficient of $C_{42}$ is nonzero, so these data
do not satisfy P5.""")])
doc('ThirdSpeedExclusion',r"""Of the two possible frequencies for a first cubic, the type $4/3$
frequency is incompatible with P5. The definitions below also specify
the full-speed and half-speed cases used in the fifth-order tests.""",[
    ('## Conics and lower waves (D1 and D2)', '## Conics and lower waves'),
    ('this is precisely\n[conic]','this is precisely\nthe [particular conic geometry]'),
    ("""The [exact substitution](../../swarm/X325/third_witness.txt) in
[X158's reconstruction](../../swarm/X158/conic.py) gives""", """Substitution in the [reconstruction](PressureRows.md#reconstruction-and-equations)
gives"""),
    ('conic of\n[cubic example]', 'conic of\nthe [cubic example]')])
doc('CubicFirstConic',r"""For smooth data with no first or second degree transport, an active
cubic forces a half-speed conic on some open subinterval. This is enough
to apply a test that holds on every such subinterval.""",[
    ("""* [X158 S](../../swarm/X158/sharpness.md#existence-and-uniqueness-at-p5)
  gives moving analytic P5 data with""", """* The half-speed conic admits moving analytic P5 data with""")])
doc('FormalRotation',r"""The infinitesimal action and a rigid rotation have identical Taylor
coefficients along the axis. The proof gives a slightly stronger result.
[`QS.CoreFormal.without_density`](../QS/Proofs/FormalRotation.lean)
obtains both conclusions without the density assumption below.""")
doc('BinormalTraceRotation',r"""A nonzero binormal entry of the Hessian at just one point lets the
proof pass from equality of spatial derivatives along the circle to
equality of generators in a whole neighbourhood.""",[
    ('The varying-pressure example of 41', 'The [varying-pressure example](AngularRigidity.md#witnesses)')])
doc('BinormalKernelRotation',r"""If the binormal spans the kernel on the normal plane, the
[nonzero entry argument](BinormalTraceRotation.md) does not apply.
The rank-one conclusion here allows an arbitrarily flat minimum in
the remaining direction.""")
doc('ZeroHessianRotation',r"""Even with no quadratic part of the primitive, agreement with rotation
to all orders on the circular axis implies actual agreement nearby.
The statement includes locally constant primitives.""",[
    ('[the example](ZeroHessianCircle.md#witnesses) on the solid and\n  label of [AngularRigidity]',
    '[the constant primitive](ZeroHessianCircle.md#witnesses) on the solid and\n  label of the [resonant filling]')])
doc('CircleRotation',r"""Once the centre and plane of the magnetic axis are known, one rotation
generator agrees with the symmetry field on a full tube of flux surfaces.
This is the starting interval for [propagation](PropagateRotation.md).""")
doc('MagneticTimeAnalytic',r"""Smooth equilibrium fields have analytic trajectories in magnetic time.
The spatial derivative of the flow is analytic in that same time variable.
The field itself need only be smooth in space.""")
doc('ResonantAzimuthal',r"""On an interval of zero phase speed, the magnetic field is parallel to
the symmetry field. Both fields then have an explicit description in
terms of one oriented rotation line.""",[
    ('This tests resonance\non a whole open interval with negative pairing and strength varying on\nevery torus.',
     'The whole open interval is resonant, with negative pairing and strength\nvarying on every torus.')])
doc('NonzeroPairingJoin',r"""Agreement with a rotation on one side of a torus propagates across it
if the pairing is nonzero there. Phase speed may vanish.""",[
    ('[angular regular band and action as]', '[angular regular band and action]'),
    ('Both tests work', 'Both examples work'),
    ('For the [witness]', 'For the [reversed resonant action]'),
    ('the varying-pressure field of 41', 'the varying-pressure field')])
doc('ZeroPairingJoin',r"""At zero pairing, agreement to every order on the torus suffices.
The conclusion holds on a full collar on both sides, even if the
pairing has a zero of infinite order.""")
doc('PropagateRotation',r"""Continuation across tori with [nonzero pairing](NonzeroPairingJoin.md)
and [zero pairing](ZeroPairingJoin.md) extends a single rotation from
any open interval to the whole angular band.""")
doc('FillingBand',r"""The chart equations upgrade the given $C^1$ angles to smooth angles on
each surface. They also force the current to be tangent, so force
balance makes the pressure constant on that surface.""")
doc('InnerVariation',r"""The strength varies on all sufficiently small enclosing surfaces.
The proof uses the field and the label before making any choice of
angles.""",[
    ('including leafwise pressure,', 'including constant pressure on each surface,')])
doc('InnerFilling',r"""Restricting to the levels below a cutoff gives an open solid torus
with the same axis. If strength varies on these levels, this is the
domain on which [angular rigidity](AngularRigidity.md) applies.""",[
    ('the remaining requirements of 41.', 'the remaining requirements of an angular filling.')])
doc('QuasisymmetricMarking',r"""A fixed spatial rotation supplies a preferred meridian and longitude.
The phase is determined up to sign on surfaces of varying strength.
The same marking remains available on isodynamic surfaces.""",[
    ('This tests that a single rotation is compatible with a varying multiplier.',
     'Thus a single rotation is compatible with a varying multiplier.')])
doc('IsodynamicContinuation',r"""A rotation symmetry on an open interval persists through the entire
connected band. Unlike [propagation on an angular band](PropagateRotation.md),
this statement allows isodynamic surfaces, including intervals of them.""")
doc('FamilyTranslation',r"""Any primitive integer direction in one smooth family of joint charts
defines a free circle action. Its generator $Z$ is useful even when
translation changes the field strength.""",[
    ('Use [resonant band]', 'Use the [resonant band]')])
doc('RotationIsTranslation',r"""In a smooth joint family, a spatial rotation preserving the field and
each flux surface has a single primitive integer direction on the band.""")
doc('SymmetryOfMatch',r"""The pointwise equality of a translation generator and a rotation
generator gives the finite symmetry statements for every angle.""")
doc('TranslationDefect',r"""Two scalar functions of zero orbit mean describe the failure of a
translation to preserve the field and the magnetic one-form. These
identities also apply where the translation speed vanishes.""",[
    (r"""The coefficient $\lambda$ is relative to $ds$. With the speed $w$
of [FamilyTranslation](FamilyTranslation.md#theorem) it equals $-w h_a$ where
X186 uses $d\Psi=w\,ds$ and $w\ne0$.""",
    r"""The coefficient $\lambda$ is relative to $ds$. Where the
[speed](FamilyTranslation.md#theorem) $w$ is nonzero and
$d\Psi=w(s)\,ds$, the coefficient relative to $d\Psi$ is
$\lambda/w(s)=-h_a$ in the [flat frontier estimates](FlatFrontierEstimates.md).""")])
doc('IsodynamicContinuation_of',r"""This implication isolates the local ingredients of continuation.
A possible endpoint of the interval of symmetry must fall into one of
the three cases listed last below.""",[
    ("""The seven premises are the companion theorems themselves. In addition
to their conjunction, take the [resonant example]""",
    """The [proof of the witness](../QS/Proofs/IsodynamicContinuation_of_witness.lean)
supplies all seven premises together with the [resonant example]""")])
doc('VaryingFrontier',r"""At a possible endpoint of the interval of rotation symmetry, first
ask whether the squared strength varies on that surface. The notation
also applies to the [finite-order](FiniteOrderFrontier.md) and
[flat](FlatFrontier.md) cases.""",[
    ('## Common setting for B4.3 through B4.5','## Common setting')])
doc('FiniteOrderCommonLine',r"""When the first nonconstant transverse derivative has finite order,
the same angle direction preserves strength on both sides of the
joining surface.""",[
    ('Assume [hypotheses]', 'Assume the [finite-order hypotheses]')])
doc('FiniteOrderFrontier',r"""An isodynamic torus can have an angle-dependent derivative of strength
in the transverse direction. If this happens at any finite order, the
given rotation continues across the torus.""")
doc('FiniteOrderFrontier_of',r"""A [common translation direction](FiniteOrderCommonLine.md) reduces
finite-order continuation to two local theorems according to the
value of the pairing on the joining surface.""",[
    ('The three premises are the three companion theorems themselves. In\naddition, the [collar]',
    'The example supplies all three premises. The [vacuum collar]')],
    title='Finite-order continuation from a common direction and two joining theorems')
doc('FlatFrontier',r"""Strength can be constant in the angles to every transverse order.
The proof of continuation covers this case without assuming analyticity
across the flux surfaces.""",[
    ("""[rotational isodynamic collar](../../knowledge/graph/0eb11dc3.md)
near a regular torus, with the flux shifted to vanish there. See
[M186's shell check](../../swarm/M186/review/shell.md). Restrict to a
small interval where the pairing stays nonzero. The level coframe of
[X186 §1](../../swarm/X186/proof.md) gives joint angles and the rotation
acts by a primitive translation.""",
    """[rotational isodynamic collar](../QS/Proofs/UnitShell.lean)
near a regular torus, with the flux shifted to vanish there. Restrict
to a small interval where the pairing stays nonzero. The two
[one-forms](JointBoozerAtlas.md#setting) give joint angles in which
the rotation acts by a primitive translation.""")])
doc('FlatFrontierEstimates',r"""Measure the departure from rotation by the maximum of $|Z-R|$ on a
thin strip next to the join. The estimates below describe which
operations preserve bounds in powers of that maximum.""",[
    ('Use [speed]', 'Use the [translation speed]'),
    ('of $ds$ in the Lie derivative of the magnetic form,\n[as](TranslationDefect.md), and put', 'of $ds$ in the [Lie derivative of the magnetic form](TranslationDefect.md)\nand put')])
doc('IsodynamicZeroPairingJoin',r"""At an isolated isodynamic surface of zero pairing, equality to all
orders with a rotation extends to nearby surfaces on both sides.
The same setting is used in the [nonzero pairing case](IsodynamicNonzeroPairingJoin.md).""")
doc('IsodynamicNonzeroPairingJoin',r"""With nonzero pairing, the first angle-dependent derivative of the
squared strength supplies the finite-order hypothesis. Flatness of
the generator difference on the surface gives agreement on a collar.""")
doc('IsodynamicJoinGeometry',r"""If the squared strength and its first transverse derivative are flux
functions at the join, the meridian has two turning points. Its shape
and the nonvanishing quantities below constrain the possible joins.""")
doc('IsodynamicJoinShear',r"""When the squared strength is angle-independent to second transverse
order at the join, the magnetic direction in joint angles has nonzero
shear there.""")
doc('IsodynamicJoinInputs',r"""An average under the reference rotation gives a field and flux function
to compare with the original ones. The comparison uses the same
geometry and estimates for either value of the pairing, zero or nonzero.""")
doc('IsodynamicJoinTests',r"""Four scalar functions control the high azimuthal modes. At each point
on the join, some finite derivative of each function is nonzero. The
directions of differentiation can vary from one test to another.""")
doc('IsodynamicJoinFixedModes',r"""For a fixed nonzero azimuthal frequency, the five quantities below
satisfy a bound on either side of the join. The dependence of the
constants on the frequency is important.""")
assert set(raw)==done, sorted(set(raw)-done)
