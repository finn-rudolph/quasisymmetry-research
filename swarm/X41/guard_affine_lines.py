# Last updated 2026-11-22 17:44 by X41 (Codex), independent assistant
"""Tau-unit background reductions of ORIGINAL normalized guard-line systems.
No low-normal formulas, generic-chart specialization or Groebner solver.
"""
import argparse,gzip,hashlib,json,resource,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from schur import parse_generic,primitive
from affine_reduce import clear_substitution

HERE=Path(__file__).resolve().parent

def one(line):
    start=time.monotonic();source=HERE/'runs'/('guard11_'+line+'.json.gz');raw=source.read_bytes();d=json.loads(gzip.decompress(raw))
    names=['tau']+['u_'+n for n in d['active_remaining_normals']]+d['par'][1:]
    ctx=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);gens=dict(zip(names,ctx.gens()));parse=lambda s:parse_generic(s,ctx,names)
    rows=[];pivots=[];normalizations=[]
    def clean(f):
        if not f:return f
        original=f;power=min(int(m[0]) for m in f.to_dict())
        if power:f=f/gens['tau']**power
        f=primitive(f);factor=original/f;assert len(factor)==1 and not any(factor.degrees()[1:])
        normalizations.append(str(factor));return f
    for row in d['residual']:
        f=ctx.constant(0)
        for normal,value in row['r'].items():f+=parse(value)*(1 if normal=='s0' else gens['u_'+normal])
        rows.append({'stage':row['st'],'label':row['lab'],'f':clean(f)})
    for name in ('a4v','a5v','a6v','a7v'):
        j=names.index(name);options=[]
        for i,row in enumerate(rows):
            f=row['f']
            if not f or f.degrees()[j]!=1:continue
            c=f.derivative(j)
            if len(c)!=1 or any(c.degrees()[1:]):continue
            b=f-c*gens[name];options.append(((row['stage'],len(b),int(c.total_degree())),i,c,b))
        if not options:print('NO_TAU_UNIT_PIVOT',line,name,flush=True);continue
        _,i,c,b=min(options,key=lambda item:item[0]);row=rows.pop(i)
        pivots.append({'variable':name,'stage':row['stage'],'label':row['label'],'coefficient':str(c),'constant':str(b)})
        for row in rows:row['f']=clean(clear_substitution(row['f'],j,c,b,ctx))
        rows=[row for row in rows if row['f']]
        print('PIVOT',line,name,'COEFFICIENT',c,'ROWS',len(rows),'TERMS',sum(len(row['f']) for row in rows),
          'SECONDS',round(time.monotonic()-start,3),'MAXRSS_KB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
        if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>200000:raise RuntimeError('LIGHT_MEMORY_LIMIT; preserve exact formulation and escalate')
    unique={}
    for row in rows:unique.setdefault(str(row['f']),[]).append([row['stage'],row['label']])
    active=[n for j,n in enumerate(names) if any(row['f'].degrees()[j] for row in rows)]
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    out={'updated':stamp+' by X41 (Codex)','source':'swarm/X41/runs/'+source.name,'source_sha256':hashlib.sha256(raw).hexdigest(),
      'line':line,'names':names,'active_variables':active,'parameterization':d['parameterization'],'normalization':'v_s0=1',
      'guard':'tau!=0','pivots':pivots,'normalizations':normalizations,
      'rows':[{'labels':labs,'polynomial':text} for text,labs in unique.items()],
      'original_invisible_normal_columns':d['original_invisible_normal_columns'],
      'free_after_normal_elimination':d['free_after_elimination'],
      'free_directions':[n for n in names if n not in active and n not in [p['variable'] for p in pivots]],
      'scope':'Unconditional normalized original-J11 guard-line existence equivalent after tau-unit background pivots. All free normal/background coordinates remain available in the saved reconstruction.'}
    packed=gzip.compress((json.dumps(out,separators=(',',':'))+'\n').encode(),mtime=0);assert len(packed)<1900000
    target=HERE/'runs'/('guard_affine_'+line+'.json.gz');target.write_bytes(packed)
    print('DONE',line,'ROWS',len(unique),'ACTIVE',active,'BYTES',len(packed),'SHA256',hashlib.sha256(packed).hexdigest(),flush=True)

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--line',choices=('all','g_m16','g_m8','g_2','g_8'),default='all');a=ap.parse_args()
    for line in ('g_m16','g_m8','g_2','g_8') if a.line=='all' else (a.line,):one(line)

if __name__=='__main__':main()
