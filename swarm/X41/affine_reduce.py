# Last updated 2026-11-22 16:31 by X41 (Codex), structural assistant
"""Guarded background elimination, WITHOUT conjectured low-normal formulas.

Reads reduced_L11.json.gz; keeps vs1,vr2,vr3; sets v_s0=1. Eliminates
background a4,a5,a6 (as present) only using rows affine in that variable with
coefficients depending on h0,g0 alone. No Groebner solver is run.

Run only with parent authorization through swarm/sw run X41.
Example: swarm/sw run X41 swarm/X41/affine_reduce.py --L 10 --tag affine10
"""
import argparse, gzip, hashlib, json, re, subprocess, time
from fractions import Fraction
from pathlib import Path
from flint import fmpq, fmpq_mpoly_ctx, Ordering

HERE = Path(__file__).resolve().parent
TERMS = re.compile(r'([+-]?)([^+-]+)')


def parse(text, ctx, names):
    ix = {n:i for i,n in enumerate(names)}
    source = text.replace(' ', '')
    pieces = TERMS.findall(source)
    assert ''.join(s+b for s,b in pieces) == source
    out = {}
    for sign, body in pieces:
        co = Fraction(-1 if sign == '-' else 1)
        mon = [0]*len(names)
        for fac in body.split('*'):
            if '^' in fac:
                name, power = fac.split('^'); power = int(power)
            else:
                name, power = fac, 1
            assert power >= 0
            if name in ix:
                mon[ix[name]] += power
            else:
                assert power == 1
                co *= Fraction(name)
        key = tuple(mon)
        out[key] = out.get(key, Fraction(0)) + co
    return ctx.from_dict({m:fmpq(c.numerator,c.denominator) for m,c in out.items() if c})


def parameter_only(f):
    return not any(f.degrees()[2:])


def clean(f, ctx, guards):
    """Remove only rational units and parameter content; record every guard."""
    if not f:
        return f
    groups = {}
    for mon, co in f.to_dict().items():
        key = mon[2:]
        pm = mon[:2] + (0,)*(len(mon)-2)
        groups.setdefault(key,{})[pm] = co
    common = None
    for co in groups.values():
        p = ctx.from_dict(co)
        common = p if common is None else common.gcd(p)
        if common.is_constant():
            break
    if common and not common.is_constant():
        assert parameter_only(common)
        guards.add(str(common))
        f = f/common
    return f/f.leading_coefficient()


def clear_substitution(f, index, coefficient, constant, ctx):
    """Return coefficient^d f(x=-constant/coefficient), exactly polynomial."""
    if not f:
        return f
    d = f.degrees()[index]
    if d == 0:
        return f
    grouped = {}
    for mon, co in f.to_dict().items():
        e = mon[index]
        mm = list(mon); mm[index] = 0; mm = tuple(mm)
        grouped.setdefault(e,{})[mm] = co
    powers_c = [ctx.constant(1)]
    powers_b = [ctx.constant(1)]
    for k in range(d):
        powers_c.append(powers_c[-1]*coefficient)
        powers_b.append(powers_b[-1]*(-constant))
    out = ctx.constant(0)
    for e, terms in grouped.items():
        out += ctx.from_dict(terms)*powers_b[e]*powers_c[d-e]
    assert out.degrees()[index] == 0 or not out
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--L',type=int,choices=(9,10,11),default=10)
    ap.add_argument('--tag',default='affine10')
    ap.add_argument('--order',default=None)
    ap.add_argument('--stop-after',type=int,default=99)
    args = ap.parse_args()
    assert re.fullmatch(r'[A-Za-z0-9_]+',args.tag)
    start = time.time()
    source = HERE/'runs'/'reduced_L11.json.gz'
    data = json.loads(gzip.decompress(source.read_bytes()))
    av = [f'a{i}v' for i in range(2,args.L-3)]
    normals = ['vs1','vr2','vr3']
    names = ['h0','g0']+normals+av
    ctx = fmpq_mpoly_ctx.get(names,ordering=Ordering.lex)
    gen = dict(zip(names,ctx.gens()))
    guards = set(data['guards'])
    rows = []
    for row in data['residual']:
        if row['st'] > args.L:
            continue
        assert set(row['r']) <= {'s0','s1v','nr2','nr3'}
        f = parse(row['r'].get('s0','0'),ctx,names)
        for old,new in zip(['s1v','nr2','nr3'],normals):
            f += parse(row['r'].get(old,'0'),ctx,names)*gen[new]
        f = clean(f,ctx,guards)
        if f:
            rows.append({'stage':row['st'],'label':row['lab'],'f':f})
    print('SOURCE',hashlib.sha256(source.read_bytes()).hexdigest(),flush=True)
    print('START rows',len(rows),'variables',normals+av,
          'terms',sum(len(r['f']) for r in rows),flush=True)
    requested = args.order.split(',') if args.order else [f'a{i}v' for i in range(4,args.L-3)]
    pivots = []
    for variable in requested[:args.stop_after]:
        assert variable in names
        j = names.index(variable)
        choices = []
        for i,row in enumerate(rows):
            f = row['f']
            if f.degrees()[j] != 1:
                continue
            C = f.derivative(j)
            if not C or not parameter_only(C):
                continue
            B = f-C*gen[variable]
            assert not B or B.degrees()[j] == 0
            choices.append(((row['stage'],len(B)+len(C),C.total_degree()),i,C,B))
        if not choices:
            print('NO PARAMETER-UNIT AFFINE PIVOT',variable,flush=True)
            break
        score,i,C,B = min(choices,key=lambda x:x[0])
        pivot = rows.pop(i)
        if not C.is_constant():
            guards.add(str(C))
        print('PIVOT',variable,'stage',pivot['stage'],'label',pivot['label'],
              'coefficient',C,'rhs terms',len(B),'seconds',round(time.time()-start,2),flush=True)
        pivots.append({'variable':variable,'stage':pivot['stage'],'label':pivot['label'],
                       'coefficient':str(C),'constant':str(B)})
        for row in rows:
            row['f'] = clean(clear_substitution(row['f'],j,C,B,ctx),ctx,guards)
        rows = [row for row in rows if row['f']]
        print('AFTER',variable,'rows',len(rows),'terms',sum(len(r['f']) for r in rows),
              'maxdegree',max((r['f'].total_degree() for r in rows),default=0),
              'seconds',round(time.time()-start,2),flush=True)
    remaining = [n for n in normals+av if any(r['f'].degrees()[names.index(n)] for r in rows)]
    stamp = subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    out = {'updated':stamp+' by X41 (Codex)','L':args.L,'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
           'names':names,'remaining_variables':remaining,'guards':sorted(guards),'pivots':pivots,
           'rows':[{'stage':r['stage'],'label':r['label'],'polynomial':str(r['f'])} for r in rows],
           'scope':'Exact guarded equivalence; no conjectured low-normal relation imposed; no solver run.'}
    raw = (json.dumps(out,separators=(',',':'))+'\n').encode()
    compressed = gzip.compress(raw,mtime=0)
    print('OUTPUT compressed bytes',len(compressed),'sha256',hashlib.sha256(compressed).hexdigest(),flush=True)
    if len(compressed) >= 2000000:
        print('NOT SAVED: exceeds repository size limit; regenerate from source/script.',flush=True)
        return
    dest = HERE/'runs'/(args.tag+'.json.gz');dest.write_bytes(compressed)
    ring_vars = ','.join(remaining)
    script = ('// Last updated '+stamp+' by X41 (Codex)\n'
              'option(redSB); short=0;\nring R=(0,h0,g0),('+ring_vars+'),dp;\n'
              'ideal I='+',\n'.join(str(r['f']) for r in rows)+';\n'
              '// Generator only: invoke std/lift explicitly in an authorized main run.\n')
    if len(script.encode()) < 2000000:
        (HERE/'runs'/(args.tag+'.sing')).write_text(script)
    print('SAVED',dest,'remaining',remaining,'seconds',round(time.time()-start,2),flush=True)

if __name__ == '__main__':
    main()
