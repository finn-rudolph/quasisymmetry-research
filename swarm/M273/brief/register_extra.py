"""Adds the module times that the job registers state in free text with short names (X261/combined, 12-19 01:29;
pressure-verification/JOBS.md), then repeats the home attribution. Usage: register_extra.py (after coverage.py)."""
import json, os, glob, collections
here = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(here, '..', '..', '..', 'scratch', 'M273', 'coverage.json')))
deps, best, size = d['deps'], d['best'], d['size']
extra = {'QS.Data.TransverseInvPoleLimits': 855, 'QS.Data.TransverseInvOrigin': 2709,
         'QS.Data.TransverseInvWeights': 5068, 'QS.Data.TransverseInvIsotropic': 8497,
         'QS.Data.TransverseInvSignedForms': 13963, 'QS.Data.TransverseInvScaledRows': 10058,
         'QS.Data.TransverseEndForceN': 4778, 'QS.Data.TransverseEndSlowQuartic': 3420}
for m, s in extra.items():
    best[m] = max(best.get(m, 0), s)
LP = os.path.join(here, '..', '..', '..', 'lean-pressure')
names = sorted(os.path.basename(p)[:-5] for p in glob.glob(os.path.join(LP, 'QS/Statements/*.lean')))
comp = [n for n in names if '_witness' not in n]
def closure(r):
    s, st = set(), [r]
    while st:
        x = st.pop()
        if x not in s:
            s.add(x); st.extend(deps[x])
    return s
cl = {n: closure('QS.Proofs.' + n) for n in comp}
home = collections.defaultdict(float)
for m in cl['PressureRigidity']:
    cs = [n for n in comp if m in cl[n]]
    mins = [n for n in cs if not any(o != n and ('QS.Proofs.' + o) in cl[n] for o in cs)]
    for n in mins:
        home[' + '.join(sorted(mins))] += best.get(m, 0)
        break
tot = sum(best.values())
print('recorded total with register additions: %.0f s (%.1f h)' % (tot, tot / 3600))
for k, v in sorted(home.items(), key=lambda kv: -kv[1])[:12]:
    print('  %8.0f s  %5.1f%%  %s' % (v, 100 * v / tot, k))
big = sorted(best.items(), key=lambda kv: -kv[1])[:20]
print('top 20 modules: %.0f s = %.0f%% of recorded' % (sum(v for _, v in big), 100 * sum(v for _, v in big) / tot))
json.dump({'best': best, 'deps': deps, 'size': size}, open(os.path.join(here, '..', '..', '..', 'scratch', 'M273', 'coverage_plus.json'), 'w'))
