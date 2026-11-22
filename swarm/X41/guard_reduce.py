# Last updated 2026-11-22 16:46 by X41 (Codex), parameter-input assistant
"""Exact normalized original-J11 systems on all five removed parameter lines.

Specialize before any elimination. Keep a2..a8 and all original normal columns.
Only constant*tau^k normal pivots and row-content divisions are allowed: these
are already units because g!=0 forces tau!=0. Thus no finite parameter point
is lost. Other parameter-only pivots are listed, never silently divided out.
No GB/solver is called. Soft peak-RSS ceiling200000KB, not an address-space cap.
Run through swarm/sw run X41; --line all is the default. Exact Q JSON plus strict
msolve input at --prime (default0). Every removed rational scalar is audited in
finite characteristic; rational normalization must not hide a bad prime.
"""
import argparse,gzip,hashlib,json,resource,subprocess,time
from fractions import Fraction
from pathlib import Path
from flint import fmpq,fmpq_mpoly_ctx,Ordering
from qslib import msolve

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent.parent
LINES={'g_m16':(1,-16),'g_m8':(1,-8),'g_2':(1,2),'g_8':(1,8),'hzero':(0,1)}


def rss_check():
    value=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if value>200000:raise RuntimeError(f'LIGHT_RSS_LIMIT {value}KB; preserve formulation and escalate; not a mathematical result')
    return value


def store_gzip(path,data):
    raw=(json.dumps(data,separators=(',',':'))+'\n').encode()
    encoded=gzip.compress(raw,mtime=0)
    if len(encoded)>1900000:raise RuntimeError('Output exceeds single-file limit; request chunked retention')
    path.write_bytes(encoded)
    return hashlib.sha256(encoded).hexdigest()


def specialize(data,hfactor,gfactor,ctx):
    names=['tau']+data['avars'];old=data['names'];allowed={'h0','g0'}|set(data['avars'])
    slots=[old.index(v) for v in data['avars']]
    forbidden=[i for i,v in enumerate(old) if v not in allowed]
    rows=[];denominators=set()
    for st,label,original in data['rows']:
        row={}
        for n,terms in original.items():
            out={}
            for powers,c in terms.items():
                ee=list(map(int,powers.split(',')))
                assert all(ee[i]==0 for i in forbidden),'source coefficient outside symmetric variables'
                if hfactor==0 and ee[0]:continue
                co=Fraction(c);denominators.add(co.denominator)
                co*=hfactor**ee[0]*gfactor**ee[1]
                key=(ee[0]+ee[1],)+tuple(ee[i] for i in slots)
                out[key]=out.get(key,Fraction(0))+co
            f=ctx.from_dict({m:fmpq(c.numerator,c.denominator) for m,c in out.items() if c})
            if f:row[n]=f
        rows.append({'st':st,'lab':label,'r':row})
    return rows,denominators


def clean(row,ctx,columns,scalars,events,label):
    row={n:row[n] for n in columns if row.get(n)}
    if not row:return row
    power=min(m[0] for f in row.values() for m in f.to_dict())
    if power:
        factor=ctx.gen(0)**power
        row={n:f/factor for n,f in row.items()}
        events.append({'kind':'row_content_tau_power','label':label,'power':int(power)})
    coefficient=next(iter(row.values())).leading_coefficient()
    scalars.add(str(coefficient))
    if coefficient!=1:row={n:f/coefficient for n,f in row.items()}
    return row


def pack_row(row):
    return {'st':row['st'],'lab':row['lab'],'r':{n:str(f) for n,f in row['r'].items()}}


def run_line(data,source_hash,line,prime):
    start=time.monotonic();hfactor,gfactor=LINES[line]
    avars=data['avars'];par=['tau']+avars;columns=data['cols']
    ctx=fmpq_mpoly_ctx.get(par,ordering=Ordering.lex);zero=ctx.constant(0)
    rows,source_denominators=specialize(data,hfactor,gfactor,ctx)
    rss_check();initial_nonzero=sum(bool(r['r']) for r in rows)
    initial_invisible=[n for n in columns if n!='s0' and not any(n in r['r'] for r in rows)]
    initial_background_unused=[n for j,n in enumerate(par) if j and not any(f.degrees()[j] for r in rows for f in r['r'].values())]
    events=[];scalars=set();pivots=[];todo=[n for n in columns if n!='s0']
    for row in rows:row['r']=clean(row['r'],ctx,columns,scalars,events,row['lab'])
    rows=[r for r in rows if r['r']]
    while True:
        choices=[]
        for i,row in enumerate(rows):
            for n,f in row['r'].items():
                if n not in todo:continue
                terms=f.to_dict()
                if len(terms)==1:
                    mon=next(iter(terms))
                    if not any(mon[1:]):
                        choices.append(((row['st'],int(mon[0]),sum(len(v) for v in row['r'].values()),columns.index(n)),i,n))
        if not choices:break
        _,i,n=min(choices);pivot_row=rows.pop(i);p=pivot_row['r'];co=p[n]
        scalars.add(str(co.leading_coefficient()))
        pivots.append((n,pivot_row));todo.remove(n)
        for row in rows:
            old=row['r']
            if n not in old:continue
            c=old[n]
            new={k:co*old.get(k,zero)-c*p.get(k,zero) for k in columns if k!=n and (k in old or k in p)}
            row['r']=clean(new,ctx,columns,scalars,events,row['lab'])
        rows=[r for r in rows if r['r']];rss_check()
        print('LINE',line,'PIVOT',len(pivots),n,'ROW',pivot_row['lab'],'COEFF',co,
              'RESIDUAL_ROWS',len(rows),'SECONDS',round(time.monotonic()-start,2),flush=True)
    # Exact duplicates are irrelevant to the ideal, but keep a label map.
    unique=[];seen={};duplicates=[]
    for row in rows:
        key=tuple((n,str(f)) for n,f in row['r'].items())
        if key in seen:duplicates.append({'removed':row['lab'],'retained':seen[key]})
        else:seen[key]=row['lab'];unique.append(row)
    rows=unique
    active=[n for n in todo if any(n in row['r'] for row in rows)]
    free=[n for n in todo if n not in active]
    blocked=[]
    for row in rows:
        for n,f in row['r'].items():
            if n in todo and not any(f.degrees()[1:]):
                blocked.append({'normal':n,'row':row['lab'],'coefficient':str(f)})
    if prime:
        for value in scalars:
            c=Fraction(value)
            if c.numerator%prime==0 or c.denominator%prime==0:raise ValueError('BAD PRIME in removed rational scalar '+value)
        if any(d%prime==0 for d in source_denominators):raise ValueError('BAD PRIME in original source denominator')
        if gfactor%prime==0:raise ValueError('BAD PRIME: line g identically zero')
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    tag='guard11_'+line;out=HERE/'runs'/(tag+'.json.gz')
    result={'updated':stamp+' by X41 (Codex)','L':11,'source':'swarm/X41/prior/runs/J_L11.json.gz',
      'source_sha256':source_hash,'line':line,'parameterization':{'h0':str(hfactor)+'*tau','g0':str(gfactor)+'*tau'},
      'par':par,'cols':columns,'normalization':'v_s0=1','guards':['tau'],'removed_rational_scalars':sorted(scalars),
      'source_denominators':sorted(source_denominators),'guard_events':events,'pivots':[(n,pack_row(r)) for n,r in pivots],
      'residual':[pack_row(r) for r in rows],'remaining_normal_columns':todo,'active_remaining_normals':active,
      'original_invisible_normal_columns':initial_invisible,'free_after_elimination':free,
      'original_unused_backgrounds':initial_background_unused,'parameter_nonunit_pivots_not_used':blocked,
      'exact_duplicate_rows_removed':duplicates,'initial_nonzero_rows':initial_nonzero,
      'scope':'Exact normalized-kernel existence equivalence on the entire punctured line tau!=0, with all original tail coordinates retained. Reconstruct eliminated normals in reverse pivot order. Free residual normals are independent coordinates, possibly entering reconstructed pivot normals. Literal original invisible columns give kernel vectors with v_s0=0, so normalized existence is not equivalent to full rank failure there.'}
    json_hash=store_gzip(out,result);rss_check()
    # The strict writer may remove coordinates which do not occur. Preserve that
    # fact in separate metadata instead of mistaking it for a rank assertion.
    variables=['u_'+n for n in todo]+avars+['invguard','tau']
    emitctx=fmpq_mpoly_ctx.get(variables,ordering=Ordering.degrevlex);index={n:i for i,n in enumerate(variables)}
    polynomials=[]
    for row in rows:
        terms={}
        for normal,f in row['r'].items():
            for m,c in f.to_dict().items():
                mm=[0]*len(variables)
                for v,e in zip(par,m):mm[index[v]]=e
                if normal!='s0':mm[index['u_'+normal]]=1
                key=tuple(mm);terms[key]=terms.get(key,fmpq(0))+c
        polynomials.append(emitctx.from_dict(terms))
    gen=dict(zip(variables,emitctx.gens()));polynomials.append(gen['invguard']*gen['tau']-1)
    target=HERE/'runs'/(tag+f'_p{prime}.ms')
    written=msolve.write_input(target,polynomials,prime,variables)
    if target.stat().st_size>1900000:
        packed=Path(str(target)+'.gz')
        with target.open('rb') as src,gzip.open(packed,'wb') as dst:
            while block:=src.read(1024*1024):dst.write(block)
        if packed.stat().st_size>1900000:raise RuntimeError('Strict input needs chunked retention')
        target.unlink();input_path=packed
    else:input_path=target
    actual=list(written.variables);retained_parameters=[n for n in ('tau',) if n in actual]
    input_metadata={'updated':stamp+' by X41 (Codex)','input_path':str(input_path.relative_to(ROOT)),
      'input_sha256_uncompressed':written.sha256,'json_sha256':json_hash,'prime':prime,'variables':actual,
      'dropped_variables':list(written.dropped_variables),'retained_parameters':retained_parameters,
      'eliminate_first':len(actual)-len(retained_parameters),'normalization':'v_s0=1','guard':'tau!=0',
      'original_invisible_normal_columns':initial_invisible,'free_after_elimination':free,
      'source_equivalence':'Original J specialized before elimination; only rational and tau-power units removed.'}
    (HERE/'runs'/(tag+f'_p{prime}.input.json')).write_text(json.dumps(input_metadata,indent=2)+'\n')
    print('RESULT',line,'PIVOTS',len(pivots),'ROWS',len(rows),'ACTIVE_NORMALS',active,'FREE_NORMALS',free,
      'ORIGINAL_INVISIBLE',initial_invisible,'BLOCKED_PARAM_PIVOTS',len(blocked),'MS_VARS',len(actual),
      'JSON_BYTES',out.stat().st_size,'SECONDS',round(time.monotonic()-start,2),'MAXRSS_KB',rss_check(),flush=True)
    return {'line':line,'json':str(out.relative_to(ROOT)),'json_sha256':json_hash,'pivots':len(pivots),
      'residual_rows':len(rows),'active_normals':active,'free_normals':free,'original_invisible':initial_invisible,
      'blocked_parameter_pivots':len(blocked),'input':input_metadata}


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--line',choices=['all']+list(LINES),default='all')
    ap.add_argument('--prime',type=int,default=0);a=ap.parse_args()
    assert a.prime==0 or a.prime>7
    source=HERE/'prior'/'runs'/'J_L11.json.gz';raw=source.read_bytes();source_hash=hashlib.sha256(raw).hexdigest()
    data=json.loads(gzip.decompress(raw));rss_check()
    names=list(LINES) if a.line=='all' else [a.line]
    reports=[run_line(data,source_hash,line,a.prime) for line in names]
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    path=HERE/'runs'/f'guard11_summary_{a.line}_p{a.prime}.json'
    path.write_text(json.dumps({'updated':stamp+' by X41 (Codex)','reports':reports},indent=2)+'\n')
    print('COMPLETE',len(reports),'LINES','MAXRSS_KB',rss_check(),'SUMMARY',str(path.relative_to(ROOT)),flush=True)


if __name__=='__main__':main()
