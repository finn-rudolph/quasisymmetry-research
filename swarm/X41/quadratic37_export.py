# Last updated 2026-11-22 17:20 by X41 (Codex), moving-family assistant
"""Targeted two-exporter quadratic data, preserving raw row normalization.

Full fixed-parameter build supplies J,Da,Q. Directional h/g builds use the
identical c-jet pivots and no primitive row rescaling, in F37[t]/(t^3).
No Groebner computation. Resource interruption is a scheduling event only.
"""
import argparse,gzip,hashlib,json,resource,subprocess,sys,time
from fractions import Fraction
from pathlib import Path
HERE=Path(__file__).resolve().parent;ROOT=HERE.parent.parent;P=37
sys.path.insert(0,str(ROOT/'swarm/M31'));import qexp
sys.path.insert(0,str(ROOT/'swarm/M50'));from e50 import Exporter,cjet_names,cjet_stage
SEED=json.loads((HERE/'runs/positive37_control.json').read_text())
COLS=['s0']+[f's{i}v' for i in range(1,8)]+[f'nr{i}' for i in range(2,9)]+[f'ni{i}' for i in range(2,9)]
AV=[f'a{i}v' for i in range(2,8)]

def modq(c):
    f=Fraction(str(c));assert f.denominator%P,('BAD37 coefficient',str(c))
    return f.numerator*pow(f.denominator,-1,P)%P

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--engine',choices=['q','e'],required=True)
    ap.add_argument('--mode',choices=['full','h','g'],default='full');a=ap.parse_args()
    started=time.time();direction=a.mode!='full';fullpath=HERE/'runs'/f'quadratic37_{a.engine}_full.json'
    template=json.loads(fullpath.read_text())['template'] if direction else {}
    def check(where):
        rss=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss;elapsed=time.time()-started
        print('PROGRESS',where,'seconds',round(elapsed,3),'rss_kb',rss,flush=True)
        # Parent authorized the measured short350MB build on2026-11-22 17:20.
        if rss>819200 or elapsed>60:
            raise RuntimeError('SCHEDULING INTERRUPTION: export exceeded authorized light envelope; retain log and escalate, no mathematical result')
    if a.engine=='q':
        E=qexp.QEng(11,'1','19','sym',verbose=False);sname='s0';const=E.c
    else:
        E=Exporter(11,line=((1,19,0),(0,0,1)),p=P,verbose=False);sname='t';const=E.const
    t=E.gen[sname];ti=E.names.index(sname);one=const(1);zero=const(0)
    enginecols=[sname if n=='s0' else n for n in COLS]
    for name in list(E.gen):
        if name.startswith('a') and name.endswith('v'):
            if direction or name not in AV:E.gen[name]=const(SEED['point'].get(name,0))
        if name.startswith('nr') or name.startswith('ni') or (name.startswith('s') and name.endswith('v')):
            if direction:E.gen[name]=t*SEED['normal'].get(name,0)
            elif name not in COLS:E.gen[name]=zero
    if direction:
        E.h0=const(1)+(t if a.mode=='h' else zero)
        E.g0=const(19)+(t if a.mode=='g' else zero)
        E.s0=t
        if a.engine=='q':
            E.a1=E.g0*const(Fraction(1,2))-2*E.h0+2*t
            E.pim=E.h0-E.g0*const(Fraction(1,2))-2*t
    def trunc(f):
        if not direction:return f
        return E.ctx.from_dict({m:c for m,c in f.to_dict().items() if m[ti]<=2})
    def inverse(cf):
        cf=trunc(cf)
        if not direction:
            assert cf.is_constant();c=cf.leading_coefficient();assert modq(c)
            return const(Fraction(1,1)/Fraction(str(c)))
        coeff=[0,0,0]
        for m,c in cf.to_dict().items():
            assert all(not v or j==ti for j,v in enumerate(m)),('non-t pivot',str(cf))
            coeff[m[ti]]=modq(c)
        c0,c1,c2=coeff;assert c0;v=pow(c0,-1,P)
        # In the Q engine these integer representatives are inverses modulo37,
        # sufficient because this entire directional control is overF37.
        return const(v)+t*const(-c1*v*v%P)+t*t*const((c1*c1*v**3-c2*v*v)%P)
    def reduce(f):
        f=trunc(f)
        if direction and a.engine=='q':
            return E.ctx.from_dict({m:qexp.Qf(modq(c)) for m,c in f.to_dict().items() if modq(c)})
        return f
    records=[];pivot_audit=[]
    def stage_eliminate(w,raw,unknowns):
        spec=template.get(str(w))
        if direction:
            eqs={lab:reduce(raw.get(lab,zero)) for lab in spec['labels']}
            assert unknowns==spec['unknowns']
        else:
            degree=w-4
            labs=['%s[%d,%d,%d]'%(nm,i,j,degree-i-j)
                  for nm in ['T','D'] for i in range(degree+1) for j in range(degree-i+1)
                  if (degree-i)%2==1]
            assert set(raw)<=set(labs)
            eqs={lab:reduce(raw.get(lab,zero)) for lab in labs}
        original_labels=list(eqs);solved={};pivots=[]
        for k,u in enumerate(unknowns):
            iu=E.names.index(u)
            if direction:lab=spec['pivots'][k]['label']
            else:
                options=[]
                for lab,f in eqs.items():
                    if f and f.degrees()[iu]==1:
                        cf=f.derivative(iu)
                        if cf.is_constant() and modq(cf.leading_coefficient()):options.append((len(f),lab))
                assert options,('no unit cjet pivot',w,u)
                lab=min(options)[1]
            f=eqs.pop(lab);cf=reduce(f.derivative(iu));inv=inverse(cf)
            assert not reduce(cf*inv-one)
            expr=reduce((E.gen[u]*cf-f)*inv)
            for lab2,f2 in list(eqs.items()):
                if f2 and f2.degrees()[iu]>0:
                    assert f2.degrees()[iu]==1
                    cf2=reduce(f2.derivative(iu));eqs[lab2]=reduce(f2-cf2*E.gen[u]+cf2*expr)
            for n,f2 in list(solved.items()):
                if f2 and f2.degrees()[iu]>0:
                    assert f2.degrees()[iu]==1
                    cf2=reduce(f2.derivative(iu));solved[n]=reduce(f2-cf2*E.gen[u]+cf2*expr)
            solved[u]=expr;pivots.append({'variable':u,'label':lab,'coefficient':str(cf)})
            pivot_audit.append({'stage':w,'variable':u,'coefficient':str(cf),'inverse_checked':True})
        if not direction:template[str(w)]={'labels':original_labels,'unknowns':unknowns,'pivots':pivots,'survivors':list(eqs)}
        else:assert list(eqs)==spec['survivors']
        return solved,[(w,lab,reduce(f)) for lab,f in eqs.items()]
    if a.engine=='q':
        for w in range(5,12):
            chi,ls=E.chi_at_stage(w);res=E.fields(chi);raw={}
            for nm in ['T','D']:
                ser,N=res[nm];assert N==w-4
                for key in sorted(ser):
                    if sum(key)==w-4:raw['%s[%d,%d,%d]'%((nm,)+key)]=reduce(ser[key])
            unknowns=[]
            for m in range(w if w%2 else w-1,4,-2):unknowns.extend([f'cr{m}_{w-m}',f'ci{m}_{w-m}'])
            solved,rows=stage_eliminate(w,raw,unknowns);E.val.update(solved);records.extend(rows)
            check('Q stage'+str(w))
    else:
        raw=E.raw();check('E raw');solved={}
        for w in range(5,12):
            source=dict(raw[w])
            if solved:
                imgs=[solved.get(n,E.ctx.gens()[i]) for i,n in enumerate(E.names)]
                source={lab:reduce(f.compose(*imgs)) for lab,f in source.items()}
            unknowns=[n for n in cjet_names(11) if cjet_stage(n)==w]
            news,rows=stage_eliminate(w,source,unknowns)
            if news:
                imgs=[news.get(n,E.ctx.gens()[i]) for i,n in enumerate(E.names)]
                solved={n:reduce(f.compose(*imgs)) for n,f in solved.items()}
            solved.update(news);records.extend(rows);check('E stage'+str(w))
    labels=[(w,lab) for w,lab,f in records];coefficient_count=0
    if direction:
        values=[]
        for w,lab,f in records:
            cs=[0,0,0]
            for m,c in f.to_dict().items():
                assert all(not e or j==ti for j,e in enumerate(m)),('uneliminated variable',w,lab)
                cs[m[ti]]=modq(c);coefficient_count+=1
            assert cs[:2]==[0,0],('constant/linear curve residual',w,lab,cs)
            values.append(cs[2])
        payload={'curve_quadratic':values}
    else:
        ni=[E.names.index(n) for n in enginecols];ai=[E.names.index(n) for n in AV]
        point=[SEED['point'][n] for n in AV];v=[SEED['normal'][n] for n in COLS]
        J=[];Da=[];b=[]
        for w,lab,f in records:
            jr=[0]*len(COLS);dr=[0]*len(AV);qq=0
            for m,cc in f.to_dict().items():
                coefficient_count+=1;c=modq(cc);nd=sum(m[i] for i in ni)
                assert sum(m)==nd+sum(m[i] for i in ai),('unexpected variable',w,lab)
                assert nd>=1,('not symmetric',w,lab)
                if nd>2:continue
                aa=[m[i] for i in ai];xx=[m[i] for i in ni]
                base=c
                for x,e in zip(point,aa):base=base*pow(x,e,P)%P
                if nd==1:
                    k=next(k for k,e in enumerate(xx) if e);jr[k]=(jr[k]+base)%P
                    for j,e in enumerate(aa):
                        if e:
                            z=c*e*v[k]%P
                            for l,(x,ee) in enumerate(zip(point,aa)):z=z*pow(x,ee-int(l==j),P)%P
                            dr[j]=(dr[j]+z)%P
                else:
                    for x,e in zip(v,xx):base=base*pow(x,e,P)%P
                    qq=(qq+base)%P
            assert sum(x*y for x,y in zip(jr,v))%P==0,('Jv',w,lab)
            J.append(jr);Da.append(dr);b.append(qq)
        payload={'J':J,'Da':Da,'Q':b}
    check('done');stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    out={'updated':stamp+' by X41 (Codex)','engine':a.engine,'mode':a.mode,'p':P,'seed':SEED['point'],
         'normal':SEED['normal'],'columns':COLS,'background_columns':AV,'labels':labels,'template':template,
         'pivot_audit':pivot_audit,'coefficient_count':coefficient_count,'coefficient_denominator37_failures':0,
         'normalization':'Raw conditions; no primitive row normalization. Directional builds replay the full-build pivot labels.',
         'elapsed_seconds':time.time()-started,'rss_kb':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,**payload}
    dest=HERE/'runs'/f'quadratic37_{a.engine}_{a.mode}.json';dest.write_text(json.dumps(out,indent=2,default=int)+'\n')
    print('DONE',dest.name,'rows',len(labels),'bytes',dest.stat().st_size,flush=True)

if __name__=='__main__':main()
