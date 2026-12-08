"""Coverage test of the referee enumerator (independent of its refinement code): random rational points, in general
position, on the affine hull of every recorded cell, and on that hull cut by a random tie hyperplane of a random row.
For each point the signature path through the stages must be recorded: excluded at some stage, or not on a rational
sub-piece of a cell that survives on sub-pieces, or recorded at every stage.
usage: coverage.py RUN.json [N]"""
import sys, os, json, random
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fan
from run_fan import signature_at

random.seed(158)


def key_of(sig, rows):
    return tuple((r, frozenset(sig[r])) for r in rows)


def main():
    d = json.load(open(sys.argv[1]))
    N = int(sys.argv[2]) if len(sys.argv) > 2 else 20
    stages = d['stages']
    allrows = [r for s in stages for r in s]
    rows = fan.Rows(d['chart'], allrows)
    n = rows.n
    used = []
    upto = []
    for s in stages:
        used = used + s
        upto.append(list(used))
    rec = {}
    for c in d['cells']:
        sig = {r: frozenset(tuple(x) for x in v) for r, v in c['sig'].items()}
        rec.setdefault(c['stage'], {})[key_of(sig, upto[c['stage']])] = c

    def on_sub(c, p):
        comps = c.get('E2comps') or []
        k = len(c['M'][0]) if c['M'] and c['M'][0] else 0
        p0 = [Fr(x) for x in c['p0']]
        M = [[Fr(x) for x in r] for r in c['M']]
        sol = fan.affine_solve([([M[i][j] for j in range(k)], p0[i] - p[i]) for i in range(n)], k)
        if sol is None:
            return False
        z0, N_ = sol
        assert not (N_ and N_[0]), 'cell parametrization not injective?'
        for kind, txt in comps:
            if kind != 'linear':
                return True  # conservative: treat as on it
            eqs = eval(txt, {'Fraction': Fr})
            if all(sum(a * z for a, z in zip(al, z0)) + be == 0 for al, be in eqs):
                return True
        return False

    def path(p):
        for s in range(len(stages)):
            sig = signature_at(rows, p, upto[s])
            c = rec.get(s, {}).get(key_of(sig, upto[s]))
            if c is None:
                return 'MISS', s, sig
            st = c['status']
            if st == 'excluded':
                return 'excluded', s, None
            if st == 'survives on sub-pieces' and not on_sub(c, p):
                return 'excluded (E2)', s, None
        return 'survivor', len(stages) - 1, None

    def rnd(B=40):
        return Fr(random.randint(-B * 60, B * 60), random.choice([1, 2, 3, 4, 5, 7, 60]))

    stats = {}
    misses = []
    pts = []
    for _ in range(N * 20):
        pts.append([rnd() for _ in range(n)])
    for c in d['cells']:
        p0 = [Fr(x) for x in c['p0']]
        M = [[Fr(x) for x in r] for r in c['M']]
        k = len(M[0]) if M and M[0] else 0
        for _ in range(N if k else 1):
            z = [rnd(10) for _ in range(k)]
            pts.append([p0[i] + sum(M[i][j] * z[j] for j in range(k)) for i in range(n)])
        # hull cut by a random tie of a random row
        for _ in range(N if k else 0):
            r = random.choice(allrows)
            ks = rows.keys[r]
            (k1, A1, c1), (k2, A2, c2) = random.sample(ks, 2)
            al = [sum((A1[i] - A2[i]) * M[i][j] for i in range(n)) for j in range(k)]
            be = sum((A1[i] - A2[i]) * p0[i] for i in range(n)) + c1 - c2
            sol = fan.affine_solve([(al, be)], k)
            if sol is None:
                continue
            z0, N_ = sol
            kk = len(N_[0]) if N_ and N_[0] else 0
            w = [rnd(10) for _ in range(kk)]
            z = [z0[j] + sum(N_[j][l] * w[l] for l in range(kk)) for j in range(k)]
            pts.append([p0[i] + sum(M[i][j] * z[j] for j in range(k)) for i in range(n)])
    for p in pts:
        res, s, sig = path(p)
        stats[res] = stats.get(res, 0) + 1
        if res == 'MISS':
            misses.append((p, s))
    print('chart', d['chart'], 'points', len(pts), stats)
    for p, s in misses[:10]:
        print('  MISS at stage', s, [str(x) for x in p])
    if misses:
        sys.exit(3)


if __name__ == '__main__':
    main()
