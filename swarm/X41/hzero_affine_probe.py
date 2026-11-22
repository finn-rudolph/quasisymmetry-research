# Last updated 2026-11-22 17:17 by X41 (Codex), parameter-input assistant
"""Unconditional tau-unit background pivots on the ORIGINAL h=0 chart.
No additional parameter guard, no low-normal candidate, and no solver.
"""
import gzip,hashlib,json,resource,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from schur import parse_generic,primitive
from affine_reduce import clear_substitution

HERE=Path(__file__).resolve().parent


def main():
    start=time.monotonic();source=HERE/'runs'/'guard11_hzero.json.gz';raw=source.read_bytes();data=json.loads(gzip.decompress(raw))
    names=['tau','S','N']+data['par'][1:]
    ctx=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);gen=dict(zip(names,ctx.gens()));zero=ctx.constant(0)
    parse=lambda s:parse_generic(s,ctx,names)
    rows=[];pivots=[];normalizations=[]
    def clean(f):
        if not f:return f
        power=min(int(m[0]) for m in f.to_dict())
        original=f
        if power:f=f/gen['tau']**power
        f=primitive(f);factor=original/f
        assert not any(factor.degrees()[1:]) and len(factor)==1
        normalizations.append(str(factor));return f
    for row in data['residual']:
        f=parse(row['r'].get('s0','0'))+parse(row['r'].get('s1v','0'))*gen['S']+parse(row['r'].get('ni2','0'))*gen['N']
        rows.append({'stage':row['st'],'label':row['lab'],'f':clean(f)})
    for n in ('a4v','a5v','a6v','a7v'):
        j=names.index(n);options=[]
        for i,row in enumerate(rows):
            f=row['f']
            if not f or f.degrees()[j]!=1:continue
            c=f.derivative(j)
            if len(c)!=1 or any(c.degrees()[1:]):continue
            b=f-c*gen[n]
            options.append(((row['stage'],len(b),int(c.total_degree())),i,c,b))
        if not options:print('NO TAU_UNIT_PIVOT',n,flush=True);break
        _,i,c,b=min(options,key=lambda x:x[0]);row=rows.pop(i)
        pivots.append({'variable':n,'stage':row['stage'],'label':row['label'],'coefficient':str(c),'constant':str(b)})
        print('PIVOT',n,'ROW',row['label'],'COEFFICIENT',c,'RHS_TERMS',len(b),flush=True)
        for row in rows:row['f']=clean(clear_substitution(row['f'],j,c,b,ctx))
        rows=[r for r in rows if r['f']]
        rss=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        print('AFTER',n,'ROWS',len(rows),'TERMS',sum(len(r['f']) for r in rows),'MAXRSS_KB',rss,
              'SECONDS',round(time.monotonic()-start,3),flush=True)
        if rss>200000:raise RuntimeError('LIGHT_MEMORY_LIMIT; preserve formulation and escalate')
    unique={}
    for row in rows:unique.setdefault(str(row['f']),[]).append([row['stage'],row['label']])
    equations=[{'labels':labs,'polynomial':text} for text,labs in unique.items()]
    parameter_rows=[];linear_rows=[]
    for text,labs in unique.items():
        f=parse(text)
        if not any(f.degrees()[1:]):parameter_rows.append({'labels':labs,'polynomial':text})
        # Total degree in low normal variables, independent of backgrounds.
        degree=max(int(m[1]+m[2]) for m in f.to_dict())
        if degree<=1:linear_rows.append({'labels':labs,'polynomial':text})
    active=[n for i,n in enumerate(names) if any(r['f'].degrees()[i] for r in rows)]
    print('FINAL DISTINCT',len(equations),'ACTIVE',active,'PARAMETER_ROWS',len(parameter_rows),'LOW_NORMAL_LINEAR_ROWS',len(linear_rows),flush=True)
    for row in parameter_rows:print('PARAMETER_CONSEQUENCE',row,flush=True)
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    output={'updated':stamp+' by X41 (Codex)','source_sha256':hashlib.sha256(raw).hexdigest(),'names':names,
      'normal_variables':{'S':'v_s1v','N':'v_ni2'},'guard':'tau!=0','pivots':pivots,'normalizations':normalizations,
      'rows':equations,'parameter_rows':parameter_rows,'low_normal_linear_rows':linear_rows,
      'free_directions':['a8v','ni8 with reconstruction'],
      'scope':'Unconditional normalized original-J11 h=0 system, equivalent after only tau-unit background pivots. Homogeneous tail kernel and normalized existence remain distinct.'}
    packed=gzip.compress((json.dumps(output,separators=(',',':'))+'\n').encode(),mtime=0)
    assert len(packed)<1900000;target=HERE/'runs'/'hzero_affine_probe.json.gz';target.write_bytes(packed)
    print('DONE BYTES',len(packed),'SECONDS',round(time.monotonic()-start,3),'MAXRSS_KB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
          'SHA256',hashlib.sha256(packed).hexdigest(),flush=True)


if __name__=='__main__':main()
