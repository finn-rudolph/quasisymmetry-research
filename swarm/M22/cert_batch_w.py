"""M22 route 4: exact-Q certificates (1 = sum_i T_i E_i, Singular lift, verified with python-flint) for the slices
of the seeded sweep (sweep3.py, seed 1, 14 special + 30 random second jets with strain != 0), skipping the slices
on the helical hypersurface a h^2 = k (r - h).  Usage: swarm/sw run M22 swarm/M22/cert_batch_w.py <stage> <count>"""
import sys, json, random, subprocess, time, re
from fractions import Fraction
from pathlib import Path
sys.path.insert(0, 'swarm/M22')
from wline_model import build
from slice_cert import qstr
from flint import fmpq

L = int(sys.argv[1]); count = int(sys.argv[2])
rng = random.Random(1)


def rnd():
    return Fraction(rng.randint(-6, 6), rng.randint(1, 4))


slices = [(1, 1, 1, 1, 1), (0, 1, 1, 1, 1), (0, 1, 1, 2, 1), (1, 0, 1, 1, 1), (0, 0, 1, 1, 1), (2, 1, 1, 1, 2),
          (1, 1, 1, 1, 0), (1, 1, 1, 0, 1), (0, 2, 1, 2, 0), (0, 1, 1, 1, -3), (1, 1, -1, 1, 1),
          (Fraction(1, 5), 1, 1, 2, 3), (3, -2, 1, 1, 1), (0, 1, 1, 1, 2)]
for _ in range(count):
    while True:
        a, h, r, t = rnd(), rnd(), rnd(), rnd()
        if r + t != 0:
            break
    slices.append((a, h, 1, r, t))
out = []; npass = 0; nconst = 0; nskip = 0; nfail = 0
for i, sl in enumerate(slices):
    a, h, k, r, t = [Fraction(v) for v in sl]
    pars = [str(v) for v in (a, h, k, r, t)]
    if a * h * h == k * (r - h):
        nskip += 1; out.append(dict(pars=pars, status='on the helical hypersurface (skipped)')); continue
    M = build(L, pars, 0, 'all', False, verbose=False)
    names = list(M.names); C = M.ctx
    eqs = [e for e in M.eqs if e]
    if any(e.is_constant() for e in eqs):
        nconst += 1; out.append(dict(pars=pars, status='unit: non-zero constant equation in the exact elimination over Q'))
        print(pars, out[-1]['status'], flush=True); continue
    active = sorted(set(j for e in eqs for j, d in enumerate(e.degrees()) if d > 0))
    vs = [names[j] for j in active]
    stem = f'swarm/M22/runs/certw_tmp_{i}'
    Path(stem + '.sing').write_text('ring r=0,(%s),dp;\nideal I=%s;\nmatrix T=lift(I,ideal(1));\nint i;\n'
                                    'for(i=1;i<=nrows(T);i++){print("ENTRY");i;print(string(T[i,1]));}\nquit;\n'
                                    % (','.join(vs), ',\n'.join(qstr(e, names) for e in eqs)))
    ts = time.time()
    with open(stem + '.out', 'w') as fh:
        rc = subprocess.run(['taskset', '-c', '12-15', 'timeout', '120', 'Singular', '-q', stem + '.sing'], stdout=fh,
                            stderr=subprocess.STDOUT).returncode
    lines = Path(stem + '.out').read_text().split('\n')
    T = {}; kk = 0
    while kk < len(lines):
        if lines[kk].strip() == 'ENTRY':
            T[int(lines[kk + 1])] = lines[kk + 2].strip(); kk += 3
        else:
            kk += 1
    env = {n: C.gen(names.index(n)) for n in vs}

    def parse(s):
        s2 = re.sub(r'(?<![\w.])(\d+)/(\d+)', r'Q(\1,\2)', s)
        s2 = re.sub(r'(?<![\w.,(^])(\d+)(?![\d,)])', r'Q(\1,1)', s2)
        return eval(s2.replace('^', '**'), {'Q': lambda a_, b_: C.constant(fmpq(a_, b_)), **env})
    acc = C.constant(0); nz = 0; terms = 0
    for j, e in enumerate(eqs, start=1):
        c = T.get(j, '0')
        if c not in ('0', ''):
            q = parse(c); acc += q * e; nz += 1; terms += len(q)
    ok = bool((acc - 1) == 0)
    npass += ok; nfail += (not ok)
    out.append(dict(pars=pars, status='certificate ' + ('PASSED' if ok else 'FAILED'), equations=len(eqs), variables=vs,
                    multipliers=nz, multiplier_terms=terms, singular_rc=rc, seconds=round(time.time() - ts, 1)))
    print(pars, out[-1]['status'], 'multipliers', nz, 'terms', terms, 'sec', out[-1]['seconds'], flush=True)
    Path(stem + '.sing').unlink(missing_ok=True); Path(stem + '.out').unlink(missing_ok=True)
print('SUMMARY stage', L, 'slices', len(slices), 'exact-Q certificates passed', npass, 'unit by constant equation', nconst,
      'skipped (hypersurface)', nskip, 'failed/undecided', nfail)
Path(f'swarm/M22/runs/cert_batch_w_L{L}.json').write_text(json.dumps(out, indent=1))
