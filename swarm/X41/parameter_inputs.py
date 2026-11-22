# Last updated 2026-11-22 16:29 by X41 (Codex), parameter-input assistant
"""Deterministic strict msolve inputs for X41 resonance parameter families.

Default: saved exact reduced system, retaining its complete parameter guard.
--source original is REQUIRED on any guard locus: it specializes the original
saved Jacobian first, without any of the reduced system's divisions.
All arithmetic before writing is over Q. Bad denominator primes are rejected;
there is no denominator-clearing shortcut to reinterpret a bad integral model.
No solver is invoked. Optional Kummer weights change exponents only and retain
an explicit map in metadata. Output is restricted to swarm/X41/.

Examples:
  parameter_inputs.py --stage 11 --prime 65521 --family plane --tag sigma11_plane_p65521
  parameter_inputs.py --stage 11 --prime 65519 --family line --base 1,0 --direction 0,1 --tag sigma11_h1_p65519
  parameter_inputs.py --stage 11 --prime 65521 --source original --family line --base 0,0 --direction 1,-8 --quotient-top --tag sigma11_guard8_p65521
"""
import argparse, gzip, hashlib, itertools, json, math, re, subprocess
from fractions import Fraction
from pathlib import Path
from flint import fmpq, fmpq_mpoly_ctx, Ordering
from qslib import msolve

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent.parent
NORMAL=['s1v','nr2','nr3']
TOKEN=re.compile(r'([+-]?)([^+-]+)')


def parse_terms(text):
    source=text.replace(' ','')
    parts=TOKEN.findall(source)
    assert ''.join(a+b for a,b in parts)==source
    out=[]
    for sign,body in parts:
        c=Fraction(-1 if sign=='-' else 1);mon={}
        for fac in body.split('*'):
            if '^' in fac:n,e=fac.split('^');e=int(e)
            else:n,e=fac,1
            if re.fullmatch(r'[A-Za-z][A-Za-z0-9_]*',n):mon[n]=mon.get(n,0)+e
            else:
                assert e==1;c*=Fraction(n)
        if c:out.append((c,mon))
    return out


def rational_pair(text):
    vals=tuple(Fraction(v) for v in text.split(','))
    if len(vals)!=2:raise ValueError('expected two comma-separated rationals')
    return vals


def validate_prime_scalar(c,p,label):
    if p and Fraction(str(c)).denominator%p==0:
        raise ValueError(f'BAD PRIME {p}: nonunit denominator in {label}; choose another prime')


def poly_at(terms,ctx,images):
    ans=ctx.constant(0)
    for c,mon in terms:
        part=ctx.constant(fmpq(c.numerator,c.denominator))
        for n,e in sorted(mon.items()):
            if e:part*=images[n]**e
        ans+=part
    return ans


def factor_records(guards):
    records=[]
    for guard in guards:
        content,factors=guard.factor()
        records.append({'content':str(content),'factors':[(str(f),int(e)) for f,e in factors]})
    return records


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--stage',type=int,choices=(9,10,11),default=11)
    ap.add_argument('--prime',type=int,default=65521)
    ap.add_argument('--family',choices=('plane','line','point'),default='plane')
    ap.add_argument('--base',default='1,6')
    ap.add_argument('--direction',default='0,1')
    ap.add_argument('--source',choices=('reduced','original'),default='reduced')
    ap.add_argument('--quotient-top',action='store_true')
    ap.add_argument('--weights',default='',help='comma-separated name=positive_integer Kummer weights; omitted=1')
    ap.add_argument('--require-cover',action='store_true',help='reject weights missing any nonparameter unknown in weighted top forms')
    ap.add_argument('--tag',required=True)
    ap.add_argument('--outdir',default='swarm/X41/cluster/inputs')
    a=ap.parse_args()
    assert re.fullmatch(r'[A-Za-z0-9_]+',a.tag),'unsafe tag'
    assert a.prime==0 or a.prime>7,'small characteristic excluded'
    if a.source=='reduced' and a.quotient_top:
        raise ValueError('reduced source already omits its exact free top background')
    outdir=(ROOT/a.outdir).resolve() if not Path(a.outdir).is_absolute() else Path(a.outdir).resolve()
    assert outdir==HERE or HERE in outdir.parents,'outputs must stay in swarm/X41'
    source=HERE/'runs'/'reduced_L11.json.gz' if a.source=='reduced' else HERE/'prior'/'runs'/f'J_L{a.stage}.json.gz'
    raw=source.read_bytes();data=json.loads(gzip.decompress(raw))
    source_hash=hashlib.sha256(raw).hexdigest()
    params=['h0','g0'] if a.family=='plane' else (['tau'] if a.family=='line' else [])
    base,direction=rational_pair(a.base),rational_pair(a.direction)
    if a.family=='line' and not any(direction):raise ValueError('zero line direction')
    for c in base+direction:validate_prime_scalar(c,a.prime,'family parameterization')
    if a.source=='reduced':
        avars=data['par'][2:a.stage-3]
        normal=NORMAL
        selected=[r for r in data['residual'] if r['st']<=a.stage]
        guards_text=data['guards']
    else:
        avars=list(data['avars'])
        normal=[n for n in data['cols'] if n!='s0']
        selected=data['rows']
        guards_text=['g0']
        if a.quotient_top:
            top='a%dv'%(a.stage-3)
            assert top in avars
            avars.remove(top)
            guards_text.append('h0')
    # Auxiliary guard inverse precedes parameters, so elimination keeps only
    # parameter coordinates at the end. All normal names have an explicit u_.
    names=['u_'+n for n in normal]+avars+['invguard']+params
    ctx=fmpq_mpoly_ctx.get(names,ordering=Ordering.degrevlex)
    gen=dict(zip(names,ctx.gens()));zero=ctx.constant(0)
    if a.family=='plane':h,g=gen['h0'],gen['g0']
    elif a.family=='line':
        h=ctx.constant(fmpq(base[0].numerator,base[0].denominator))+gen['tau']*fmpq(direction[0].numerator,direction[0].denominator)
        g=ctx.constant(fmpq(base[1].numerator,base[1].denominator))+gen['tau']*fmpq(direction[1].numerator,direction[1].denominator)
    else:
        h=ctx.constant(fmpq(base[0].numerator,base[0].denominator));g=ctx.constant(fmpq(base[1].numerator,base[1].denominator))
    images={'h0':h,'g0':g,**{n:gen[n] for n in avars}}
    if a.quotient_top:images['a%dv'%(a.stage-3)]=zero
    def evaluate(text,label):
        terms=parse_terms(text)
        for c,mon in terms:validate_prime_scalar(c,a.prime,label)
        return poly_at(terms,ctx,images)
    guards=[]
    for i,text in enumerate(guards_text):
        f=evaluate(text,'guard '+str(i))
        if not f:
            raise ValueError('family lies on a removed guard: '+text+'; use --source original')
        for c in f.coeffs():validate_prime_scalar(c,a.prime,'specialized guard')
        if a.prime and not any(int(c.p)%a.prime for c in f.coeffs()):
            raise ValueError('guard becomes identically zero modulo selected prime: '+text)
        if not f.is_constant():guards.append(f)
        elif a.prime and int(f.leading_coefficient().p)%a.prime==0:
            raise ValueError('constant guard is not a p-unit: '+text)
    # Build a squarefree product of distinct irreducible guard factors; every
    # dropped scalar is separately required to be a p-unit. This preserves
    # precisely the guard open set, including after finite-field reduction.
    guard_factors={}
    all_factor_records=[]
    for guard in guards:
        content,factors=guard.factor()
        validate_prime_scalar(content,a.prime,'guard factorization content')
        if a.prime and int(content.p)%a.prime==0:raise ValueError('guard factor content divisible by p')
        record=[]
        for f,e in factors:
            for c in f.coeffs():validate_prime_scalar(c,a.prime,'guard factor coefficient')
            if a.prime and not any(int(c.p)%a.prime for c in f.coeffs()):raise ValueError('guard factor zero mod p')
            guard_factors[str(f)]=f;record.append((str(f),int(e)))
        all_factor_records.append({'content':str(content),'factors':record})
    guard=ctx.constant(1)
    for key in sorted(guard_factors):guard*=guard_factors[key]
    rows=[];labels=[]
    if a.source=='reduced':
        # Audit every saved pivot coefficient as well as every emitted row.
        # Its nonconstant parameter factors already lie in the guard list.
        for n,row in data['pivots']:
            evaluate(row['r'][n],'saved pivot '+n)
        for row in selected:
            f=evaluate(row['r'].get('s0','0'),row['lab']+':s0')
            for n in normal:f+=evaluate(row['r'].get(n,'0'),row['lab']+':'+n)*gen['u_'+n]
            if f:rows.append(f);labels.append((row['st'],row['lab']))
    else:
        old_names=data['names']
        for st,lab,row in selected:
            f=zero
            for n,coef in sorted(row.items()):
                terms=[]
                for powers,c in coef.items():
                    c=Fraction(c);validate_prime_scalar(c,a.prime,lab+':'+n)
                    mon={v:e for v,e in zip(old_names,map(int,powers.split(','))) if e}
                    terms.append((c,mon))
                cf=poly_at(terms,ctx,images)
                f+=cf if n=='s0' else cf*gen['u_'+n]
            if f:rows.append(f);labels.append((st,lab))
    rows.append(gen['invguard']*guard-1);labels.append(('guard','inverse'))
    unique_rows=[];unique_labels=[];same={};duplicate_labels=[]
    for f,label in zip(rows,labels):
        key=str(f)
        if key in same:
            duplicate_labels.append({'duplicate':label,'retained':unique_labels[same[key]]})
        else:
            same[key]=len(unique_rows);unique_rows.append(f);unique_labels.append(label)
    rows,labels=unique_rows,unique_labels
    weights={n:1 for n in names}
    if a.weights:
        for pair in a.weights.split(','):
            n,w=pair.split('=');w=int(w)
            if n not in weights or w<1:raise ValueError('invalid Kummer weight '+pair)
            weights[n]=w
    # Coverage is measured on ALL emitted polynomials, including the guard.
    maxdegree=0;degree_sum=0;covered=set()
    for f in rows:
        monomials=f.to_dict()
        wd={m:sum(e*weights[n] for n,e in zip(names,m)) for m in monomials}
        top=max(wd.values());maxdegree=max(maxdegree,top);degree_sum+=top
        for m,dg in wd.items():
            if dg==top:covered.update(n for n,e in zip(names,m) if e)
    unknowns=[n for n in names if n not in params]
    missing=[n for n in unknowns if n not in covered]
    if a.require_cover and missing:raise ValueError('weighted top forms miss unknowns '+str(missing))
    transformed=[]
    for f in rows:
        transformed.append(ctx.from_dict({tuple(e*weights[n] for n,e in zip(names,m)):c for m,c in f.to_dict().items()}))
    # Final coefficient audit after affine specialization and any cancellations.
    for i,f in enumerate(transformed):
        for c in f.coeffs():validate_prime_scalar(c,a.prime,'final row '+str(i))
    outdir.mkdir(parents=True,exist_ok=True)
    target=outdir/(a.tag+'.ms')
    info=msolve.write_input(target,transformed,a.prime,names)
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    actual_names=list(info.variables)
    actual_params=[n for n in params if n in actual_names]
    dropped=list(info.dropped_variables)
    dropped_normal=[n for n in dropped if n.startswith('u_')]
    dropped_background=[n for n in dropped if n in avars]
    dropped_parameters=[n for n in dropped if n in params]
    assert actual_names[-len(actual_params):]==actual_params if actual_params else True
    elim=len(actual_names)-len(actual_params) if actual_params else 0
    metadata={'updated':stamp+' by X41 (Codex)','source':str(source.relative_to(ROOT)),
              'source_sha256':source_hash,'stage':a.stage,'prime':a.prime,'source_kind':a.source,
              'family':a.family,'base':[str(c) for c in base],'direction':[str(c) for c in direction],
              'parameter_map':{'h0':str(h),'g0':str(g)},'normalization':'v_s0=1',
              'quotient_top':a.quotient_top,'variables':actual_names,'parameters':actual_params,
              'requested_variables':names,'requested_parameters':params,
              'dropped_variables':dropped,'unconstrained_normal_directions':dropped_normal,
              'unconstrained_background_coordinates':dropped_background,'free_parameter_coordinates':dropped_parameters,
              'eliminate_first':elim,'row_labels':labels,'guard':str(guard),
              'exact_duplicate_rows_removed':duplicate_labels,
              'guard_factorizations':all_factor_records,'kummer_weights':weights,
              'kummer_degree':math.prod(weights[n] for n in actual_names),'weighted_max_degree':int(maxdegree),
              'weighted_sum_degree':int(degree_sum),'top_form_missing_unknowns':missing,
              'input_sha256':info.sha256,
              'projection_scope':'On the explicit guard open set only. For Kummer parameter weights>1, retained coordinates are root variables; apply the saved power map.',
              'good_prime_scope':'Every source/output coefficient denominator and recorded parameter guard/pivot audited. Historical scalar row operations of the saved reduced exporter are not independently replayed; verify against original J before decisive use.'}
    meta=outdir/(a.tag+'.json');meta.write_text(json.dumps(metadata,indent=2)+'\n')
    print('GENERATED',target,'rows',info.n_polys,'variables',len(actual_names),'sha256',info.sha256,flush=True)
    print('PARAMETERS',actual_params,'ELIMINATE_FIRST',elim,'GUARD',guard,flush=True)
    print('DROPPED_VARIABLES',dropped,'UNCONSTRAINED_NORMAL_DIRECTIONS',dropped_normal,flush=True)
    print('KUMMER_DEGREE',metadata['kummer_degree'],'WEIGHTED_MAX_DEGREE',maxdegree,'MISSING_TOP',missing,flush=True)
    print('METADATA',meta,flush=True)

if __name__=='__main__':main()
