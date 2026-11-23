# Last updated 2026-11-22 20:10 by X41 (Codex), independent assistant
"""Independent modular GB/property checks of returned plane bases; no new GB.
Two-variable adjacent S-pairs suffice by the chain criterion. Coordinate
leading monomials are pairwise coprime and coprime to every parameter LM.
Only source->returned-ideal inclusion is certified, not reverse membership.
"""
import argparse,hashlib,json,os,re,signal,subprocess,time
from pathlib import Path
from qslib.msolve import read_answer,parse_input,parse_polynomial,vdim
from check_exceptional_lines import arithmetic_parts
from singular_log_audit import fatal_messages
import affine_gb as artifacts

HERE=Path(__file__).resolve().parent;ROOT=HERE.parent.parent
def monomial(m,names):return '*'.join(n+('^'+str(e) if e!=1 else '') for n,e in zip(names,m) if e) or '1'
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--prime',type=int,choices=(65521,65519),required=True);ap.add_argument('--seconds',type=int,default=300);a=ap.parse_args()
    p=a.prime;stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip();base=HERE/'runs'/('plane_basis_check_p'+str(p))
    sources={};parsed={};allpolys=[];blocks={}
    for model in ('regular','candidate'):
        answerpath=ROOT/'rounds'/'R10'/'cluster_out'/('X41_sigma11_'+model+'_plane')/(model+'11_p'+str(p)+'.answer.txt')
        inputpath=(HERE/'cluster'/'inputs' if model=='regular' else HERE/'runs')/(model+'11_p'+str(p)+'.ms')
        answer=read_answer(answerpath,mode='g2');assert answer.ok and answer.status=='basis' and answer.char==p
        inp=parse_input(inputpath.read_text());assert inp.report.ok and inp.char==p and inp.variables==answer.variables
        meta=json.loads(inputpath.with_suffix('.meta.json').read_text());assert meta['input_sha256']==artifacts.sha(inputpath)
        clusterlogs=list(answerpath.parent.glob('X41_*.txt'))
        assert any(artifacts.sha(inputpath) in q.read_text() for q in clusterlogs),'local input hash absent from cluster logs'
        basis=list(answer.basis);n=len(answer.elimination_ideal());assert len(basis)==59 and n==56
        assert answer.variables==('zinv','a2v','a3v','h0','g0') and answer.eliminated==3
        if model=='candidate':assert tuple(basis[:58])==parsed['regular'][0].basis[:58]
        sourcepolys=[]
        for f in inp.polys:
            terms=[]
            for m,co in f.items():
                co=int(co)%p
                if co:terms.append(str(co)+('*'+monomial(m,inp.variables) if any(m) else ''))
            sourcepolys.append('+'.join(terms))
        indices=[]
        for polys in (basis,sourcepolys):
            low=len(allpolys)+1;allpolys+=polys;indices.append((low,len(allpolys)))
        blocks[model]=indices;parsed[model]=(answer,inp)
        for path in (answerpath,inputpath):sources[artifacts.ref(path)]=artifacts.sha(path)
    chunks=arithmetic_parts(base,allpolys,stamp)
    lines=['// Last updated '+stamp+' by X41 (Codex)','short=0;ring R='+str(p)+',(zinv,a2v,a3v,h0,g0),(dp(3),dp(2));ideal I;']
    lines+=['execute(read("'+artifacts.ref(path)+'"));' for path in chunks]
    for model,name in [('regular','G'),('candidate','C')]:
        (lo,hi),(ilo,ihi)=blocks[model]
        lines += ['ideal '+name+'='+','.join('I['+str(i)+']' for i in range(lo,hi+1))+';',
          'ideal Src'+name+'='+','.join('I['+str(i)+']' for i in range(ilo,ihi+1))+';',
          'attrib('+name+',"isSB",1);']
    answer=parsed['regular'][0];names=answer.variables;LM=[]
    for i,text in enumerate(answer.leading_monomials()):
        m=next(iter(parse_polynomial(text,names)));LM.append(m)
        lines+=['if(leadmonom(G['+str(i+1)+'])!='+monomial(m,names)+' || leadcoef(G['+str(i+1)+'])!=1){ERROR("LEADING_TERM_FAILED");}']
    for j,name in [(56,'a3v'),(57,'a2v'),(58,'zinv')]:
        m=tuple(int(n==name) for n in names);assert LM[j]==m
        for co,mon in [(c,m) for m,c in parse_polynomial(answer.basis[j],names).items()]:
            assert mon==m or not any(mon[:3])
    order=sorted(range(56),key=lambda i:LM[i][3]);assert all(LM[order[i]][4]>LM[order[i+1]][4] for i in range(55))
    for left,right in zip(order,order[1:]):
        lcm=tuple(max(x,y) for x,y in zip(LM[left],LM[right]));m0=tuple(x-y for x,y in zip(lcm,LM[left]));m1=tuple(x-y for x,y in zip(lcm,LM[right]))
        lines += ['if(reduce('+monomial(m0,names)+'*G['+str(left+1)+']-'+monomial(m1,names)+'*G['+str(right+1)+'],G)!=0){ERROR("ADJACENT_SPAIR_FAILED '+str(left)+' '+str(right)+'");}']
    lines += ['print("ALL_55_ADJACENT_PARAMETER_SPAIRS_OK");',
      'if(dim(G)!=0 || vdim(G)!=1612 || dim(C)!=0 || vdim(C)!=1612){ERROR("QUOTIENT_LENGTH_FAILED");}',
      'if(size(reduce(SrcG,G))!=0){ERROR("REGULAR_INPUT_REDUCTION_FAILED");}',
      'print("REGULAR_INPUT_IN_RETURNED_IDEAL_OK");',
      'if(size(reduce(SrcC,C))!=0){ERROR("CANDIDATE_INPUT_REDUCTION_FAILED");}',
      'print("CANDIDATE_INPUT_IN_RETURNED_IDEAL_OK");',
      'poly zg=zinv-G[59];poly zc=zinv-C[59];',
      'if(reduce(g0*zg-1,G)!=0){ERROR("REGULAR_GUARD_INVERSE_FAILED");}',
      'poly DD=h0*g0*(g0+8*h0)*(g0+16*h0)*(g0-2*h0)*(g0-8*h0);',
      'if(reduce(DD*zc-1,G)!=0){ERROR("OLD_GUARD_INVERSE_FAILED");}',
      'if(reduce(SrcG[1]+1,G)==0){ERROR("FAULT_INJECTION_MISSED");}',
      'print("GUARD_INVERSES_AND_FAULT_REJECTION_OK");',
      'ideal ParamRows;int j;for(j=1;j<=56;j++){ParamRows[j]=G[j];}',
      'ring P='+str(p)+',(h0,g0),dp;ideal PG=imap(R,ParamRows);attrib(PG,"isSB",1);',
      'if(dim(PG)!=0 || vdim(PG)!=1612){ERROR("PARAMETER_LENGTH_FAILED");}',
      'print("PARAMETER_DIM_0_LENGTH_1612");print("PLANE_BASIS_CERTIFICATE_COMPLETE");quit;']
    script=Path(str(base)+'.sing');script.write_text('\n'.join(lines)+'\n')
    log=Path(str(base)+'.solver.txt');start=time.monotonic();peak=0;reason=None;last=0
    with log.open('w') as out:
        child=subprocess.Popen(['Singular','-q',artifacts.ref(script)],stdout=out,stderr=subprocess.STDOUT,start_new_session=True)
        try:
            while child.poll() is None:
                try:
                    status=(Path('/proc')/str(child.pid)/'status').read_text();rss=int(re.search(r'VmRSS:\s+(\d+)',status).group(1));peak=max(peak,rss)
                except (FileNotFoundError,AttributeError):pass
                elapsed=time.monotonic()-start
                if elapsed-last>=30:print('CHECKING',p,'SECONDS',round(elapsed,1),'PEAK_RSS_KB',peak,'LOG_BYTES',log.stat().st_size,flush=True);last=elapsed
                if peak>200000 or elapsed>a.seconds:
                    reason='LIGHT_MEMORY_LIMIT' if peak>200000 else 'LIGHT_TIMEOUT';os.killpg(child.pid,signal.SIGTERM)
                    try:child.wait(timeout=5)
                    except subprocess.TimeoutExpired:os.killpg(child.pid,signal.SIGKILL);child.wait()
                    break
                time.sleep(.1)
        finally:
            if child.poll() is None:child.terminate();child.wait(timeout=5)
    text=log.read_text();fatal=fatal_messages(text);ok=child.returncode==0 and not reason and not fatal and 'PLANE_BASIS_CERTIFICATE_COMPLETE' in text
    print(text.rstrip(),flush=True)
    report={'updated':stamp+' by X41 (Codex)','prime':p,'passed':ok,'sources':sources,'seconds':time.monotonic()-start,'peak_RSS_KB':peak,
      'limit_reason':reason,'fatal_log_messages':fatal,'dimension':0,'quotient_length':1612,'adjacent_Spairs_checked':55,
      'source_inclusion':'I_source is contained in I_returned, independently checked. Reverse membership of returned generators in source ideal is not supplied by these outputs and is not certified here.',
      'GB_proof':'Adjacent pairs of the minimal two-variable staircase suffice by the chain criterion. Three other leading monomials are distinct coordinate variables; all additional pairs satisfy the product criterion.',
      'scope':'Exact finite-field GB and substitution checks. Length counts multiplicity; reducedness, distinct point count, characteristic-zero degree and reverse source inclusion remain open.',
      'artifacts':[artifacts.pack(path) for path in chunks+[script,log]]}
    Path(str(base)+'.json').write_text(json.dumps(report,indent=2)+'\n')
    print('PASSED',ok,'SECONDS',round(report['seconds'],3),'PEAK_RSS_KB',peak,flush=True)
    if not ok:raise SystemExit(75)

if __name__=='__main__':main()
