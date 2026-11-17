"""Second, independent check of an SLP certificate: write a Singular script that redoes every step in Singular's own
arithmetic (parser, multiplication, exact division checked by multiplying back, guards, claims) and run it.
usage: slp2singular.py <file.slp> [--keep]     prints SINGULAR SLP VERIFIED on success"""
import sys, os, json, subprocess, hashlib
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
path = sys.argv[1]
out = []
names = None
nraw = 0
cur = None
nstep = 0
nclaim = 0
guards = []
def close():
    global cur, nstep
    if cur is None:
        return
    k, d, terms = cur
    out.append('C = 0;')
    for j, m in terms:
        out.append('C = C + (%s)*e(%d);' % (m, j))
    out.append('d = %s;' % d)
    out.append('dd = d;')
    for i in range(len(guards)):
        out.append('while (dd / gd(%d) * gd(%d) == dd and deg(dd) > 0) { dd = dd / gd(%d); }' % (i, i, i))
    out.append('if (deg(dd) != 0) { print("FAIL: divisor of step %d is not a product of guards"); bad = 1; }' % k)
    out.append('poly e(%d) = C / d;' % k)
    out.append('if (e(%d) * d != C) { print("FAIL: division in step %d"); bad = 1; }' % (k, k))
    nstep += 1
    cur = None
with open(path) as fh:
    for line in fh:
        line = line.rstrip('\n')
        if not line:
            continue
        tag, _, rest = line.partition(' ')
        if tag == 'RING':
            names = rest.split(',')
            out.append('ring r = 0, (%s), dp;' % ','.join(names))
            out.append('int bad = 0; poly C; poly d; poly dd;')
        elif tag == 'RAW':
            rp, sha = rest.split(' ')
            data = open(os.path.join(ROOT, rp), 'rb').read()
            assert hashlib.sha256(data).hexdigest() == sha, 'raw dump changed'
            dj = json.loads(data)
            rn = dj['names']
            for i, (st, lab, dd) in enumerate(dj['conds']):
                ts = []
                for key, v in dd.items():
                    ex = [int(e) for e in key.split(',')]
                    mon = '*'.join('%s^%d' % (n, e) for n, e in zip(rn, ex) if e)
                    ts.append('(%s)%s' % (v, '*' + mon if mon else ''))
                out.append('poly e(%d) = %s;' % (i, '+'.join(ts)))
            nraw = len(dj['conds'])
        elif tag == 'GUARD':
            out.append('poly gd(%d) = %s;' % (len(guards), rest))
            guards.append(rest)
        elif tag == 'GEN':
            close()
            k, _, ps = rest.partition(' ')
            out.append('poly e(%s) = %s;' % (k, ps))
        elif tag == 'STEP':
            close()
            k, _, ps = rest.partition(' DIV ')
            cur = (int(k), ps, [])
        elif tag == 'T':
            j, _, ps = rest.partition(' ')
            cur[2].append((int(j), ps))
        elif tag == 'CLAIM':
            close()
            k, _, ps = rest.partition(' ')
            out.append('if (e(%s) != %s) { print("FAIL: claim on element %s"); bad = 1; }' % (k, ps, k))
            out.append('print("CLAIM e(%s) = " + string(factorize(e(%s))));' % (k, k))
            nclaim += 1
close()
out.append('if (bad == 0) { print("SINGULAR SLP VERIFIED: %d raw, %d steps, %d claims"); }' % (nraw, nstep, nclaim))
out.append('quit;')
spath = path + '.sing'
open(spath, 'w').write('\n'.join(out) + '\n')
r = subprocess.run(['taskset', '-c', os.environ.get('M31_CORES', '0-5'), 'timeout', '3000', 'Singular', '-q'], input='\n'.join(out) + '\n', capture_output=True, text=True)
txt = r.stdout.strip().split('\n')
print('\n'.join(l[:300] for l in txt[-8:]))
if '--keep' not in sys.argv:
    os.remove(spath)
