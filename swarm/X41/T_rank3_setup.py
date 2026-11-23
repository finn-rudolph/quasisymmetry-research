# Last updated 2026-11-22 23:33 by X41 (Codex), moving-family assistant
"""Exact cubic companion and forced-offset chart; monitored light algebra.

All coefficient divisions are tracked through Lambda and Norm(Q). A resource
interruption retains the completed core and is scheduling only.
"""
import argparse,gzip,hashlib,json,subprocess,time
from pathlib import Path
from flint import fmpq,fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
from constructed_norm_integer import save

HERE=Path(__file__).resolve().parent

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--seconds',type=int,default=10600);ap.add_argument('--rss-kb',type=int,default=200000);args=ap.parse_args();start=time.monotonic()
    paths=[HERE/'runs'/x for x in ['scaled_offset_T_compact.json.gz','scaled_offset_T_compact_row0.json.gz','scaled_offset_T_norm_J.json.gz','scaled_offset_T_norm_V.json.gz','scaled_offset_T_norm_L.json.gz']]
    model,row0,nj,nv,nl=[json.loads(gzip.decompress(p.read_bytes())) for p in paths]
    names=model['names'];ctx=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);b,r,z=ctx.gens();P=parse(model['P'],ctx,names)
    Q=parse(row0['delta_coefficients'][2],ctx,names);L=parse(row0['delta_coefficients'][1],ctx,names);Lambda=parse(model['P_leading_coefficient'],ctx,names)
    qfactor=nj['Q_factorization'];check=ctx.constant(fmpq(qfactor['unit']));NQ=ctx.constant(fmpq(qfactor['unit']))**3
    for ftext,exponent in qfactor['factors']:
        f=parse(ftext,ctx,names);check*=f**exponent
        if f.degrees()[0]==0:factor_norm=f**3
        elif f==parse(nj['target'],ctx,names):factor_norm=parse(nj['norm'],ctx,names)
        elif f==parse(nv['target'],ctx,names):factor_norm=parse(nv['norm'],ctx,names)
        else:raise AssertionError('Unrecorded nonconstant Q factor')
        NQ*=factor_norm**exponent
    assert check==Q
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    core=HERE/'runs/T_rank3_core.singcert';forced=HERE/'runs/T_rank3_forced.singcert'
    for path in [core,forced]:
        if path.exists():path.unlink()
    head=f'// Last updated {stamp} by X41 (Codex)\nring rt=(0,r,z),(b),dp;\nshort=0;\n'
    head+='poly PP='+model['P']+';\nnumber Lambda=leadcoef(PP);\nideal BP=PP/Lambda;attrib(BP,"isSB",1);\n'
    head+='poly LL='+str(L)+';\npoly Qpoly='+str(Q)+';\nideal Pi='+','.join(model['direction'])+';\n'
    head+='number q='+model['q']+';\nnumber CT='+model['C']+';\nnumber NQ='+str(NQ)+';\n'
    head+='proc multiplication(poly ff){matrix MM[3][3];ideal BB=1,b,b^2;int ii,jj;poly gg;for(ii=1;ii<=3;ii++){gg=reduce(ff*BB[ii],BP);while(gg!=0){for(jj=1;jj<=3;jj++){if(leadmonom(gg)==BB[jj]){MM[jj,ii]=leadcoef(gg);}}gg=gg-lead(gg);}}return(MM);}\n'
    core.write_text(head)
    code=head+'matrix MB=multiplication(b);matrix ML=multiplication(LL);matrix MQ=multiplication(Qpoly);\n'
    code+='matrix MP0=multiplication(Pi[1]);matrix MP1=multiplication(Pi[2]);matrix MP2=multiplication(Pi[3]);\n'
    code+='matrix eye[3][3];int i,j;for(i=1;i<=3;i++){eye[i,i]=1;}\n'
    code+='if(size(ideal(MQ*ML-ML*MQ))!=0){ERROR("COMMUTATOR_FAILURE");}\n'
    for name in ['MB','ML','MQ','MP0','MP1','MP2']:
        code+='write("'+str(core)+'","matrix '+name+'[3][3]="+string('+name+')+";");\n'
    code+='print("CORE_SAVED");\n'
    code+='matrix adjQ[3][3]=MQ[2,2]*MQ[3,3]-MQ[2,3]*MQ[3,2],MQ[1,3]*MQ[3,2]-MQ[1,2]*MQ[3,3],MQ[1,2]*MQ[2,3]-MQ[1,3]*MQ[2,2],MQ[2,3]*MQ[3,1]-MQ[2,1]*MQ[3,3],MQ[1,1]*MQ[3,3]-MQ[1,3]*MQ[3,1],MQ[1,3]*MQ[2,1]-MQ[1,1]*MQ[2,3],MQ[2,1]*MQ[3,2]-MQ[2,2]*MQ[3,1],MQ[1,2]*MQ[3,1]-MQ[1,1]*MQ[3,2],MQ[1,1]*MQ[2,2]-MQ[1,2]*MQ[2,1];\n'
    code+='number normQ=NQ/Lambda^5;\nif(size(ideal(MQ*adjQ-normQ*eye))!=0){ERROR("Q_NORM_ADJUGATE_FAILURE");}\n'
    code+='poly invQ=(adjQ[1,1]+b*adjQ[2,1]+b^2*adjQ[3,1])/normQ;\nif(reduce(Qpoly*invQ-1,BP)!=0){ERROR("Q_INVERSE_FAILURE");}\n'
    code+='poly delta=reduce(-LL*invQ,BP);if(reduce(Qpoly*delta+LL,BP)!=0){ERROR("SCALAR_FAILURE");}\n'
    code+='ideal offsets;for(i=1;i<=3;i++){offsets[i]=reduce(delta*Pi[i],BP);}\n'
    code+='write("'+str(forced)+'","// Last updated '+stamp+' by X41 (Codex)");\n'
    for kind,name in [('poly','invQ'),('poly','delta'),('ideal','offsets')]:
        code+='write("'+str(forced)+'","'+kind+' '+name+'="+string('+name+')+";");\n'
    code+='print("FORCED_SCALAR_AND_OFFSETS_SAVED");print("PASS exact cubic chart");quit;\n'
    script=HERE/'runs/T_rank3_setup.sing';script.write_text(code);log=HERE/'runs/T_rank3_setup.solver.txt'
    peak=0;reason=None
    with log.open('w') as out:
        child=subprocess.Popen(['Singular','-q',str(script)],stdout=out,stderr=subprocess.STDOUT)
        while child.poll() is None:
            try:
                current=int(next(s.split()[1] for s in Path(f'/proc/{child.pid}/status').read_text().splitlines() if s.startswith('VmRSS:')));peak=max(peak,current)
            except (OSError,StopIteration):current=0
            if current>args.rss_kb:reason='light RSS scheduling scope'
            if time.monotonic()-start>args.seconds:reason='scheduled runtime'
            if reason:child.terminate();child.wait();break
            time.sleep(.05)
    transcript=log.read_text();completed=child.returncode==0 and 'PASS exact cubic chart' in transcript and not any(s.lstrip().startswith('?') for s in transcript.splitlines())
    artifacts={}
    for path in [core,forced,script]:
        if path.exists():
            data=path.read_bytes();artifacts[path.name]={'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()}
            if len(data)>1800000:
                packstem=path.with_name(path.stem+'_program') if path==script else path.with_suffix('')
                packed=save(packstem,{'updated':stamp,'singular_source':data.decode(),'source_sha256':hashlib.sha256(data).hexdigest()});path.unlink();artifacts[path.name]['packed']=packed
    result={'updated':stamp+' by X41 (Codex)','completed':completed,'interruption_reason':reason,'returncode':child.returncode,'seconds':time.monotonic()-start,'child_peak_rss_kb':peak,
            'source_hashes':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},'artifacts':artifacts,
            'P':str(P),'Lambda':str(Lambda),'Q':str(Q),'L':str(L),'resultant_P_Q':str(NQ),
            'chart_ledger':'Finitefreecubic: q*Lambda!=0. Forcedscalar: NormQ!=0. Nonzerooffset/actualoldkernelchart additionally use NormL andNormPiU units or retain root-specific tests. All complements remain separate.',
            'scope':'Exact forced chart construction only; all44 original residuals still must be imposed. An interruption is not a mathematical result.'}
    save(HERE/'runs/T_rank3_setup',result)
    print('SETUP',completed,'seconds',round(result['seconds'],3),'child_rss_kb',peak,'reason',reason,'artifacts',{k:v['bytes'] for k,v in artifacts.items()},flush=True)
    if not completed:raise SystemExit(2)

if __name__=='__main__':main()
