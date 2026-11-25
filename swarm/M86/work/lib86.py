# Last updated 2026-11-25 07:44 by M86 (Claude Fable 5.2)
"""M86 library: the chart ideals of the line g0 = 6 (h0 = t) in the toric charts of M83/M85, modulo a prime.

Rows: the line system of swarm/M83/cluster/job.sh gen (JSON; 23 rows and the inverse row, which is dropped).
Chart transform: M83's chartlib.toric_setup / toric_transform (each row shifted by the monomial in the boundary
variables that makes it a polynomial without a monomial factor: the rows 'in chart form' of swarm/M85/theorem.md
Sec. 0). Specs: swarm/M83/work/units.sh (read with spec()). Singular through qslib.singular.run (fail-closed)."""
import json, os, re, subprocess, sys
from math import comb
sys.path.insert(0, 'swarm/M83/work')
from chartlib import toric_setup, toric_transform
from qslib import singular as qsing

CORES = os.environ.get('M86_CORES', '0-3') or None       # '' on the cluster: no taskset
MSOLVE = os.environ.get('M86_MSOLVE', '/usr/bin/msolve')      # the 0.11.0 release, named explicitly (qslib's default is a master build with a suite pass)
SCR = os.environ.get('M86_SCRATCH', 'swarm/M86/scratch')
SYSDIR = os.environ.get('M86_SYS', 'swarm/M85/scratch')      # where the line systems g6_N10_<P>.json are (swarm/M83/cluster/job.sh gen)

def spec(unit):
    """the chart spec string of a unit (U_<unit> of swarm/M85/work/units85.sh)"""
    out = subprocess.run(['bash', '-c', '. swarm/M85/work/units85.sh; v=U_%s; echo "${!v}"' % unit], capture_output=True, text=True).stdout.strip()
    assert out, 'unknown unit %s' % unit
    return out

def load_rows(P, sysjson=None):
    """rows of the line system modulo P as dicts {(t-exponent, (e_a2v, e_a3v, e_s1v, e_nr2, e_nr3)): c}"""
    S = json.load(open(sysjson or os.path.join(SYSDIR, 'g6_N10_%d.json' % P)))
    rows = []
    for p_ in S['polys']:
        if p_['label'] == 'inv': continue
        d = {}
        for kk, e, c in p_['terms']:
            key = (int(kk), tuple(e[:5])); d[key] = (d.get(key, 0) + int(c)) % P
        rows.append({x: v for x, v in d.items() if v})
    return rows

def chart_rows(P, unit, sysjson=None):
    """(V, bd, rows in chart form): rows as dicts {(t-exponent,) + exponents in V: c}; no truncation"""
    V, bd, A = toric_setup(spec(unit))
    return V, bd, toric_transform(load_rows(P, sysjson), V, bd, A)

def mono(names, exps):
    return ''.join('*%s^%d' % (n, x) for n, x in zip(names, exps) if x)

def rowstr_t(r, V, P):
    """the row with t a variable (variables t, V)"""
    return '+'.join('%d%s' % (c, mono(['t'] + list(V), key)) for key, c in r.items() if c) or '0'

def rowstr_s(r, V, P, t0, m=None):
    """the row at t = t0 + s, truncated modulo s^m (m = 1: the fibre; None: no truncation); variables s, V"""
    d = {}
    for key, c in r.items():
        kt = key[0]
        for j in range(kt + 1):
            if m is not None and j >= m: break
            kk = (j,) + key[1:]
            d[kk] = (d.get(kk, 0) + c * comb(kt, j) * pow(t0, kt - j, P)) % P
    return '+'.join('%d%s' % (c, mono(['s'] + list(V), kk)) for kk, c in d.items() if c) or '0'

def res(a, P):
    """'27/5' -> residue modulo P"""
    num, _, den = str(a).partition('/')
    return int(num) * pow(int(den) if den else 1, -1, P) % P

def sing(code, timeout=600, max_rss_gb=3, log=None):
    max_rss_gb = float(os.environ.get('M86_SING_GB', max_rss_gb)); timeout = float(os.environ.get('M86_SING_TMO', timeout))
    """run Singular fail-closed on the lane's cores; returns the Run (check .ok; .values raises unless ok)"""
    return qsing.run(code, timeout=timeout, max_rss_gb=max_rss_gb, cores=CORES, log_path=log)

emit = qsing.emit

GUARD = {2: 8, 1: 6}     # g(t) = 8 t^2 + 6 t (the guard polynomial of the line g0 = 6)

def fam_polys(P, unit, order, drop=None, extra=(), guard=True, sysjson=None):
    """generators, as dicts over the variable list `order` (which contains t, the chart variables and, with guard, zg),
    of  Ibar + (extra) + (zg g(t) - 1):  the rows in chart form with t a variable. drop = (k, [vars]): the terms
    divisible by (product of vars)^k are dropped from the rows (use it only when that monomial is among `extra`).
    extra: polynomials as msolve strings in the variables of `order`."""
    from qslib import msolve
    V, bd, A = toric_setup(spec(unit))
    T = toric_transform(load_rows(P, sysjson), V, bd, A, *(drop if drop else (None, None)))
    nv = len(order); pos = {v: i for i, v in enumerate(order)}
    polys = []
    for r in T:
        d = {}
        for key, c in r.items():
            e = [0] * nv; e[pos['t']] = key[0]
            for j, v in enumerate(V): e[pos[v]] = key[1 + j]
            d[tuple(e)] = c
        if d: polys.append(d)
    for h in extra:
        polys.append({tuple(e): int(c) % P for e, c in msolve.parse_polynomial(h, order).items()})
    if guard:
        gd = {}
        for kk, c in GUARD.items():
            e = [0] * nv; e[pos['zg']] = 1; e[pos['t']] = kk; gd[tuple(e)] = c % P
        gd[(0,) * nv] = P - 1; polys.append(gd)
    return polys

class _Cached:
    """a cached msolve answer (same input text as an earlier run whose output is complete)"""
    def __init__(self, answer, path): self.answer = answer; self.path = path
    def summary(self): return 'cached answer of an earlier run on the identical input (%d elements; %s.out)' % (len(self.answer.basis), self.path)

def ms_basis(P, polys, order, name, threads=4, timeout=800, elim=0):
    """msolve reduced Groebner basis (degrevlex in `order`, or the elimination order of -e elim); returns the Run,
    or the cached answer when the input file already exists with the same content and has a complete output"""
    import hashlib
    from qslib import msolve
    os.makedirs(SCR, exist_ok=True)
    path = os.path.join(SCR, name + '.ms'); tmp = path + '.new'
    msolve.write_input(tmp, polys, P, order)
    same = os.path.exists(path) and open(path, 'rb').read() == open(tmp, 'rb').read()
    if same and os.path.exists(path + '.out'):
        a = msolve.read_answer(path + '.out', 'g2')
        if a.ok:
            os.remove(tmp); return _Cached(a, path)
    os.replace(tmp, path)
    return msolve.run_msolve(path, timeout=timeout, mode='g2', threads=threads, elim=elim, cores=CORES, executable=MSOLVE)
