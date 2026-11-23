# Last updated 2026-11-22 22:09 by X41 (Codex), independent assistant
"""Exact all-minor closed-fibre ideal certificates, with reverse membership.
Only fixed two-variable finite-field calculations; generic runs are forbidden.
"""
import argparse,gzip,itertools,json,subprocess
from pathlib import Path
from qslib.msolve import parse_input,read_answer,parse_polynomial
from parameter_inputs import parse_terms
from check_exceptional_lines import arithmetic_parts,read
from audit_runtime import run
import affine_gb as files
HERE=Path(__file__).resolve().parent

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--curve',choices=('r3','H'),required=True);ap.add_argument('--prime',type=int,choices=(65521,65519),default=65521);args=ap.parse_args();p=args.prime
    r,z=(3,1) if args.curve=='r3' else (6,-18)
    stem='scaled_offset_rank_r'+str(r)+'z'+str(z)+'_p'+str(p);ip=HERE/'runs'/(stem+'.ms');answerp=HERE/'runs'/(stem+'.answer.txt');probep=HERE/'runs'/('scaled_offset_rank_probe_r'+str(r)+'z'+str(z)+'.json')
    inp=parse_input(ip.read_text());ans=read_answer(answerp,mode='g2');probe=json.loads(probep.read_text());module,mp=read('scaled_offset_module_cubic')
    assert inp.report.ok and ans.ok and inp.char==ans.char==p and inp.variables==ans.variables==('A','B')
    assert probe['source_sha256']==files.sha(mp);rr=next(r for r in probe['results'] if r['p']==p)
    assert rr['input_sha256']==files.sha(ip) and rr['answer_sha256']==files.sha(answerp)
    assert len(inp.polys)==len(probe['nonzero_minor_row_triples']) and len(ans.basis)==2
    triples=[tuple(t) for t in probe['nonzero_minor_row_triples']];zeros=[tuple(t) for t in probe['zero_minor_row_triples']]
    assert set(triples).isdisjoint(zeros) and set(triples)|set(zeros)==set(itertools.combinations(range(14),3))
    polys=[];decl=[];checks=[]
    def add(name,text):
        polys.append(text.replace('+-','-'));decl.append('poly '+name+'=I['+str(len(polys))+'];');return name
    def encode(poly):return '+'.join(str(c)+''.join('*'+v+'^'+str(e) for v,e in zip(('A','B'),ex) if e) for ex,c in poly.items()).replace('+-','-') or '0'
    for i,f in enumerate(inp.polys):add('Input'+str(i),encode(f))
    for i,row in enumerate(module['linear_consequences']):
        for j,text in enumerate(row['coefficients']):
            terms=[]
            for c,m in parse_terms(text):
                assert c.denominator%p and set(m)<={'A','B','r','z'};c*=r**m.pop('r',0)*z**m.pop('z',0)
                terms.append(str(c)+''.join('*'+v+'^'+str(e) for v,e in m.items()))
            add('M'+str(i)+'_'+str(j),'+'.join(terms) or '0')
    def det(t):
        a,b,c=['M'+str(i)+'_' for i in t]
        return a+'0*('+b+'1*'+c+'2-'+b+'2*'+c+'1)-'+a+'1*('+b+'0*'+c+'2-'+b+'2*'+c+'0)+'+a+'2*('+b+'0*'+c+'1-'+b+'1*'+c+'0)'
    for i,t in enumerate(triples):checks.append('if(('+det(t)+')-Input'+str(i)+'!=0){ERROR("ACTUAL_NONZERO_SOURCE_MINOR_'+str(i)+'");}')
    for i,t in enumerate(zeros):checks.append('if(('+det(t)+')!=0){ERROR("ACTUAL_ZERO_SOURCE_MINOR_'+str(i)+'");}')
    for i,text in enumerate(ans.basis):add('Answer'+str(i),encode(parse_polynomial(text,('A','B'))))
    checks+=['print("ALL364_ACTUAL_SOURCE_MINORS_VERIFIED");ideal Source='+','.join('Input'+str(i) for i in range(len(inp.polys)))+';',
      'ideal G=Answer0/leadcoef(Answer0),Answer1/leadcoef(Answer1);attrib(G,"isSB",1);']
    exact_checks=files.CHECKS+r'''
proc checkLength(ideal G)
{
  int i;int a;int b;intvec e;
  if(size(G)!=2){ERROR("EXPECTED_TWO_GRAPH_EQUATIONS");}
  for(i=1;i<=2;i++){e=leadexp(G[i]);if(e[1]==1 && e[2]==0){a++;}if(e[1]==0 && e[2]==3){b++;}}
  if(a!=1 || b!=1 || dim(G)!=0 || vdim(G)!=3){ERROR("EXACT_LENGTH_THREE_STAIRCASE_FAILED");}
  print("EXACT_SOURCE_IDEAL_LENGTH_THREE_OK");
}
'''
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip();base=HERE/'runs'/('check_content_closed_'+args.curve+'_p'+str(p));parts=arithmetic_parts(base,polys,stamp)
    prefix=['// Last updated '+stamp+' by X41 (Codex)','short=0;ring R='+str(p)+',(A,B),dp;ideal I;']+['execute(read("'+files.ref(path)+'"));' for path in parts]+decl+checks+[exact_checks]
    sourcefile=Path(str(base)+'.source.sing');sourcefile.write_text('\n'.join(prefix)+'\n');assert sourcefile.stat().st_size<1800000
    forward=Path(str(base)+'.source_to_basis.sing');reverse=Path(str(base)+'.basis_to_source.sing')
    for path in (forward,reverse):
        if path.exists():path.unlink()
    compute=['// Last updated '+stamp+' by X41 (Codex)','execute(read("'+files.ref(sourcefile)+'"));',files.dump_procedures(stamp),
      'print("EXACT_REVERSE_MEMBERSHIP_LIFT_START");matrix Fwd=lift(Source,G);print("EXACT_REVERSE_MEMBERSHIP_LIFT_DONE");',
      'list divs=division(Source,G);matrix Rev=divs[1];checkCertificate(Source,G,Fwd,Rev);checkLength(G);',
      'saveMatrix(Fwd,"Fwd","'+files.ref(forward)+'");saveMatrix(Rev,"Rev","'+files.ref(reverse)+'");',
      'print("CONTENT_CLOSED_CERTIFICATE_COMPLETE");quit;']
    script=Path(str(base)+'.sing');script.write_text('\n'.join(compute)+'\n');log=Path(str(base)+'.solver.txt')
    report=run(script,log,'CONTENT_CLOSED_CERTIFICATE_COMPLETE',seconds=180)
    artifacts=parts+[sourcefile,script,log]
    if report['passed']:
        replay=Path(str(base)+'.replay.sing');replay.write_text('\n'.join(['// Last updated '+stamp+' by X41 (Codex)','execute(read("'+files.ref(sourcefile)+'"));',
          'execute(read("'+files.ref(forward)+'"));execute(read("'+files.ref(reverse)+'"));',
          'checkCertificate(Source,G,Fwd,Rev);checkLength(G);print("CONTENT_CLOSED_CERTIFICATE_COMPLETE");quit;'])+'\n')
        replaylog=Path(str(base)+'.replay.txt');report['fresh_replay']=run(replay,replaylog,'CONTENT_CLOSED_CERTIFICATE_COMPLETE',seconds=120)
        report['passed']=report['passed'] and report['fresh_replay']['passed'];artifacts += [forward,reverse,replay,replaylog]
    else:
        artifacts += [path for path in (forward,reverse) if path.exists()]
    report.update(updated=stamp+' by X41 (Codex)',curve=args.curve,prime=p,nonzero_minors=len(triples),zero_minors=len(zeros),
      sources={files.ref(path):files.sha(path) for path in (ip,answerp,probep,mp)},
      scope='Exact full364-source-minor provenance, both ideal inclusions, all S-pairs, length3 staircase, fault injection, and fresh replay. This is a fixed closed fibre; characteristic-zero curve conclusions require the separate finite-model proof.',
      artifacts=[files.pack(path) for path in artifacts])
    Path(str(base)+'.json').write_text(json.dumps(report,indent=2)+'\n');print('PASSED',report['passed'],'SECONDS',report['seconds'],'RSS',report['peak_RSS_KB'],flush=True)
    if not report['passed']:raise SystemExit(75)
if __name__=='__main__':main()
