"""Stream exact symbol-projected residuals, avoiding raw-row polynomial arrays.

Run only via swarm/sw run X29.  No implicit parameter inversions.
"""
import argparse
import json
import time
from pathlib import Path
import numpy as np
from parametric_model import ParametricModel
from model import laurent_reduce


class ProjectedModel(ParametricModel):
    def projected_forms(self, lev, M, nc, first=0):
        """Precombine scalar bilinear assembly by each transformed row."""
        ri = np.flatnonzero((self.S.rowlev == lev) & self.rm)
        rows = {int(v): j for j, v in enumerate(ri)}
        nr = len(ri)
        raw = [[] for _ in ri]
        for (r, c, u), v in self.terms.items():
            if r in rows:
                raw[rows[r]].append(((min(c, u), max(c, u)), self.scalar(v)))
        for r, c, v in self.linear:
            if r in rows:
                raw[rows[r]].append(((c,), self.scalar(v)))
        out = []
        for i in range(first, nr):
            terms = {}
            for j in range(nr):
                a = M[i, nc + j]
                if not a:
                    continue
                for mon, value in raw[j]:
                    terms[mon] = terms.get(mon, self.ctx.constant(0)) + a * value
            out.append({m: c for m, c in terms.items() if c})
        return out

    def evaluate_form(self, form):
        C = self.ctx
        value = C.constant(0)
        for mon, a in form.items():
            term = a
            for j in mon:
                term *= self.X[j]
            value += term
        return laurent_reduce(value, self.pairs, C)

    def step(self, lev, compatibility_only=False):
        start = time.time()
        C = self.ctx
        zero = C.constant(0)
        red = lambda f: laurent_reduce(f, self.pairs, C)
        M, piv, ci = self.symbol(lev)
        rank, nc, nr = len(piv), len(ci), M.shape[0]
        free = [j for j in range(nc) if j not in piv]
        self.kernel_coordinates[lev] = [
            dict(name=self.names[k], column=int(ci[j]), descriptor=list(self.S.cols[ci[j]]))
            for j, k in zip(free, self.kvars[lev])]
        forms = self.projected_forms(lev, M, nc, rank if compatibility_only else 0)
        # All current-level X coefficients are still zero.  Evaluate the
        # transformed residuals before installing that level's solutions.
        values = [self.evaluate_form(form) for form in forms]
        if not compatibility_only:
            for j, k in zip(free, self.kvars[lev]):
                self.X[ci[j]] = C.gen(k)
            for i, p in enumerate(piv):
                value = -values[i]
                value -= sum((red(M[i, j] * self.X[ci[j]]) for j in free if M[i, j]), zero)
                self.X[ci[p]] = red(value)
            self.eqs.extend(values[rank:])
        else:
            self.eqs.extend(values)
            self.X = [f if self.S.collev[j] <= 3 else zero for j, f in enumerate(self.X)]
        count = self.eliminate(lev)
        active = sorted({j for e in self.eqs for j, d in enumerate(e.degrees()) if d > 0})
        info = dict(level=lev, compatibility_only=compatibility_only,
                    equations=len(self.eqs), active=len(active), substitutions=count,
                    max_degree=max([int(e.total_degree()) for e in self.eqs] or [0]),
                    terms=sum(len(e) for e in self.eqs), Xterms=sum(len(f) for f in self.X),
                    seconds=time.time()-start, projected_bilinear_terms=sum(map(len, forms)))
        self.stats.append(info)
        print(json.dumps(info), flush=True)
        return info


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--stage', type=int, default=11)
    ap.add_argument('--pars', default='1,1,1,1,1')
    ap.add_argument('--free', default='s')
    ap.add_argument('--localize', default='s')
    ap.add_argument('--relations', default='')
    ap.add_argument('--prime', type=int, default=32003)
    ap.add_argument('--tag', default='restart_projected_s')
    ap.add_argument('--check', action='store_true')
    args = ap.parse_args()
    kw = dict(L=args.stage, pars=args.pars.split(','), free=list(filter(None,args.free.split(','))),
              prime=args.prime, localize=list(filter(None,args.localize.split(','))),
              relations=dict(s.split('=',1) for s in args.relations.split(';') if s))
    model = ProjectedModel(**kw)
    model.span = True
    reference = ParametricModel(**kw) if args.check else None
    if reference:
        reference.span = True
    audit = []
    for lev in range(3,args.stage+1):
        final = lev == args.stage
        model.step(lev,final)
        if reference:
            reference.step(lev,final)
        if lev == 3:
            model.use_rank_chart()
            if reference:
                reference.use_rank_chart()
        if reference:
            assert model.X == reference.X, ('X mismatch',lev)
            assert model.eqs == reference.eqs, ('equations mismatch',lev)
            audit.append(dict(level=lev, exact_equations_identical=True, exact_jets_identical=True))
        model.export('swarm/X29/runs/'+args.tag+'_L'+str(lev))
    if reference:
        Path('swarm/X29/runs/'+args.tag+'_audit.json').write_text(json.dumps(audit,indent=2))


if __name__ == '__main__':
    main()
