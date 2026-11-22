"""M67: table of the I24 census logs (census_p*.txt in this directory).
Per prime: points tested (half; the other half by the sign symmetry), pair / tripA / tripB / quad hits (half and full),
split into generic hits (stage-9 vdim = the prime's generic vdim, off the four drop planes h = s, 4h + 5g = 0, g = 2h,
2h + s = 0) and the others, with the stage-9 vdims of the others.  The generic vdim of a prime is the most frequent
stage-9 vdim off the drop planes in s9_vdim_sample_p<p>.txt (536 at good primes; 535 at the bad primes 29, 41).
usage: python swarm/M67/prior/summarize.py   (repository root; no computation, only reads the logs)"""
import os, re, ast, glob
HERE = os.path.dirname(os.path.abspath(__file__))
def generic_vdim(p):
    f = os.path.join(HERE, 's9_vdim_sample_p%d.txt' % p)
    if not os.path.exists(f):
        return 536
    c = {int(v): int(n) for v, n in re.findall(r"\((\d+), 'off'\) (\d+)", open(f).read())}
    return max(c, key=c.get)


rows = []
tot = {k: [0, 0] for k in ('pair', 'tripA', 'tripB', 'quad')}
for f in sorted(glob.glob(os.path.join(HERE, 'census_p*.txt')), key=lambda f: int(re.findall(r'p(\d+)', f)[-1])):
    txt = open(f).read()
    if '# done' not in txt:
        print('%s: not finished' % os.path.basename(f))
        continue
    p = int(re.search(r'p = (\d+)', txt).group(1))
    npts = int(re.search(r': (\d+) points', txt).group(1))
    fails = int(re.search(r'no answer twice\): (\d+)', txt).group(1))
    hits = [(ast.literal_eval(a), ast.literal_eval(b)) for a, b in re.findall(r'^HIT (\([^)]*\)) (\{.*\})$', txt, re.M)]
    nf = len(re.findall(r'^FAIL', txt, re.M))
    G = generic_vdim(p)
    out = {}
    for k in tot:
        sel = [(pt, r) for pt, r in hits if r.get(k, ('unit',))[0] != 'unit']
        gen = [(pt, r) for pt, r in sel if r['stage9'][1] == G and not r['drops']]
        oth = [(pt, r) for pt, r in sel if not (r['stage9'][1] == G and not r['drops'])]
        out[k] = (len(sel), len(gen), ['%s:%s%s' % (pt, r['stage9'][1], ('/' + ','.join(r['drops'])) if r['drops'] else '')
                                       for pt, r in oth])
        tot[k][0] += len(sel)
        tot[k][1] += len(gen)
    qtested = sum(1 for pt, r in hits if 'quad' in r)
    rows.append((p, G, npts, fails + nf, out, qtested))
print('p | generic stage-9 vdim | points (half) | msolve failures | pair hits half (full) [generic] | tripA (8,5,6) | tripB (8,5,9) | '
      'quad tested | quad hits')
for p, G, npts, nf, out, qt in rows:
    print('%d | %d | %d | %d | %d (%d) [%d] | %d (%d) [%d] | %d (%d) [%d] | %d | %d (%d)' % (
        p, G, npts, nf, out['pair'][0], 2 * out['pair'][0], out['pair'][1], out['tripA'][0], 2 * out['tripA'][0],
        out['tripA'][1], out['tripB'][0], 2 * out['tripB'][0], out['tripB'][1], qt, out['quad'][0], 2 * out['quad'][0]))
print('total (half): ' + ', '.join('%s %d [generic %d]' % (k, v[0], v[1]) for k, v in tot.items()))
print('non-generic hits (point: stage-9 vdim / drop planes):')
for p, G, npts, nf, out, qt in rows:
    for k in ('pair', 'tripA', 'tripB', 'quad'):
        if out[k][2]:
            print('  p = %d %s: %s' % (p, k, '; '.join(out[k][2])))
print('triple hits (all):')
for f in sorted(glob.glob(os.path.join(HERE, 'census_p*.txt')), key=lambda f: int(re.findall(r'p(\d+)', f)[-1])):
    for line in open(f):
        if line.startswith('LIST'):
            print('  p%s %s' % (re.findall(r'p(\d+)', f)[-1], line.strip()[5:]))
