# Last updated 2026-11-22 16:27 by X41 (Codex), moving-family assistant
"""Light fixed-pair calibration of generic low-normal formulas.
All parameter-slice GB outputs remain CLAIMs; no generic inference is made.
The 30s cap is a lightweight scheduling guard: exceeding it escalates to root.
"""
import gzip,hashlib,json,subprocess,time
from fractions import Fraction
from pathlib import Path
from flint import fmpq,fmpq_mpoly_ctx,Ordering
from qslib import msolve
from bounded_inverse import parse_specialized
HERE=Path(__file__).resolve().parent

def main():
    source=HERE/'runs'/'reduced_L11.json.gz'
    data=json.loads(gzip.decompress(source.read_bytes()))
    names=['vs1','vr2','vr3']+data['par'][2:7]
    assert names==['vs1','vr2','vr3','a2v','a3v','a4v','a5v','a6v']
    ctx=fmpq_mpoly_ctx.get(names,ordering=Ordering.degrevlex);gen=ctx.gens()
    pairs=[(1,3),(1,5),(1,7),(2,3),(2,5),(2,7),(2,9),(3,4),
           (3,7),(3,11),(4,3),(4,5),(-1,5),(-2,3),('1/2',3),('3/2',5)]
    results=[];started=time.time()
    for h,g in pairs:
        h,g=Fraction(h),Fraction(g)
        assert all(parse_specialized(s,ctx,names,h,g) for s in data['guards'])
        polys=[]
        for row in data['residual']:
            if row['st']>10:continue
            fs=[parse_specialized(row['r'].get(v,'0'),ctx,names,h,g) for v in ['s1v','nr2','nr3','s0']]
            f=fs[3]+sum((fs[i]*gen[i] for i in range(3)),ctx.constant(0))
            if f:polys.append(f)
        tag=f'moving_h{str(h).replace("-","m").replace("/","o")}_g{str(g).replace("-","m").replace("/","o")}'
        base=HERE/'runs'/tag
        inp=msolve.write_input(str(base)+'.ms',polys,0,names)
        run=msolve.run_msolve(str(base)+'.ms',str(base)+'.answer.txt',timeout=30,mode='g2',threads=1,max_pairs=300)
        entry={'h':str(h),'g':str(g),'input_sha256':inp.sha256,'seconds':run.seconds,'maxrss_kb':run.max_rss_kb,'solver_ok':run.answer.ok}
        if not run.answer.ok or run.max_rss_kb>102400:
            entry['scheduling_escalation']=run.answer.reason if not run.answer.ok else 'slice exceeded lightweight100MiB threshold'
            results.append(entry);print('ESCALATE',entry,flush=True);break
        a=run.answer;entry['vdim']=a.vdim();entry['unit']=a.is_unit
        answer_path=Path(str(base)+'.answer.txt');entry['answer_sha256']=hashlib.sha256(answer_path.read_bytes()).hexdigest()
        linear={}
        for s in a.basis:
            f=parse_specialized(s,ctx,names,h,g)
            if f.total_degree()!=1:continue
            terms=f.to_dict()
            normal=[j for j in range(3) if any(m[j] for m in terms)]
            if len(normal)!=1:continue
            j=normal[0];unit=[0]*len(names);unit[j]=1;c=terms[tuple(unit)]
            f=f/c
            linear[names[j]]=str(f)
        entry['linear_rows']=linear
        if set(linear)==set(names[:3]):
            vs=parse_specialized(linear['vs1'],ctx,names,h,g)
            vr2=parse_specialized(linear['vr2'],ctx,names,h,g)
            c=(8*h**3-14*h*h*g+g**3+8*h-6*g)/g
            entry['vr2_candidate']=vr2==gen[1]-ctx.constant(fmpq(str((g-4*h)/2)))
            entry['vs1_candidate']=vs==gen[0]-8*gen[3]/ctx.constant(fmpq(str(g)))-ctx.constant(fmpq(str(c)))
            vr3=parse_specialized(linear['vr3'],ctx,names,h,g)
            slope=2*(g-4*h)/g
            residual=vr3-gen[2]+ctx.constant(fmpq(str(slope)))*gen[3]
            entry['vr3_slope_candidate']=residual.is_constant()
            if residual.is_constant():
                coeff=residual.to_dict().get(tuple([0]*len(names)),0)
                entry['vr3_constant']=str(-coeff)
            # Stage5 pivot reconstructs ni2 from these certified slice linear rows.
            vals={'s0':ctx.constant(1),'s1v':gen[0]-vs,'nr2':gen[1]-vr2}
            pivot=next(row for n,row in data['pivots'] if n=='ni2')
            assert set(pivot['r'])<=set(vals)|{'ni2'}
            num=sum((parse_specialized(s,ctx,names,h,g)*vals[n] for n,s in pivot['r'].items() if n!='ni2'),ctx.constant(0))
            den=parse_specialized(pivot['r']['ni2'],ctx,names,h,g)
            assert den.is_constant()
            vi=-num/den
            expected=ctx.constant(fmpq(str(h*h-2*h*g+g*g/2+1)))-vals['s1v']
            entry['vni2_candidate']=vi==expected
        results.append(entry)
        print('SLICE',h,g,'vdim',entry['vdim'],'sec',round(run.seconds,3),'rss',run.max_rss_kb,
              'checks',[entry.get(k) for k in ['vr2_candidate','vs1_candidate','vr3_slope_candidate','vni2_candidate']],
              'nr3const',entry.get('vr3_constant'),flush=True)
        # Full GB is regenerable. Preserve only its content hash and small extracted data.
        answer_path.unlink();Path(str(base)+'.ms').unlink()
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    out={'updated':stamp+' by X41 (Codex)','source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
         'evidence':'CLAIM: exact-rational solver outputs on listed fixed pairs only','results':results}
    dest=HERE/'runs'/'moving_family.json';dest.write_text(json.dumps(out,indent=2)+'\n')
    print('DONE',len(results),'slices elapsed',round(time.time()-started,3),'json_sha256',hashlib.sha256(dest.read_bytes()).hexdigest(),flush=True)
if __name__=='__main__':main()
