# Last updated 2026-11-22 20:47 by X41 (Codex), independent assistant
"""Independent composite-characteristic Singular checkpoint replay; no GB.
Checks actual source/parity identity and source vanishing modulo monic P,p^k.
The saved Newton linear solve is not reused or trusted.
"""
import argparse,gzip,json,subprocess
from fractions import Fraction
from pathlib import Path
from qslib.msolve import parse_input
from check_hzero_fibre22 import array_poly
from check_exceptional_lines import arithmetic_parts
from audit_runtime import run
import affine_gb as files
HERE=Path(__file__).resolve().parent
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--prime',type=int,default=65521,choices=(65521,65519));ap.add_argument('--precision',type=int,default=2);args=ap.parse_args();p=args.prime;k=args.precision;assert k>=2
    cp=HERE/'runs'/('rur_newton_p'+str(p)+'_k'+str(k)+'.json.gz');d=json.loads(gzip.decompress(cp.read_bytes()))
    sp=HERE/'cluster/inputs/regular11_p0.ms';rp=HERE/'runs'/('modular_parameter_rur_p'+str(p)+'.json');lp=HERE/'runs'/('modular_parameter_lifts_p'+str(p)+'.json')
    rur=json.loads(rp.read_text());lift=json.loads(lp.read_text());assert d['source_sha256']==files.sha(sp) and d['prime']==p and d['precision']==k
    source=parse_input(sp.read_text());assert source.report.ok and source.char==0 and source.variables==('zinv','a2v','a3v','h0','g0')
    P=list(map(int,d['P_coefficients']));coords=[list(map(int,arr)) for arr in d['coordinates_X_Y_H']]
    assert len(P)==807 and P[-1]==1 and P[0]%p and all(0<=v<p**k for v in P)
    assert [v%p for v in P]==rur['P_coefficients']
    for values,original in zip(coords,lift['coordinate_multipliers_of_g'][:3]):
        assert len(values)<=806 and all(0<=v<p**k for v in values)
        assert [v%p for v in values]+[0]*(806-len(values))==list(original)+[0]*(806-len(original))
    assert any(v>=p for v in P+sum(coords,[]))
    polys=[];decl=[];checks=[]
    def add(name,text):polys.append(text);decl.append('poly '+name+'=I['+str(len(polys))+'];');return name
    def check(expr,label,mod='M'):checks.append('if('+('reduce('+expr+','+mod+')' if mod else '('+expr+')')+'!=0){ERROR("'+label+'");}')
    add('P',array_poly(P,'t'))
    for name,values in zip(('XX','YY','HH'),coords):add(name,array_poly(values,'t'))
    checks += ['number pp='+str(p)+';if(pp==0 || pp^'+str(k)+'!=0 || pp^'+str(k-1)+'==0){ERROR("WRONG_COEFFICIENT_RING_PRECISION");}',
      'if(deg(P)!=806 || leadcoef(P)!=1){ERROR("MONIC_DEGREE_FAILED");}',
      'ideal M=P;attrib(M,"isSB",1);ideal SignRelation=g^2-t;attrib(SignRelation,"isSB",1);']
    groups=[];keys=set();parities=[];bounds=[0,0,0];denominator_checks=0
    for i,f in enumerate(source.polys[:4]):
        parity={sum(m)%2 for m in f};assert len(parity)==1;parity=parity.pop();parities.append(parity)
        even=[];mapped=[];by={}
        for m,co in f.items():
            assert m[0]==0;c=Fraction(co);assert c.denominator%p;denominator_checks+=1
            # Submitted Q input is primitive integral; retain literal coefficients.
            assert c.denominator==1
            ex=m[1:4];total=sum(m);degree=total//2
            mon=''.join('*'+n+'^'+str(e) for n,e in zip(('X','Y','H'),ex) if e)
            even.append(str(c)+mon+'*t^'+str(degree));mapped.append(str(c)+mon+'*g^'+str(total))
            by.setdefault(ex,{})[degree]=c
            keys.add(ex);bounds=[max(a,b) for a,b in zip(bounds,ex)]
        add('Even'+str(i),'+'.join(even).replace('+-','-'));add('MappedOriginal'+str(i),'+'.join(mapped).replace('+-','-'))
        check('MappedOriginal'+str(i)+'-g^'+str(parity)+'*Even'+str(i),'EXACT_ORIGINAL_PARITY_MODEL_'+str(i),'SignRelation')
        groups.append(by)
    assert parities==d['source_parities']==[1,0,0,0]
    checks += ['print("ORIGINAL_Q_SOURCE_AND_PARITY_MODEL_OK");','matrix CP[3]['+str(max(bounds)+1)+'];matrix Values[1][3]=XX,YY,HH;int i;int j;',
      'for(i=1;i<=3;i++){CP[i,1]=1;for(j=2;j<='+str(max(bounds)+1)+';j++){CP[i,j]=reduce(CP[i,j-1]*Values[1,i],M);}}']
    key_names={}
    for index,ex in enumerate(sorted(keys)):
        name='Mon'+str(index);key_names[ex]=name;checks.append('poly '+name+'=1;')
        for j,e in enumerate(ex):
            if e:checks.append(name+'=reduce('+name+'*CP['+str(j+1)+','+str(e+1)+'],M);')
    for i,by in enumerate(groups):
        terms=[]
        for j,(ex,coefficients) in enumerate(sorted(by.items())):
            name=add('Even'+str(i)+'Coef'+str(j),'+'.join(str(c)+'*t^'+str(degree) for degree,c in coefficients.items()).replace('+-','-'))
            terms.append('reduce('+name+'*'+key_names[ex]+',M)')
        checks.append('poly Value'+str(i)+'=reduce('+ '+'.join(terms)+',M);');check('Value'+str(i),'FULL_PRECISION_SOURCE_'+str(i))
        checks.append('print("SOURCE_'+str(i)+'_ZERO_AT_FULL_PRECISION");')
    checks += ['if(reduce(Value0+pp^'+str(k-1)+',M)==0){ERROR("HIGH_DIGIT_FAULT_MISSED");}',
      'print("TOP_PRECISION_DIGIT_FAULT_REJECTED");print("INDEPENDENT_NEWTON_CHECKPOINT_COMPLETE");quit;']
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip();base=HERE/'runs'/('check_rur_newton_p'+str(p)+'_k'+str(k));chunks=arithmetic_parts(base,polys,stamp)
    lines=['// Last updated '+stamp+' by X41 (Codex)','short=0;ring R=(integer,'+str(p)+','+str(k)+'),(X,Y,H,g,t),lp;ideal I;']+['execute(read("'+files.ref(path)+'"));' for path in chunks]+decl+checks
    script=Path(str(base)+'.sing');script.write_text('\n'.join(lines)+'\n');log=Path(str(base)+'.solver.txt');report=run(script,log,'INDEPENDENT_NEWTON_CHECKPOINT_COMPLETE',seconds=240)
    report.update(updated=stamp+' by X41 (Codex)',prime=p,precision=k,modulus=str(p**k),degree=806,source_parities=parities,coefficient_checks=denominator_checks,
      reduction_to_original_modular_RUR_checked=True,sources={files.ref(path):files.sha(path) for path in (cp,sp,rp,lp)},
      scope='Independent Singular Z/(p^k) monic-remainder check of the saved simultaneous lift against all actual parity-normalized Q source equations, plus reduction to the original mod-p RUR. Does not reconstruct Q coefficients or certify higher checkpoints.',
      artifacts=[files.pack(path) for path in chunks+[script,log]])
    Path(str(base)+'.json').write_text(json.dumps(report,indent=2)+'\n');print('PASSED',report['passed'],'SECONDS',report['seconds'],'PEAK_RSS_KB',report['peak_RSS_KB'],flush=True)
    if not report['passed']:raise SystemExit(75)
if __name__=='__main__':main()
