"""Route 1: pages per statement from the written proofs.

Row = (step, group, number, statement, [ (source, first line, last line, net) ], class, direct pages, note).
net   = share of that text which the present argument needs (status notes, replay
        commands, comparisons and unused alternatives are left out).
class = expansion factor of the source to a complete article text (low, central, high):
        T terse lane text; M written with most steps; A close to article style; D step by step.
direct = pages with no usable written text, estimated from the statement and its Lean proof
        (varied by 0.7 and 1.6).
Statement texts are added for every row: 0.45 of the companion's typeset length
(its sources and witnesses are left out)."""
import sys, collections
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import measure as m
CL = {'T': (1.6, 2.1, 2.8), 'M': (1.3, 1.7, 2.3), 'A': (1.0, 1.3, 1.7), 'D': (0.8, 1.05, 1.4)}
G = 'X162/geometry'; ST = 'rounds/R22/strategy/strategy.tex'; Q5 = 'rounds/R22/strategy/REVIEW.md'
N = None
ROWS = [
# Step 1 --------------------------------------------------------------
(1, 'Inner solid, angles, action, rank split', '-', 'common definitions, MHD identities, orientation', [], 'T', 4, 'shared by all steps'),
(1, 'Inner solid, angles, action, rank split', 'B1', 'FillingBand', [], 'T', 1.5, 'M274 review 4, 6, 7'),
(1, 'Inner solid, angles, action, rank split', 'B2', 'InnerVariation', [('X186/proof', 15, 18, 1)], 'T', 0, ''),
(1, 'Inner solid, angles, action, rank split', 'B3', 'InnerFilling', [], 'T', 1, 'restriction'),
(1, 'Inner solid, angles, action, rank split', '01', 'JointBoozerAtlas', [(G, 5, 27, .55)], 'T', 0, ''),
(1, 'Inner solid, angles, action, rank split', '02', 'RegularAngularAction', [(G, 28, 34, 1)], 'T', 0, ''),
(1, 'Inner solid, angles, action, rank split', '03', 'AngularDefect', [(G, 35, 51, 1), (G, 78, 94, .7)], 'T', 0, ''),
(1, 'Inner solid, angles, action, rank split', '04', 'AxialStrength', [(G, 52, 65, .9)], 'T', 0, ''),
(1, 'Inner solid, angles, action, rank split', '05', 'CoreActionExtension', [(G, 66, 77, 1)], 'T', 0, 'rewritten, sample A'),
(1, 'Inner solid, angles, action, rank split', '06', 'PrimitiveRanks', [(G, 112, 123, .9), (Q5, 42, 46, .8)], 'T', 0, ''),
(1, 'Inner solid, angles, action, rank split', '07', 'SingularDefectBounds', [(G, 95, 111, 1)], 'T', 0, ''),
(1, 'Inner solid, angles, action, rank split', '08', 'ClosedFrenetCircle', [], 'T', .6, ''),
(1, 'Rank zero', '09', 'ZeroHessianMoments', [('X156/moments', 1, 212, .95)], 'M', 0, ''),
(1, 'Rank zero', '10', 'PeriodicMomentRigidity', [('X156/rigidity', 11, 545, .97)], 'M', 0, ''),
(1, 'Rank zero', '11', 'ZeroHessianCircle', [], 'T', .8, 'assembly'),
(1, 'Rank one', '12', 'RankOneDisk', [('X157/disk', 1, 143, .95)], 'T', .8, ''),
(1, 'Rank one', '13', 'TransverseKernelRigidity', [('X157/transverse', 1, 59, .9), ('X157/algebraic', 1, 400, .7), ('X157/poles', 1, 248, .85), ('X157/bounded', 1, 222, .95), ('X157/fast', 1, 147, .95), ('X157/linear', 1, 109, .95)], 'T', 0, 'shares the charts of 20; X226, X250 shortcuts'),
(1, 'Rank one', '14', 'BinormalMixedRigidity', [('X157/lproject', 1, 270, .75), ('X157/lsurface', 1, 543, .4), ('X157/lcurve', 1, 161, .9)], 'M', 0, 'X201 replaces most of lsurface'),
(1, 'Rank one', '15', 'BinormalSliceRigidity', [('X157/constant', 1, 355, .97)], 'T', 0, 'uses the algebra of 10'),
(1, 'Rank one', '16', 'RankOneCircle', [], 'T', .8, 'assembly'),
(1, 'Rank two: the disk', '17', 'DefiniteBoozerDisk', [(G, 124, 143, .9), ('X162/disk', 5, 20, .8)], 'T', 0, ''),
(1, 'Rank two: the disk', '18', 'RadialTransport', [('X162/disk', 21, 49, 1), ('X162/force_free', 1, 20, .3)], 'T', 0, ''),
(1, 'Rank two: the disk', '19', 'PressureRows', [('X162/disk', 50, 134, .7)], 'T', 3, 'recursion, derivation, the six rows displayed'),
(1, 'Rank two: particular solutions', '20', 'ParticularAlgebraicity', [('X153/theorem', 1, 85, .9), ('X153/directions', 1, 372, .85), ('X153/horizon', 1, 189, .92), ('X153/lifts', 1, 250, .95), ('X153/boundary', 1, 386, .95), ('X153/fast', 1, 184, .95), ('X153/G_algebraic', 1, 370, .95), ('X158/algebraicity', 1, 376, .7)], 'T', 0, 'with a Fourier residual; X250 shortcuts'),
(1, 'Rank two: particular solutions', '21', 'ParticularPlaces', [('X87/zeros', N, N, .8), ('X87/poles', N, N, .8), ('X151/endpoints', 1, 216, .95), ('X151/finite_poles', 1, 104, .95), ('X151/pole_edges', 1, 178, .95), ('X151/zero_places', 1, 213, .95), ('X151/infinity', 1, 143, .95), ('X151/affine', 1, 234, .7), ('X151/spin', 1, 356, .92), ('X151/mixed', 1, 113, .9), ('X151/algebraic_rigidity', 19, 179, .75), ('X151/level5', 34, 184, 1)], 'T', 0, ''),
(1, 'Rank two: particular solutions', '22', 'ParticularConics', [('X151/level5', 1, 33, .8), ('X151/level5', 185, 247, .7)], 'T', 0, ''),
(1, 'Rank two: the new ending', '23K', '(lemma for 29′)', [('X85/constant_curvature', 1, 84, .95)], 'A', 0, 'constant curvature'),
(1, 'Rank two: early and cubic waves', '24', 'ActiveClockField', [('X152/algebraic', 1, 289, .85), ('X152/rates', 1, 164, .9)], 'T', 0, ''),
(1, 'Rank two: early and cubic waves', '25E, 25C', 'EarlyPairConic, CubicPairConic', [('X152/spin', 1, 310, .95), ('X152/vanish', 1, 154, .95), ('X152/poles', 1, 193, .95), ('X152/global', 1, 266, .9), ('X152/sinusoid', 1, 135, .95), ('X152/mixed', 1, 195, .95), ('X152/firstplaces', 1, 305, .95), ('X152/ordinaryfirst', 1, 177, .95), ('X152/branch', 1, 153, .95), ('X152/exception', 1, 207, .95), ('X152/regular', 1, 193, .95), ('X152/fourier', 27, 49, 1), ('X152/fourier', 143, 193, 1)], 'T', 4, 'direct: three bounded ends, compactness, conic on the interval'),
(1, 'Rank two: early and cubic waves', '25F', 'ConicCubicFrequency', [], 'T', 1.2, ''),
(1, 'Rank two: early and cubic waves', '26C', 'ThirdSpeedExclusion', [('X158/conics', 1, 115, .7)], 'T', 0, ''),
(1, 'Rank two: early and cubic waves', '26′', 'CubicFirstConic', [('X158/theorem', 66, 162, .9)], 'T', 0, ''),
(1, 'Rank two: early and cubic waves', '27', 'IndependentClockDimension', [('X165/norm', 1, 126, .95), ('X165/norm', 135, 152, 1)], 'T', 0, ''),
(1, 'Rank two: early and cubic waves', '28', 'IndependentClockExclusion', [('X161/theorem', 1, 70, .8), ('X161/rows', 1, 52, 1), ('X161/slopes', 1, 174, .95), ('X161/growing', 1, 148, .95), ('X161/slow', 1, 152, .95), ('X161/matrix', 1, 142, 1), ('X165/high_spin', 1, 78, .92), ('X165/projection', 1, 107, .95), ('X165/second', 1, 98, .85), ('X165/endpoint', 1, 48, .7)], 'T', 0, ''),
(1, 'Rank two: the new ending', '19π', 'ConicFifthSlots', [('X313/evaluation', 7, 81, 1)], 'T', 0, 'compare X324 NL1b'),
(1, 'Rank two: the new ending', '23F, 23H', 'FullSpeedTest, HalfSpeedTest', [('X312/conics', 55, 125, .8), ('X313/certificates', 5, 39, .9)], 'T', 0, ''),
(1, 'Rank two: the new ending', '29′', 'PressureP5Rigidity', [('X313/statements/DefiniteReduction', N, N, .5)], 'T', 1.2, 'case split, Riccati to conic'),
(1, 'Rank two: the new ending', '30', 'DefiniteCircle', [], 'T', 1.2, 'P6 gives Π, units, closure'),
# Step 2 --------------------------------------------------------------
(2, 'Formal rotation', '36', 'FormalRotation', [('X154/circle', 1, 137, .95)], 'T', 0, ''),
(2, 'Rank one and two', '37', 'BinormalTraceRotation', [('X154/continuation', 1, 236, .95)], 'T', 0, 'unique continuation'),
(2, 'Rank one and two', '38', 'BinormalKernelRotation', [('X154/rank_one', 1, 190, .95)], 'T', 0, ''),
(2, 'Rank zero', '39', 'ZeroHessianRotation', [('X168/orbit', 1, 161, .95), ('X168/amplitude', 1, 90, .95), ('X168/rotation', 7, 119, .97), ('X154/cylindrical', 36, 99, .8), ('X154/flat_record', 15, 200, .85), ('X154/flat_frame', 29, 300, .85), ('X154/flat_dispersion', 38, 141, .4), ('X154/flat_modes', 70, 155, .5), ('X154/flat', 71, 118, .9), ('X154/zero_hessian', 15, 163, .7)], 'T', 0, 'X168 route'),
(2, 'Assembly', '40', 'CircleRotation', [(G, 146, 147, 1)], 'T', 1, ''),
# Step 3 --------------------------------------------------------------
(3, 'Propagation on regular tori', '31', 'MagneticTimeAnalytic', [(ST, 622, 646, 1), ('X165/magnetic_time', 1, 49, .3)], 'T', 0, ''),
(3, 'Propagation on regular tori', '32', 'ResonantAzimuthal', [(ST, 648, 728, 1)], 'T', 0, 'tori where u is parallel to B'),
(3, 'Propagation on regular tori', '33', 'NonzeroPairingJoin', [(ST, 553, 620, 1)], 'T', 0, ''),
(3, 'Propagation on regular tori', '34', 'ZeroPairingJoin', [('X155/continuation', 5, 168, .97), ('X155/determinant', 1, 199, .8), ('X155/geometry', 1, 95, .97)], 'T', 0, ''),
(3, 'Propagation on regular tori', '35', 'PropagateRotation', [], 'T', .6, ''),
(3, 'Propagation on regular tori', '41', 'AngularRigidity', [(G, 148, 159, .7)], 'T', 0, 'assembly'),
(3, 'Constant-strength surfaces (B4)', 'B4.1', 'FamilyTranslation, RotationIsTranslation, SymmetryOfMatch, TranslationDefect', [('M280/proofs/B4.1', 1, 217, .95)], 'D', 0, ''),
(3, 'Constant-strength surfaces (B4)', 'B4.2', 'IsodynamicContinuation (_of)', [('M280/proofs/B4.2', N, N, .9)], 'D', 0, ''),
(3, 'Constant-strength surfaces (B4)', 'B4.3', 'VaryingFrontier', [('M280/proofs/B4.3', N, N, .9)], 'D', 0, ''),
(3, 'Constant-strength surfaces (B4)', 'B4.4', 'FiniteOrderFrontier (_of), FiniteOrderCommonLine', [('M280/proofs/B4.4', 104, 160, 1)], 'D', 0, ''),
(3, 'Constant-strength surfaces (B4)', 'B4.4b,c', 'Isodynamic joins, zero and nonzero pairing (6 statements)', [('M181/proof', 5, 85, .95), ('M181/proof', 86, 129, .5), ('M181/proof', 130, 224, .95)], 'M', 1.5, 'reuses the tests of 34 (M287)'),
(3, 'Constant-strength surfaces (B4)', 'B4.5', 'FlatFrontier, FlatFrontierEstimates', [('X186/proof', 34, 110, 1), ('X186/rotation', 1, 129, 1), ('X186/sources', 1, 256, 1)], 'T', 0, 'compare M280 B4.5'),
(3, 'Constant-strength surfaces (B4)', 'B4.5 J', 'IsodynamicJoinGeometry, IsodynamicJoinShear', [('M280/proofs/B4.5_J1', 1, 133, 1), ('M280/proofs/B4.5_shear', 1, 278, .95)], 'D', 0, ''),
(3, 'Further conclusions', '42, B5', 'PreferredHelicity, QuasisymmetricMarking', [], 'T', 3, 'winding, marking'),
(3, 'Further conclusions', 'B6', '(lemma for the last conclusion)', [], 'T', 1.2, 'force-free profile'),
(3, 'Assembly', '-', 'Rigidity', [], 'T', 1.5, ''),
]
def path(s): return s if s.startswith('rounds/') else 'swarm/' + s + '.md'
def run():
    items = {}
    for i, r in enumerate(ROWS):
        for j, (s, a, b, net) in enumerate(r[4]):
            t = m.src((path(s), a, b)); items['r%d-%d' % (i, j)] = t if s.endswith('.tex') else m.md(m.strip_links_with_math(t))
    names = {}
    d = m.ROOT / 'lean-pressure/statements'
    known = {f.stem for f in d.glob('*.md')}
    import re
    for i, r in enumerate(ROWS):
        ns = [x for x in re.findall(r'\w+', r[3]) if x in known]
        if 'IsodynamicContinuation (' in r[3]: ns.append('IsodynamicContinuation_of')
        if 'FiniteOrderFrontier (' in r[3]: ns.append('FiniteOrderFrontier_of')
        if '6 statements' in r[3]: ns += ['IsodynamicZeroPairingJoin', 'IsodynamicNonzeroPairingJoin', 'IsodynamicJoinTests', 'IsodynamicJoinFixedModes', 'IsodynamicJoinInputs']
        names[i] = ns
        for n in ns: items['s' + n.replace('_', '+')] = m.md(m.strip_links_with_math((d / (n + '.md')).read_text()))
    pre = m.PRE.replace(r'\begin{document}', '\\def\\test#1{\\textit{#1} }\\def\\lead#1{\\textbf{#1} }\\def\\D{\\mathrm d}\\def\\Lie{\\mathcal L}\\def\\B{\\mathbf B}\\def\\J{\\mathbf J}\\def\\ii{i}\\def\\Hess{\\operatorname{Hess}}\\def\\file#1{#1}\\def\\id#1{#1}\\def\\divg{\\operatorname{div}}\\def\\eqref#1{(1)}\\def\\ref#1{1}\\def\\cite#1{[1]}\\def\\label#1{}\n\\begin{document}')
    pg = m.typeset(items, 'est', raw=True, pre=pre)
    out = []
    for i, r in enumerate(ROWS):
        raw = sum(pg['r%d-%d' % (i, j)] for j in range(len(r[4])))
        net = sum(pg['r%d-%d' % (i, j)] * s[3] for j, s in enumerate(r[4]))
        stat = .45 * sum(pg['s' + n.replace('_', '+')] for n in names[i])
        lo, c, hi = CL[r[5]]
        out.append((r, raw, net, stat, net * lo + r[6] * .7 + stat * .8, net * c + r[6] + stat, net * hi + r[6] * 1.6 + stat * 1.2, names[i]))
    return out, pg['_errors']
OLD = [  # texts used only by the retired statements 23 (moving part), 25 (level six), 26, 29 and by the level-six part of 19
 ('X151/ellipses', 1, 108, .9), ('X151/quartic', 1, 135, .85), ('X152/poles', 194, 259, .95), ('X152/fourier', 50, 142, .9), ('X152/fourier', 194, 229, .9), ('X152/global', 189, 266, .3), ('X162/disk', 105, 134, .7), ('X152/cubic', 382, 416, .8)]
NEW = ['19π', '23F, 23H', '26C', '25F']
if __name__ == '__main__':
    out, err = run()
    tot = collections.defaultdict(lambda: [0] * 6); grp = collections.OrderedDict()
    for r, raw, net, stat, lo, c, hi, ns in out:
        print('%d %-8s %-58s raw %5.1f net %5.1f %s direct %3.1f stat %3.1f -> %5.1f (%.0f-%.0f)' % (r[0], r[2], r[3][:58], raw, net, r[5], r[6], stat, c, lo, hi))
        for t in (tot[r[0]], grp.setdefault((r[0], r[1]), [0] * 6)):
            for q, x in enumerate((raw, net, stat, lo, c, hi)): t[q] += x
    print()
    for k, t in grp.items(): print('step %d  %-42s raw %5.1f net %5.1f stat %4.1f  pages %5.0f (%.0f-%.0f)' % (k + (t[0], t[1], t[2], t[4], t[3], t[5])))
    for k, t in tot.items(): print('STEP %d raw %.0f net %.0f stat %.0f  pages %.0f (%.0f-%.0f)' % (k, t[0], t[1], t[2], t[4], t[3], t[5]))
    print('TOTAL %.0f (%.0f-%.0f)' % tuple(sum(t[q] for t in tot.values()) for q in (4, 3, 5)), 'latex errors', err)
    pg = m.typeset({'o%d' % i: m.md(m.strip_links_with_math(m.src((path(a), b, c)))) for i, (a, b, c, d) in enumerate(OLD)}, 'old', raw=True)
    o = sum(pg['o%d' % i] * x[3] for i, x in enumerate(OLD)) * CL['T'][1]
    n = sum(c for r, raw, net, stat, lo, c, hi, ns in out if r[2] in NEW)
    print('ending: retired text %.0f pages (and about 3 for the statements and assembly of 23, 25, 26, 29); new 19π, 23F, 23H, 26C, 25F %.0f pages, and about 3 for the third bounded end and the case split of 29′' % (o, n))
