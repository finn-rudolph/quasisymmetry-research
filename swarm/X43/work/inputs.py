# Last updated 2026-11-26 18:27 by X43
"""Generate M83's truncated toric ideals over Z or F_p. Print the input digests."""
import argparse
import hashlib
import subprocess
import sys
from pathlib import Path

from qslib import msolve
sys.path.insert(0, 'swarm/M83/work')
from chartlib import toric_setup, toric_transform

# Chart, order, corner ideal multiplied by theta^order in Lemma C'.
config = {
    'a3vwt': (1, []), 'nr2wt': (4, []), 'a2vwt': (4, ['yn2']),
    'a2thin': (1, ['yn2']), 'nr3wt': (5, []),
    'utT': (1, ['U']), 'vtT': (1, ['W']), 'rtT': (1, ['Z']), 'Z2': (1, ['U','Y']),
    'utP': (1, ['T','U']), 'vtP': (1, ['T','W']), 'rtP': (1, ['T','Z']),
    'Z2P': (1, ['T','U','Y']), 'Bs': (1, []), 'Bn': (1, []),
}

def spec(name):
    alias = 'a2vwt' if name == 'a2thin' else name
    return subprocess.check_output(['bash', '-c',
        '. swarm/M85/work/units85.sh; key=U_$1; echo "${!key}"', '_', alias], text=True).strip()

def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def load_rows(src):
    pi = msolve.parse_input(Path(src).read_text(), str(src))
    assert pi.report.ok and list(pi.variables) == ['h0','g0','a2v','a3v','s1v','nr2','nr3','zt']
    rows = [{(e[:2],e[2:7]): c for e,c in d.items()} for d in pi.polys if not any(e[-1] for e in d)]
    assert len(rows) == 23
    return pi.char, rows

def make(src, dest, names, weights, boundary):
    p, rows = load_rows(src)
    for name in names:
        s = spec(name)
        V, bd, A = toric_setup(s)
        theta = (dict(z.split('=') for z in s.split(';')).get('th') or '*'.join(bd)).split('*')
        k, loc = config[name]
        order = 1 if boundary else k+1
        variables = [v for v in V if v not in bd] + ['zg'] + list(bd) + ['h0','g0']
        rg = toric_transform(rows,V,bd,A,order,theta)
        out = []
        def monomial(powers):
            return tuple(powers.get(v,0) for v in variables)
        for row in rg:
            if row:
                out.append({monomial(dict(zip(V, key[1:]), h0=key[0][0],g0=key[0][1])):c for key,c in row.items()})
        out.append({monomial(dict.fromkeys(theta,order)):1})
        if not boundary:
            for v in loc:
                powers = dict.fromkeys(theta,k)
                powers[v] = powers.get(v,0)+1
                out.append({monomial(powers):1})
        for w in weights:
            polys = out + [{monomial({'zg':w,'h0':2,'g0':1}):8,
                            monomial({'zg':w,'h0':1,'g0':2}):1,monomial({}):-1}]
            target = dest / ('%s_%s_g%d.ms' % (name, 'bd' if boundary else 'cert',w))
            msolve.write_input(str(target),polys,p,variables)
            print(name, 'J', order, 'theta', '*'.join(theta), 'localize', [] if boundary else loc,
                  target.name, digest(target),flush=True)

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('src',type=Path); ap.add_argument('dest',type=Path)
    ap.add_argument('units', nargs='+', choices=list(config))
    ap.add_argument('--weights',default='1,4'); ap.add_argument('--boundary',action='store_true')
    a=ap.parse_args(); a.dest.mkdir(parents=True,exist_ok=True)
    make(a.src,a.dest,a.units,[int(w) for w in a.weights.split(',')],a.boundary)
