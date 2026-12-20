"""Per-companion cost summary from swarm/M273/modules.tsv (build_table.py) and the import graph.

For each of the 44 companions: closure size, modules whose home it is (lowest companion users; shared modules
counted once per home set), recorded seconds and the largest recorded process peak among its home modules, the
largest-cost home modules, and the longest recorded chain into its proof (whatif.py's measure, imports as they
stand). Measured columns replace recorded ones where the uniform measurement returned (elapsed_s).
Writes swarm/M273/companions.tsv. Usage: python swarm/M273/companions.py
"""
import csv, collections, json, os, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
OUT = os.path.join(ROOT, 'swarm', 'M273')
g = json.load(open(os.path.join(ROOT, 'scratch', 'M273', 'graph.json')))
deps = g['deps']
rows = list(csv.DictReader((l for l in open(os.path.join(OUT, 'modules.tsv')) if not l.startswith('#')),
                           delimiter='\t'))
by = {r['module']: r for r in rows}


def cost(r):
    """Measured elapsed where the measurement completed; for timeout / OOM rows (lower bounds) and unmeasured
    modules the larger of the measured lower bound and the largest record."""
    if r.get('meas_status') == 'ok' and r.get('elapsed_s'):
        return float(r['elapsed_s'])
    return max(float(r.get('elapsed_s') or 0), float(r.get('rec_max_s') or 0))


def peak(r):
    """Measured peak where complete; for timeout / OOM rows the larger of the peak at the kill and the record."""
    if r.get('meas_status') == 'ok' and r.get('peak_rss_gb'):
        return float(r['peak_rss_gb'])
    return max(float(r.get('peak_rss_gb') or 0), float(r.get('rec_peak_gib') or 0))


c = {m: cost(r) for m, r in by.items()}
sys.setrecursionlimit(100000)
memo = {}


def fin(m):
    if m not in memo:
        memo[m] = max((fin(x) for x in deps[m]), default=0.0) + c.get(m, 0.0)
    return memo[m]


def closure(r):
    s, st = set(), [r]
    while st:
        x = st.pop()
        if x not in s:
            s.add(x)
            st.extend(deps[x])
    return s


NUM = {}
home = collections.defaultdict(list)
for r in rows:
    for h in filter(None, r['home'].split('+')):
        num, name = h.split(' ', 1)
        NUM[name] = int(num)
        home[name].append(r)
CL = {name: closure('QS.Proofs.' + name) for name in NUM}
# import-level companion edges: proof of `name` imports the proof module of `other`
IMP = {name: sorted(NUM[o] for o in NUM if o != name and 'QS.Proofs.' + o in CL[name]) for name in NUM}
USED = {name: sorted(NUM[o] for o in NUM if name in [k for k in NUM if NUM[k] in IMP[o]]) for name in NUM}
# direct edges: transitive reduction of IMP
BYNUM = {v: k for k, v in NUM.items()}
DIRECT = {name: [i for i in IMP[name] if not any(i in IMP[BYNUM[j]] for j in IMP[name] if j != i)]
          for name in NUM}
DUSED = {name: sorted(NUM[o] for o in NUM if NUM[name] in DIRECT[o]) for name in NUM}
out = []
for name, num in sorted(NUM.items(), key=lambda kv: kv[1]):
    hs = home[name]
    sec = sum(cost(r) for r in hs)
    pk = max((peak(r) for r in hs), default=0.0)
    top = sorted(hs, key=lambda r: -cost(r))[:3]
    own = sum(float(r['own_s']) if (r.get('meas_status') == 'ok' and r.get('own_s')) else cost(r) for r in hs)
    kern = sum(float(r.get('kernel_s') or 0) for r in hs)
    tc = sum(float(r.get('typeclass_s') or 0) for r in hs)
    out.append(dict(num=num, companion=name, closure=len(closure('QS.Proofs.' + name)), home_modules=len(hs),
                    home_seconds=round(sec), home_own_seconds=round(own), home_kernel_s=round(kern),
                    home_typeclass_s=round(tc),
                    home_peak_gib=pk, chain_into_proof_s=round(fin('QS.Proofs.' + name)),
                    shared_home=sum(1 for r in hs if '+' in r['home']),
                    closure_seconds=round(sum(c.get(m, 0.0) for m in CL[name])),
                    imports_proofs_of=','.join(map(str, IMP[name])),
                    proof_imported_by=','.join(map(str, USED[name])),
                    direct_imports=','.join(map(str, DIRECT[name])),
                    direct_consumers=','.join(map(str, DUSED[name])),
                    witness_own_seconds=(round(sum(c.get(m, 0.0) for m in closure('QS.Proofs.%s_witness' % name)
                                                   - CL[name] - closure('QS.Statements.' + name)))
                                         if 'QS.Proofs.%s_witness' % name in deps else ''),
                    witness_chain_s=(round(fin('QS.Proofs.%s_witness' % name))
                                     if 'QS.Proofs.%s_witness' % name in deps else ''),
                    top_modules=', '.join('%s %.0f' % (r['module'].split('.')[-1], cost(r)) for r in top if cost(r) > 0)))
with open(os.path.join(OUT, 'companions.tsv'), 'w') as f:
    f.write('# M273 per-companion summary (companions.py). home: modules whose lowest companion users include it '
            '(a shared module counts for each of its home companions). Seconds: measured elapsed where complete '
            '(M273/main, 33713390), else the larger of a timeout / OOM lower bound and the largest record; '
            'home_own_seconds: elapsed minus the process import where measured; kernel / typeclass: profile '
            'categories of the measured modules; peaks in GB (measured) or GiB (records).\n')
    f.write('\t'.join(out[0].keys()) + '\n')
    for o in out:
        f.write('\t'.join(str(v) for v in o.values()) + '\n')
for o in out:
    print('%2d %-26s closure %5d home %4d (%3d shared) %8d s peak %5.0f GiB chain %7d s  %s' % (
        o['num'], o['companion'], o['closure'], o['home_modules'], o['shared_home'], o['home_seconds'],
        o['home_peak_gib'], o['chain_into_proof_s'], o['top_modules']))
