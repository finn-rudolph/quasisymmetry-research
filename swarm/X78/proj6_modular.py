"""Search the fixed-delta level-5 locus over F_13 or F_17, then verify its jets.

swarm/sw run X78 swarm/X78/proj6_modular.py 13 --trials 250000 --count 7
The C sampler is a scalar Taylor evaluator compiled from the unmodified
X64 flow and X73 exported rows. The independent verification uses X73's dual
number evaluator and the regenerated level-6 residuals.
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / 'swarm/X73/brief'))
import rank_test as rt

INPUT = rt.STATE + ['u0','ub0','q0','qb0','hFFF'] + [
    name+str(j) for j in range(2,10) for name in ('Q','Qb')] + rt.NEW_W + ['hFFFF']
SCR = HERE / 'scratch'
PROFILE = [3, 5, -2, 7, 11, -3, 2]


def graph(polys):
    """Share monomial products across outputs; variable slots precede product slots."""
    slots = {(): len(INPUT)}
    slots.update({(v,): i for i, v in enumerate(INPUT)})
    gates = []
    def slot(m):
        if m not in slots:
            a, b = slot(m[:-1]), slot(m[-1:])
            slots[m] = len(INPUT) + 1 + len(gates)
            gates.append((a,b))
        return slots[m]
    sums = []
    for poly in polys:
        sums.append([(slot(tuple(v for v,e in mono for _ in range(e))),c) for c,mono in poly])
    return [f'{len(gates)} {len(sums)}'] + [f'{a} {b}' for a,b in gates] + [
        ' '.join(map(str,[len(s)]+[entry for pair in s for entry in pair])) for s in sums]


def write_model(prime, filename, extra):
    rt.set_prime(prime)
    cs = dict(zip(rt.CONSTS4, PROFILE))
    lines = [f'{len(INPUT)} {rt.IU} {cs["hF"]}']
    lines += graph([rt.parse(rt.DATA[k],cs) for k in ('Q2','Qb2','ImQQ3')])
    lines += graph([rt.parse(rt.DATA['Xi'],cs)])
    for keys, us in [(('L5_W12','L5_W21'),rt.NEW_W),(('L5_H22',),rt.NEW)]:
        polys = []
        for k in keys:
            raw = rt.parse(rt.RES[k],cs)
            parts = rt.split_linear(raw,us)
            if k.startswith('L5_W'):
                assert not any(v == 'hFFF' for c,mono in raw for v,e in mono), k
            polys.extend(parts[u] for u in [None]+us)
        lines += graph(polys)
    if extra:
        sys.path.insert(0,str(HERE/'brief'))
        import level6_consistency as l6
        for keys,us in [(('L6_W13','L6_W22','L6_W31'),l6.NEW6N),(('L6_H23',),['hFFFFF',*l6.NEW6N])]:
            polys = []
            for k in keys:
                parts = rt.split_linear(rt.parse(l6.RES6[k],cs),us)
                polys.extend(parts[u] for u in [None]+us)
            lines += graph(polys)
    filename.write_text('\n'.join(lines)+'\n')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('prime', type=int, choices=[13,17])
    parser.add_argument('--trials', type=int, default=250000)
    parser.add_argument('--count', type=int, default=7)
    parser.add_argument('--extra',type=int,choices=range(5),default=0,help='Require the first k additional level-6 rows to vanish')
    parser.add_argument('--seed', type=int, default=7812)
    parser.add_argument('--check', action='store_true', help='Verify stored sampler output only')
    args = parser.parse_args()
    p = args.prime
    path = SCR / f'proj6_model{p}.txt'
    candidates = SCR / f'proj6_candidates{p}_{args.extra}.txt'
    if not args.check:
        write_model(p,path,args.extra)
        binary = SCR/f'proj6_search{p}'
        src = HERE/'proj6_search.c'
        if not binary.exists() or src.stat().st_mtime > binary.stat().st_mtime:
            subprocess.run(['gcc',f'-DP={p}','-std=c11','-O3',str(src),'-o',str(binary)],check=True)
        with candidates.open('w') as out:
            subprocess.run([str(binary),str(path),str(args.trials),str(args.count),str(args.seed),str(args.extra)],stdout=out,check=True)
    print(candidates.read_text(),end='',flush=True)
    from proj6_point import verify
    for line in candidates.read_text().splitlines():
        if line.startswith('point '):
            values = verify(p,PROFILE,list(map(int,line.split()[1:8])),list(map(int,line.split()[8:])))
            assert all(v==0 for v in values[:args.extra]), values


if __name__=='__main__':
    main()
