"""M273 module table and cost aggregates for lean-pressure.

Joins, per module of lean-pressure (QS.lean and QS/**.lean at the checkout):
- imports (the module graph), source size, directory;
- every recorded module time in the committed pressure logs (Lake "Built/Compiled/Replayed X (t)" lines in
  rounds/R24/cluster_out and rounds/pressure-verification/cluster_out) and the register texts, each with its file;
- the companion proofs whose import closure contains it (users) and its home: the lowest such companions;
- its calculation family (CALCULATIONS.md sections, by module-name rules below);
- the uniform cluster measurement, if present (scratch/M273/<request>/modules/*.json from measure.py).
Writes swarm/M273/modules.tsv and prints the aggregates used in cost_map.md.
Usage: python swarm/M273/build_table.py [--measured DIR ...]
"""
import collections, glob, json, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
LP = os.path.join(ROOT, 'lean-pressure')
OUT = os.path.join(ROOT, 'swarm', 'M273')

# --- modules and imports -------------------------------------------------------------------------------------
mods = {'QS': os.path.join(LP, 'QS.lean')}
for dp, _, fs in os.walk(os.path.join(LP, 'QS')):
    for f in fs:
        if f.endswith('.lean'):
            p = os.path.join(dp, f)
            mods[os.path.relpath(p, LP)[:-5].replace('/', '.')] = p
imp_re = re.compile(r'^\s*(?:public\s+)?(?:meta\s+)?import\s+(?:all\s+)?([\w.]+)', re.M)
deps, size = {}, {}
for m, p in mods.items():
    src = open(p, encoding='utf-8', errors='replace').read()
    size[m] = len(src.encode())
    deps[m] = sorted({d for d in imp_re.findall(src) if d in mods})
rdeps = collections.defaultdict(set)
for m, ds in deps.items():
    for d in ds:
        rdeps[d].add(m)


def closure(roots):
    seen, st = set(), list(roots)
    while st:
        x = st.pop()
        if x not in seen:
            seen.add(x)
            st.extend(deps[x])
    return seen


# --- recorded times with provenance --------------------------------------------------------------------------
t_re = re.compile(r'(?:Built|Compiled|Replayed) (QS\.[\w.]+) \((\d+(?:\.\d+)?)(ms|s)\)')
rec = collections.defaultdict(list)          # module -> [(seconds, file, kind)]
for base in ['rounds/R24/cluster_out', 'rounds/pressure-verification/cluster_out']:
    for p in sorted(glob.glob(os.path.join(ROOT, base, '**', '*'), recursive=True)):
        if not os.path.isfile(p) or 'ORCH_comparator' in p:
            continue
        txt = open(p, encoding='utf-8', errors='replace').read()
        for m, v, u in t_re.findall(txt):
            rec[m].append((float(v) / (1000 if u == 'ms' else 1), os.path.relpath(p, ROOT), 'lake log'))
# Times stated in register text with a short name (brief/register_extra.py; X261/combined 12-19 01:29 and
# pressure-verification JOBS rows): one build each, the module alone at the end of a targeted build.
REG = {'QS.Data.TransverseInvPoleLimits': 855, 'QS.Data.TransverseInvOrigin': 2709,
       'QS.Data.TransverseInvWeights': 5068, 'QS.Data.TransverseInvIsotropic': 8497,
       'QS.Data.TransverseInvSignedForms': 13963, 'QS.Data.TransverseInvScaledRows': 10058,
       'QS.Data.TransverseEndForceN': 4778, 'QS.Data.TransverseEndSlowQuartic': 3420,
       'QS.Data.TransverseInvPole': 13182, 'QS.Proofs.PlaceMixtureJCheck': 11146,
       'QS.Lib.HorizonSectionCheck': 1266, 'QS.Data.TransverseAlgTaylorRows': 203}
for m, s in REG.items():
    rec[m].append((float(s), 'rounds/R24/JOBS.md or rounds/pressure-verification/JOBS.md', 'register text'))
# Dedicated module timings and process peaks stated in register prose (register_times.py lists the rows): module ->
# (elapsed s, CPU s or None, process peak GiB or None, job, note). Latest passing version found in the register;
# the current file may differ from the version timed.
REGP = {
    'QS.Lib.ClockDiskInputFiveShape': (21591, 21436, 364, 33394723, 'X257/fiveSteps; steps sequential'),
    'QS.Lib.ClockDiskInputFiveCompare': (7808, 7711, 673, 33394723,
                                         'X257/fiveSteps; X270/joint 33458156: 7302 s, 673 GiB'),
    'QS.Proofs.ClockProfileIdentity': (10621, 8821, 380, 33440778, 'X273/integrated'),
    'QS.Data.ClockHarmonicMatchedLast': (12373, 12179, 540, 33459018,
                                         'X245/harmonic; 7407 s of it system time'),
    'QS.Proofs.AlgStarDirect': (2927, 2915, 338, 33419023, 'X271/grouped (combined test kept)'),
    'QS.Proofs.CubicExampleRows': (29085, 28943, 47, 33436240, 'X299/witnesses; witness of 20/26'),
    'QS.Data.QuarticRigidityFullFifth': (2602, 2468, 239, 33459110, 'X254/endpoints'),
    'QS.Proofs.QuarticRigidityHalfLast': (4837, 4857, 92, 33459110, 'X254/endpoints'),
    'QS.Proofs.PlaceMixtureJCheck': (11146, 11076, 153, 33424971, 'X308/balanced; build 11175 s wall'),
    'QS.Lib.ClockOrdinaryPoleDivergentCheck': (8417, 8334, 130, 33547453, 'X310/clock; build CPU incl. deps'),
    'QS.Lib.HorizonSectionCheck': (1266, 2411, 111, 33547450, 'X310/section; CPU and peak of the whole build'),
    'QS.Proofs.TransverseCenterRightDirect': (198, None, 6, 33419885, 'X272/grouped, shared reads kept'),
    'QS.Proofs.AlgIsotropicCheck': (38, None, 3, 33424912, 'X309/reads; 7976 s and 693 GiB before X309'),
    'QS.Data.TransverseInvRawNormal': (45354, None, 87.7, 33398643,
                                       'X261/normal, 8 cores; peak is the batch peak 91986872 KiB of the chain build'),
}
rec_peak = {}
for m, (s, cpu, pk, jid, note) in REGP.items():
    rec[m].append((float(s), 'register job %d (%s)' % (jid, note), 'register text'))
    rec_peak[m] = (pk, cpu, jid)

# --- companions ----------------------------------------------------------------------------------------------
names = sorted(os.path.basename(p)[:-5] for p in glob.glob(os.path.join(LP, 'QS/Statements/*.lean')))
comp = [n for n in names if '_witness' not in n]
NUM = {'JointBoozerAtlas': 1, 'RegularAngularAction': 2, 'AngularDefect': 3, 'AxialStrength': 4,
       'CoreActionExtension': 5, 'PrimitiveRanks': 6, 'SingularDefectBounds': 7, 'ClosedFrenetCircle': 8,
       'ZeroHessianMoments': 9, 'PeriodicMomentRigidity': 10, 'ZeroHessianCircle': 11, 'RankOneDisk': 12,
       'TransverseKernelRigidity': 13, 'BinormalMixedRigidity': 14, 'BinormalSliceRigidity': 15,
       'RankOneCircle': 16, 'DefiniteBoozerDisk': 17, 'RadialTransport': 18, 'PressureRows': 19,
       'ParticularAlgebraicity': 20, 'ParticularPlaces': 21, 'ParticularConics': 22, 'QuarticRigidity': 23,
       'ActiveClockField': 24, 'ClockCurveExclusion': 25, 'CubicFirstExclusion': 26,
       'IndependentClockDimension': 27, 'IndependentClockExclusion': 28, 'PressureP6Rigidity': 29,
       'DefiniteCircle': 30, 'MagneticTimeAnalytic': 31, 'ResonantAzimuthal': 32, 'NonzeroPairingJoin': 33,
       'ZeroPairingJoin': 34, 'PropagateRotation': 35, 'FormalRotation': 36, 'BinormalTraceRotation': 37,
       'BinormalKernelRotation': 38, 'ZeroHessianRotation': 39, 'CircleRotation': 40, 'AngularRigidity': 41,
       'PreferredHelicity': 42, 'ForceFreeProfile': 43, 'PressureRigidity': 44,
       'Rigidity': 45}  # 45: QS.Rigidity (M274, frozen 19 Dec; its proof is still `sorry`)
cl = {n: closure(['QS.Proofs.' + n]) for n in comp}
wit = [n for n in names if '_witness' in n]
wcl = closure(['QS.Proofs.' + n for n in wit])
top = cl['PressureRigidity']


def home_of(m):
    cs = [n for n in comp if m in cl[n]]
    return cs, [n for n in cs if not any(o != n and ('QS.Proofs.' + o) in cl[n] for o in cs)]


# --- families (CALCULATIONS.md sections; first matching rule wins) -------------------------------------------
FAM = [
    (r'TransverseInv(Raw|Mid|Degree|N$|Corrections|System|Correct)',
     '13 corrected rows (raw rows R20..R43 -> Q,C,M,N)'),
    (r'TransverseInv(Scaled|Pole|Origin|Isotropic|Constant|Local)', '13 pole tests at constant K'),
    (r'TransverseInv(Weights|SignedForms|SignedLaws|Resonance|Tests|Decay|Terminal|Path)|TransverseEnd',
     '13 local tests and ends'),
    (r'TransverseAlg', '13 moving K (fast point, signed heads, projective)'),
    (r'Transverse', '13 polar, center and projective rows'),
    (r'AlgStar|AlgSecondary|AlgIsotropic|AlgFastBranch|AlgFastConic', '13+20 signed pressure equation (AlgStar)'),
    (r'LargeTilt', '13+20 large tilt at the origin'),
    (r'ParticularAlg|^Alg', '20 particular algebraicity'),
    (r'^(PlaceMixture|ParticularPlace|Place)', '21 places (Bezout mixtures)'),
    (r'QuarticRigidity|QuarticExample', '23 quartic transport'),
    (r'ClockOrdinaryPole|RowLift', '25 ordinary curvature poles'),
    (r'ClockDiskInput|ClockBounded|ClockRationalProjection', '25 fifth-order inputs, bounded comparisons'),
    (r'ClockMixed|ClockProfile|ClockSylvester', '25 mixed poles'),
    (r'ClockHarmonic', '25 harmonic filters'),
    (r'ClockZeroPlace|ClockUnitPlace|ClockPhase', '25 zero and unit places'),
    (r'ClockCurveExclusion|ClockEnd|Clock', '25 other clock arguments'),
    (r'PressureQuartic|PressureInput|PressurePlace', 'quartic input shared by the pole tests (C43)'),
    (r'IndependentClockDimension|Horizon', '27 independent clock dimension'),
    (r'IndependentClockExclusion', '28 independent clock exclusion'),
    (r'RankMixed|MixedArc|RankRows', '14 binormal mixed cubic'),
    (r'CubicExample|HalfSpeedExample|ClockQuadraticExample', 'examples for witnesses'),
]


def family(m):
    short = m.split('.')[-1]
    for pat, f in FAM:
        if re.search(pat, short):
            return f
    return ''


# --- uniform measurement, if returned ------------------------------------------------------------------------
meas = {}
mdirs = sys.argv[sys.argv.index('--measured') + 1:] if '--measured' in sys.argv else \
    sorted(glob.glob(os.path.join(ROOT, 'scratch', 'M273', '*', 'modules')))
for d in mdirs:
    for p in glob.glob(os.path.join(d, '*.json')):
        r = json.load(open(p))
        # ok: complete; timeout / error (OOM kill): elapsed and peak are lower bounds at the kill
        if r.get('status') in ('ok', 'timeout', 'error'):
            meas[r['module']] = r

E_RE = re.compile(r'^\t(.+?) ([\d.]+e[+-]?\d+)(m?s)$')


def full_profile(mm):
    """measure.py's parser drops Lean's e-notation (times >= 1000 s print as `1.14e+03s`); recover such entries from
    the output tail kept in the record (last 600 characters for an ok run, 4000 for a failed one)."""
    p = dict(mm.get('profile') or {})
    for ln in (mm.get('output_tail') or '').splitlines():
        e = E_RE.match(ln)
        if e and e.group(1) not in p:
            p[e.group(1)] = float(e.group(2)) / (1000 if e.group(3) == 'ms' else 1)
    return p


# --- table ---------------------------------------------------------------------------------------------------
rows = []
for m in sorted(mods):
    users, home = home_of(m)
    rs = rec.get(m, [])
    lo = min(rs)[0] if rs else None
    hi = max(rs)[0] if rs else None
    src = max(rs)[1] if rs else ''
    me = meas.get(m, {})
    mm = me.get('main') or {}
    hh = me.get('header') or {}
    pr = full_profile(mm)
    where =('top' if m in top else 'witness' if m in wcl else 'test' if m.startswith('QS.Tests') else
             'unused')
    rows.append(dict(
        module=m, dir=m.split('.')[1] if '.' in m else 'root', where=where,
        home='+'.join('%d %s' % (NUM[h], h) for h in sorted(home, key=lambda h: NUM[h])),
        n_users=len(users), family=family(m), source_kb=round(size[m] / 1e3, 1),
        rec_n=len(rs), rec_min_s=lo, rec_max_s=hi, rec_file=src,
        rec_cpu_s=rec_peak.get(m, (None, None, None))[1], rec_peak_gib=rec_peak.get(m, (None,))[0],
        meas_status=me.get('status', ''), elapsed_s=mm.get('wall'),
        cpu_s=round(mm['user'] + mm['sys'], 1) if mm else None,
        peak_rss_gb=round(mm['maxrss_kb'] / 2 ** 20, 2) if mm else None,
        anon_peak_gb=round(mm.get('anon_peak_kb', 0) / 2 ** 20, 2) if mm else None,
        import_only_s=hh.get('wall'), kernel_s=pr.get('type checking'),
        typeclass_s=pr.get('typeclass inference'), main_import_s=pr.get('import'),
        own_s=(round(max(mm['wall'] - (pr.get('import') if pr.get('import') is not None else hh.get('wall') or 0), 0), 1)
               if mm and me.get('status') == 'ok' else None),
        threads=me.get('threads'),
        meas_job=me.get('job', ''), meas_host=me.get('host', ''),
        meas_cpu=(me.get('cpu_model') or '').replace('INTEL(R) XEON(R) ', '').replace('(R)', '')[:40]))
cols = list(rows[0].keys())
with open(os.path.join(OUT, 'modules.tsv'), 'w') as f:
    f.write('# M273 module table (build_table.py). rec_*: recorded Lake times in committed logs and registers '
            '(min, max over records; rec_file = file of the max). elapsed/cpu/peak: uniform measurement '
            '(measure.py, one process per module) where returned. home: lowest companions whose proof imports '
            'the module.\n')
    f.write('\t'.join(cols) + '\n')
    for r in rows:
        f.write('\t'.join('' if r[c] is None else str(r[c]) for c in cols) + '\n')
json.dump({'deps': deps, 'size': size}, open(os.path.join(ROOT, 'scratch', 'M273', 'graph.json'), 'w'))

# --- aggregates ----------------------------------------------------------------------------------------------
def cost(r, which):
    if which == 'meas':
        return best_cost(r)
    if which == 'own':
        # own work: elapsed minus the process's import where complete; else as best_cost (heavy modules, where the
        # import is a negligible part)
        return r['own_s'] if r['meas_status'] == 'ok' else best_cost(r)
    return r['rec_max_s'] or 0.0


def best_cost(r):
    """Measured elapsed where complete; for timeout / OOM rows and unmeasured modules the larger of the measured
    lower bound and the largest record."""
    if r['meas_status'] == 'ok':
        return r['elapsed_s']
    return max(r['elapsed_s'] or 0.0, r['rec_max_s'] or 0.0)


print('modules', len(rows), collections.Counter(r['where'] for r in rows))
print('recorded modules', sum(1 for r in rows if r['rec_n']), '; measured', sum(1 for r in rows if r['meas_status']))
for which in (['rec', 'meas', 'own'] if meas else ['rec']):
    tot = sum(cost(r, which) for r in rows)
    print('\n== totals (%s): all %.0f s; %s' % (which, tot, ', '.join(
        '%s %.0f s' % (w, sum(cost(r, which) for r in rows if r['where'] == w))
        for w in ('top', 'witness', 'test', 'unused'))))
    print('\n== by home companion (%s; seconds, share, modules, source MB)' % which)
    agg = collections.defaultdict(lambda: [0.0, 0, 0.0])
    for r in rows:
        k = r['home'] or '(%s)' % r['where']
        agg[k][0] += cost(r, which)
        agg[k][1] += 1
        agg[k][2] += r['source_kb'] / 1e3
    for k, (s, n, mb) in sorted(agg.items(), key=lambda kv: -kv[1][0])[:25]:
        print('  %9.0f s %5.1f%%  %5d  %6.1f MB  %s' % (s, 100 * s / max(tot, 1), n, mb, k))
    print('\n== by family (%s)' % which)
    agg = collections.defaultdict(lambda: [0.0, 0, 0.0])
    for r in rows:
        k = r['family'] or '(no family: ' + r['dir'] + ')'
        agg[k][0] += cost(r, which)
        agg[k][1] += 1
        agg[k][2] += r['source_kb'] / 1e3
    for k, (s, n, mb) in sorted(agg.items(), key=lambda kv: -kv[1][0]):
        print('  %9.0f s %5.1f%%  %5d  %6.1f MB  %s' % (s, 100 * s / max(tot, 1), n, mb, k))
unf = [r for r in rows if r['dir'] == 'Data' and not r['family']]
print('\nData modules without a family:', len(unf), ' '.join(r['module'].split('.')[-1] for r in unf[:60]))
