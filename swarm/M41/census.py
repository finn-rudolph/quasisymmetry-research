"""M41: census of (AX)(ii-a), (i) and of the control (ii-b) over F_p, from M31's symbolic exports over Q.

usage (repository root):
  python swarm/M41/census.py --part iia --p 53 --L 10 --points all --out swarm/M41/runs/iia_p53_L10.txt
        [--slab k/K] [--pre 1] [--sub h0=0 ...] [--export PATH] [--work DIR] [--timeout 900] [--targets nr2,ni2]
        [--deg9 N]
  --points: all | hline:H (the points (H, g)) | gline:C,D (the points (h, C h + D)) | file:PATH (one point per line)
            | list:h,g[,s];h,g[,s];...
Parts: iia (export swarm/M31/runs/iia_L10.json; parameters h0, g0; targets nr2, ni2), i (i3_L10.json; h0, g0, s0;
unit test), iib (iib_L9.json; h0, g0; target s1v).  Domain: g0 != 0, and s0 != 0 for i (the hypotheses of (AX)).
Per point: substitute the parameters; with --pre 1, if every guard of a symbolic pre-elimination mod p (parameter
pivots) is non-zero at the point, start from its core (route 'core'; on a locus given by --sub, e.g. h0=0, the core
of a pre-elimination there, route 'sub<j>'), else from the raw conditions ('raw'); then fraction-free linear
elimination with numeric pivots (qslib.engines.axis.lin_elim, targets protected); then msolve -g 1 per target
(Rabinowitsch) or the unit test.  One JSON line per point; points already in --out are skipped (restart-safe).
res[target] = 'unit' (target in the radical) | 'NOT' (a HIT: target not in the radical; for i: ideal not [1]) |
'NOANS' (no answer: crash, timeout).  At a hit by the core route the raw route is run too ('raw' in the line).
Evidence: every answer is mod p at one point (CLAIM); a census without hit is a CLAIM, never a proof.
"""
import sys, os, time, json, argparse
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')))
from flint import nmod_mpoly_ctx, Ordering
from qslib.engines.axis import lin_elim
from qslib import msolve as qm

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
PARTS = {  # export, parameters, default targets
    'iia': ('swarm/M31/runs/iia_L10.json', ('h0', 'g0'), ('nr2', 'ni2')),
    'i': ('swarm/M31/runs/i3_L10.json', ('h0', 'g0', 's0'), ()),
    'iib': ('swarm/M31/runs/iib_L9.json', ('h0', 'g0'), ('s1v',)),
}


def load_export(path, p, L):
    """M31 export -> (ctx, names, [(stage, nmod_mpoly)]) with the conditions of stage <= L reduced mod p."""
    with open(path) as fh:
        d = json.load(fh)
    names = list(d['names'])
    ctx = nmod_mpoly_ctx.get(names, p, Ordering.degrevlex)
    conds = []
    for st, lab, dd in d['conds']:
        if st > L:
            continue
        terms = {}
        for k, v in dd.items():
            num, _, den = v.partition('/')
            c = int(num) % p
            if den:
                c = c * pow(int(den), -1, p) % p
            if c:
                terms[tuple(int(e) for e in k.split(','))] = c
        f = ctx.from_dict(terms)
        if not f.is_zero():
            conds.append((st, f))
    return ctx, names, conds


def points(spec, part, p):
    npar = len(PARTS[part][1])
    ok = lambda pt: pt[1] % p != 0 and (npar < 3 or pt[2] % p != 0)
    if spec == 'all':
        if npar == 2:
            out = [(h, g) for h in range(p) for g in range(1, p)]
        else:
            out = [(h, g, s) for h in range(p) for g in range(1, p) for s in range(1, p)]
    elif spec.startswith('hline:'):
        H = int(spec[6:]) % p
        out = [(H, g) for g in range(1, p)] if npar == 2 else [(H, g, s) for g in range(1, p) for s in range(1, p)]
    elif spec.startswith('gline:'):
        C, D = (int(x) for x in spec[6:].split(','))
        out = [(h, (C * h + D) % p) for h in range(p)]
    elif spec.startswith('file:'):
        out = []
        for line in open(spec[5:]):
            line = line.split('#')[0].strip()
            if line:
                out.append(tuple(int(x) % p for x in line.replace(',', ' ').split()))
    elif spec.startswith('list:'):
        out = [tuple(int(x) % p for x in q.split(',')) for q in spec[5:].split(';') if q]
    else:
        raise SystemExit('unknown --points %r' % spec)
    return [pt for pt in out if ok(pt)]


class Census:
    def __init__(self, part, p, L, export=None, targets=None, pre=True, work=None, timeout=900, verbose=True,
                 subs=None):
        self.part, self.p, self.L = part, p, L
        exp, self.params, tdef = PARTS[part]
        self.export = export or os.path.join(ROOT, exp)
        self.targets = tuple(targets) if targets is not None else tdef
        self.timeout = timeout
        self.work = work or os.environ.get('TMPDIR', '/tmp')
        os.makedirs(self.work, exist_ok=True)
        t0 = time.time()
        self.ctx, self.names, self.conds = load_export(self.export, p, L)
        self.ix = {n: i for i, n in enumerate(self.names)}
        self.gens = self.ctx.gens()
        self.log = lambda s: (print(s, file=sys.stderr, flush=True) if verbose else None)
        self.log('census: %s p=%d L=%d: %d conditions from %s (%.1fs)' % (part, p, L, len(self.conds),
                                                                           os.path.basename(self.export), time.time() - t0))
        self.core, self.guards = None, []
        self.subcores = []                                 # [(fixed {param: value}, core, guards)]
        if pre:
            self.core, self.guards = self._pre({})
            for spec in subs or ():
                fixed = {k: int(v) % p for k, v in (item.split('=') for item in spec.split(','))}
                core, guards = self._pre(fixed)
                self.subcores.append((fixed, core, guards))

    def _pre(self, fixed):
        """symbolic pre-elimination mod p on the locus `fixed` (some parameters fixed, the others symbolic)."""
        t0 = time.time()
        polys = [f for st, f in self.conds]
        if fixed:
            polys = [g for g in (f.subs(fixed) for f in polys) if not g.is_zero()]
        free = tuple(n for n in self.params if n not in fixed)
        core, subs, guards = lin_elim(polys, self.names, self.p, protect=self.targets + tuple(fixed), params=free,
                                      parameter_pivots=True)
        used = sorted({self.names[i] for f in core for i, e in enumerate(f.degrees()) if e}, key=self.names.index)
        self.log('pre-elimination mod %d on %s: %d -> %d conditions, %d eliminated, guards %s, variables %s, max '
                 'terms %d (%.1fs)' % (self.p, fixed or 'all', len(polys), len(core), len(subs),
                                       [str(g) for g in guards], used, max(len(f) for f in core) if core else 0,
                                       time.time() - t0))
        return core, guards

    def _subst(self, polys, pt, cache=False):
        """substitute the parameters; with cache, the leading parameters are substituted once per group of points
        that share them (points come in lexicographic order) and only the last one per point."""
        d = {n: int(v) % self.p for n, v in zip(self.params, pt)}
        if cache:
            last = self.params[-1]
            head = {k: v for k, v in d.items() if k != last}
            key = (id(polys), tuple(sorted(head.items())))
            if getattr(self, '_ckey', None) != key:
                self._cpolys = [g for g in (f.subs(head) for f in polys) if not g.is_zero()]
                self._ckey = key
            polys, d = self._cpolys, {last: d[last]}
        return [g for g in (f.subs(d) for f in polys) if not g.is_zero()]

    def pick(self, pt):
        """the core valid at pt: (route name, core) or ('raw', None)."""
        if self.core is None:
            return 'raw', None
        d = {n: int(v) % self.p for n, v in zip(self.params, pt)}
        if all(not g.subs(d).is_zero() for g in self.guards):
            return 'core', self.core
        for j, (fixed, core, guards) in enumerate(self.subcores):
            if all(d[k] == v for k, v in fixed.items()) and all(not g.subs(d).is_zero() for g in guards):
                return 'sub%d' % j, core
        return 'raw', None

    def system(self, pt, core=None, L=None):
        """the reduced system at pt: (polys, used variable names); from `core` or (None) the raw conditions of
        stage <= L."""
        if core is not None and (L is None or L == self.L):
            polys = self._subst(core, pt, cache=True)
        else:
            polys = self._subst([f for st, f in self.conds if st <= (L or self.L)], pt)
        red, subs, _ = lin_elim(polys, self.names, self.p, protect=self.targets + self.params)
        used = sorted({self.names[i] for f in red for i, e in enumerate(f.degrees()) if e}, key=self.names.index)
        return red, used

    def decide(self, red, tag, targets=None, mode='g1'):
        """msolve per target (or the unit test): {target or 'base': (status, info)}"""
        res = {}
        targets = self.targets if targets is None else targets
        const = [f for f in red if f.is_constant()]
        if const:                                          # a non-zero constant: the unit ideal, every target holds
            return {t: ('unit', 'const') for t in (targets or ('base',))}
        if not red:                                        # no condition left: every jet is a solution
            return {t: ('NOT', 'empty system') for t in (targets or ('base',))}
        for tg in (targets or (None,)):
            label = tg or 'base'
            path = os.path.join(self.work, '%s_%d_%d_%s_%s.ms' % (self.part, self.p, os.getpid(), tag, label))
            target = self.gens[self.ix[tg]] if tg else None
            vars_ = list(self.names)
            qm.write_input(path, red, self.p, vars_, target=target)
            r = qm.run_msolve(path, timeout=self.timeout, mode=mode, threads=1)
            a = r.answer
            if not a.ok:
                res[label] = ('NOANS', '%s; %.1fs' % (a.reason[:80], r.seconds))
            elif a.is_unit:
                res[label] = ('unit', '%.2fs' % r.seconds)
            else:
                try:
                    vd = a.vdim()
                except Exception as e:                      # noqa: BLE001  (vdim is diagnostic only)
                    vd = 'err:%s' % str(e)[:40]
                res[label] = ('NOT', '%d LMs, vdim %s, %.2fs' % (len(a.leading_monomials()), vd, r.seconds))
                keep = os.path.join(self.work, 'hits')
                os.makedirs(keep, exist_ok=True)
                os.replace(path, os.path.join(keep, os.path.basename(path).replace('_%d_' % os.getpid(), '_')))
        return res

    def point(self, pt, deg9=False):
        t0 = time.time()
        route, core = self.pick(pt)
        rec = {'pt': list(pt), 'r': route}
        try:
            red, used = self.system(pt, core)
        except (ValueError, ZeroDivisionError) as e:      # e.g. an inverse of k! mod a small p in lin_elim
            if route != 'raw':
                route, core = 'raw', None
                rec['r'] = route
                red, used = self.system(pt, None)
            else:
                rec['err'] = str(e)[:100]
                return rec
        rec['nv'], rec['np'] = len(used), len(red)
        tag = '_'.join(str(x) for x in pt)
        res = self.decide(red, tag)
        rec['res'] = {k: v[0] for k, v in res.items()}
        rec['info'] = {k: v[1] for k, v in res.items()}
        if any(v[0] == 'NOT' for v in res.values()) and route != 'raw':
            red2, used2 = self.system(pt, None)
            res2 = self.decide(red2, tag + '_raw')
            rec['raw'] = {k: v[0] for k, v in res2.items()}
        if deg9:
            red9, used9 = self.system(pt, None, L=9)
            tg = self.targets[:1]
            r9 = self.decide(red9, tag + '_d9', targets=tg)
            rec['deg9'] = list(r9.values())[0][1]
        rec['t'] = round(time.time() - t0, 2)
        return rec


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--part', required=True, choices=sorted(PARTS))
    ap.add_argument('--p', type=int, required=True)
    ap.add_argument('--L', type=int, default=10)
    ap.add_argument('--points', default='all')
    ap.add_argument('--slab', default='0/1')
    ap.add_argument('--pre', type=int, default=1)
    ap.add_argument('--export', default=None)
    ap.add_argument('--work', default=None)
    ap.add_argument('--timeout', type=float, default=900)
    ap.add_argument('--targets', default=None)
    ap.add_argument('--deg9', type=int, default=0, help='N > 0: stage-9 degree at every N-th point (calibration)')
    ap.add_argument('--sub', action='append', default=[], help="extra pre-elimination on a locus, e.g. 'h0=0'")
    ap.add_argument('--out', required=True)
    a = ap.parse_args(argv)
    k, K = (int(x) for x in a.slab.split('/'))
    pts = points(a.points, a.part, a.p)
    mine = [pt for i, pt in enumerate(pts) if i % K == k]
    done = set()
    if os.path.exists(a.out):
        for line in open(a.out):
            try:
                rec = json.loads(line)
            except ValueError:
                continue                                    # a line cut by a kill
            if 'res' in rec or 'err' in rec:
                done.add(tuple(rec['pt']))
    todo = [pt for pt in mine if pt not in done]
    print('census %s p=%d L=%d points=%s slab %d/%d: %d points, %d done, %d to do' % (
        a.part, a.p, a.L, a.points, k, K, len(mine), len(mine) - len(todo), len(todo)), file=sys.stderr, flush=True)
    if not todo:
        return 0
    targets = None if a.targets is None else tuple(t for t in a.targets.split(',') if t)
    C = Census(a.part, a.p, a.L, export=a.export, targets=targets, pre=bool(a.pre), work=a.work, timeout=a.timeout,
               subs=a.sub)
    t0 = time.time()
    nhit = 0
    with open(a.out, 'a') as fh:
        for n, pt in enumerate(todo):
            rec = C.point(pt, deg9=(a.deg9 > 0 and n % a.deg9 == 0))
            if any(v != 'unit' for v in rec.get('res', {}).values()) or 'err' in rec:
                nhit += 1
            fh.write(json.dumps(rec, separators=(',', ':')) + '\n')
            fh.flush()
            if (n + 1) % 200 == 0:
                print('  %d/%d points, %d non-unit/err, %.0fs' % (n + 1, len(todo), nhit, time.time() - t0),
                      file=sys.stderr, flush=True)
    print('census done: %d points, %d non-unit/err, %.0fs' % (len(todo), nhit, time.time() - t0), file=sys.stderr,
          flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main())
