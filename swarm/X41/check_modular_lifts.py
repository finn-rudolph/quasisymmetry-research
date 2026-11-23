# Last updated 2026-11-22 20:30 by X41 (Codex), independent assistant
"""Independent Singular RUR and nonsingular-source replay; no GB or Krylov solve.
The source is the actual strict rational cluster input. Finite-algebra
arithmetic uses g^2=t and P(t), retaining both sign components explicitly.
"""
import argparse,json,subprocess
from fractions import Fraction
from pathlib import Path
from qslib.msolve import read_answer,parse_input,parse_polynomial
from check_exceptional_lines import arithmetic_parts
from check_hzero_fibre22 import array_poly
from audit_runtime import run
from parameter_inputs import parse_terms
import affine_gb as files

HERE=Path(__file__).resolve().parent;ROOT=HERE.parent.parent
def polynomial(d,names):
    return '+'.join(str(c)+''.join('*'+n+'^'+str(e) for n,e in zip(names,m) if e) for m,c in d.items()).replace('+-','-') or '0'
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--prime',type=int,choices=(65521,65519),required=True);ap.add_argument('--source-only',action='store_true');args=ap.parse_args();p=args.prime
    paths=[HERE/'runs'/('modular_parameter_'+s+'_p'+str(p)+'.json') for s in ('rur','lifts')]
    rur,lift=[json.loads(path.read_text()) for path in paths]
    for name,digest in lift['sources'].items():assert files.sha(ROOT/name)==digest
    answerpath=ROOT/rur['source'];assert files.sha(answerpath)==rur['source_sha256'];paths.append(answerpath)
    ans=read_answer(answerpath,mode='g2');assert ans.ok and ans.char==p and ans.eliminated==3
    ip=HERE/'cluster/inputs'/('regular11_p'+str(p)+'.ms');qp=HERE/'cluster/inputs/regular11_p0.ms';paths += [ip,qp]
    inp=parse_input(ip.read_text());qinp=parse_input(qp.read_text())
    assert inp.report.ok and qinp.report.ok and inp.char==p and qinp.char==0
    names=inp.variables;assert names==qinp.variables==ans.variables==('zinv','a2v','a3v','h0','g0')
    assert len(inp.polys)==len(qinp.polys)==5
    denominator_count=0
    for qf,pf in zip(qinp.polys,inp.polys):
        reduced={}
        for m,c in qf.items():
            c=Fraction(c);assert c.denominator%p;denominator_count+=1
            residue=c.numerator*pow(c.denominator,-1,p)%p
            if residue:reduced[m]=residue
        assert reduced=={m:int(c)%p for m,c in pf.items() if int(c)%p}
    forwardpath=HERE/'runs/candidate_forward_reduce.json';paths.append(forwardpath);forward=json.loads(forwardpath.read_text())
    texts=[forward['F'],forward['G']]+[r['H'] for r in forward['nonzero_remainders']]
    assert [r['label'] for r in forward['nonzero_remainders']]==['D[0,0,7]','D[6,0,1]']
    source_scalars=[]
    for text,qf in zip(texts,qinp.polys[:4]):
        expected={tuple(mon.get(n,0) for n in names):co for co,mon in parse_terms(text)}
        assert set(expected)==set(qf)
        scalar=next(iter(Fraction(qf[m])/expected[m] for m in expected));assert scalar
        assert all(Fraction(qf[m])==scalar*expected[m] for m in expected)
        source_scalars.append(str(scalar))
    if args.source_only:
        stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
        record={'updated':stamp+' by X41 (Codex)','prime':p,'passed':True,'coefficient_checks':denominator_count,'forward_source_scalars':source_scalars,'sources':{files.ref(path):files.sha(path) for path in paths}}
        (HERE/'runs'/('check_modular_lifts_source_p'+str(p)+'.json')).write_text(json.dumps(record,indent=2)+'\n')
        print('ACTUAL_FORWARD_Q_INPUT_AND_EXACT_P_REDUCTION_PASSED',p,'coefficients',denominator_count,'scalars',source_scalars,flush=True);return
    polys=[];decl=[];checks=[]
    def add(name,text):polys.append(text);decl.append('poly '+name+'=I['+str(len(polys))+'];');return name
    def check(expression,label,mod=True):checks.append('if('+('reduce('+expression+',M)' if mod else '('+expression+')')+'!=0){ERROR("'+label+'");}')
    for name,key in [('P','P_coefficients'),('H','H_coefficients'),('W','W_coefficients')]:add(name,array_poly(rur[key],'t'))
    checks += ['ideal M=g0^2-t,P;attrib(M,"isSB",1);',
      'if(deg(P)!=806 || leadcoef(P)!=1 || subst(P,t,0)==0 || deg(gcd(P,diff(P,t)))!=0){ERROR("SQUAREFREE_NONZERO_RUR_FAILED");}']
    check('H*t-W','PARAMETER_HG_REPRESENTATION')
    maxh=0;parameter_checks=[]
    for i,text in enumerate(ans.basis[:58]):
        d=parse_polynomial(text,names)
        if i>=56:
            coordinate=2 if i==56 else 1;mon=tuple(int(j==coordinate) for j in range(5));assert int(d.pop(mon))%p==1
        assert d and all(not any(m[:3]) for m in d)
        parities={sum(m[3:])%2 for m in d};assert len(parities)==1;parity=parities.pop()
        groups={}
        for mon,c in d.items():
            h,g=mon[3:];maxh=max(maxh,h);k=(h+g)//2
            group=groups.setdefault(h,{});group[k]=(group.get(k,0)+int(c))%p
        terms=[]
        for h,group in sorted(groups.items()):
            name=add('Param'+str(i)+'H'+str(h),'+'.join(str(c)+'*t^'+str(k) for k,c in group.items() if c) or '0')
            terms.append('reduce(HP[1,'+str(h+1)+']*'+name+',M)')
        parameter_checks.append('poly ParamImage'+str(i)+'=reduce('+ '+'.join(terms)+',M);')
        if i<56:parameter_checks.append('if(ParamImage'+str(i)+'!=0){ERROR("PARAMETER_BASIS_'+str(i)+'");}')
        else:
            assert parity==1;target='X' if i==57 else 'Y'
            parameter_checks.append('if(reduce(ParamImage'+str(i)+'+'+target+',M)!=0){ERROR("GRAPH_'+target+'");}')
    for name,arr in zip(('X','Y','StoredH','StoredOne'),lift['coordinate_multipliers_of_g']):add(name,array_poly(arr,'t'))
    check('StoredH-H','COORDINATE_H');check('StoredOne-1','COORDINATE_G')
    checks += ['matrix HP[1]['+str(maxh+1)+'];HP[1,1]=1;int k;for(k=2;k<='+str(maxh+1)+';k++){HP[1,k]=reduce(HP[1,k-1]*H,M);}']+parameter_checks
    checks += ['print("ALL_56_PARAMETER_RELATIONS_AND_TWO_GRAPH_COORDINATES_OK");']
    source=[];maxpow=0
    for i,f in enumerate(inp.polys[:4]):
        assert all(m[0]==0 for m in f);df={m[1:]:c for m,c in f.items()};source.append(df)
        maxpow=max(maxpow,max(max(m) for m in df))
        add('Source'+str(i),polynomial(df,names[1:]))
    for i,row in enumerate(lift['jacobian_entry_multipliers']):
        for j,arr in enumerate(row):
            parity=lift['jacobian_entry_parities'][i][j]
            add('SavedJ'+str(i)+'_'+str(j),'+'.join(str(c)+'*t^'+str(k)+'*g0^'+str(parity) for k,c in enumerate(arr) if c) or '0')
    for name,key in [('SavedDet','jacobian_determinant_multiplier'),('DetBez','jacobian_unit_bezout'),('DetPBez','jacobian_unit_P_cofactor')]:add(name,array_poly(lift[key],'t'))
    parity=lift['jacobian_determinant_parity'];assert parity in (0,1)
    checks += ['matrix CP[4]['+str(maxpow+1)+'];matrix Coordinates[1][4]=X*g0,Y*g0,H*g0,g0;int i;int j;',
      'for(i=1;i<=4;i++){CP[i,1]=1;for(j=2;j<='+str(maxpow+1)+';j++){CP[i,j]=reduce(CP[i,j-1]*Coordinates[1,i],M);}}',
      'proc image(poly ff){poly accum=0;poly term;intvec ex;int jj;while(ff!=0){ex=leadexp(ff);if(ex[5]!=0){ERROR("SOURCE_USES_T");}term=leadcoef(ff);for(jj=1;jj<=4;jj++){if(ex[jj]!=0){term=reduce(term*CP[jj,ex[jj]+1],M);}}accum=reduce(accum+term,M);ff=ff-lead(ff);}return(accum);}',
      'matrix Jac[4][4];']
    for i in range(4):
        check('image(Source'+str(i)+')','ACTUAL_Q_SOURCE_'+str(i))
        for j,var in enumerate(names[1:]):
            checks.append('Jac['+str(i+1)+','+str(j+1)+']=image(diff(Source'+str(i)+','+var+'));')
            check('Jac['+str(i+1)+','+str(j+1)+']-SavedJ'+str(i)+'_'+str(j),'ACTUAL_SOURCE_DERIVATIVE_'+str(i)+'_'+str(j))
    checks += ['print("ALL_FOUR_Q_SOURCE_EQUATIONS_AND_SIXTEEN_DERIVATIVES_OK");','poly ActualDet=0;poly MinorTop;poly MinorBottom;']
    from itertools import combinations
    for pair in combinations(range(1,5),2):
        other=[j for j in range(1,5) if j not in pair];a,b=pair;c,d=other;sign=(-1)**(3+a+b)
        checks += ['MinorTop=reduce(Jac[1,'+str(a)+']*Jac[2,'+str(b)+']-Jac[1,'+str(b)+']*Jac[2,'+str(a)+'],M);',
          'MinorBottom=reduce(Jac[3,'+str(c)+']*Jac[4,'+str(d)+']-Jac[3,'+str(d)+']*Jac[4,'+str(c)+'],M);',
          'ActualDet=reduce(ActualDet+('+str(sign)+')*MinorTop*MinorBottom,M);']
    check('ActualDet-SavedDet*g0^'+str(parity),'INDEPENDENT_JACOBIAN_DETERMINANT')
    check('SavedDet*DetBez+P*DetPBez-1','UNREDUCED_JACOBIAN_BEZOUT',False)
    checks += ['if(reduce(ActualDet-SavedDet*g0^'+str(parity)+'+1,M)==0){ERROR("FAULT_INJECTION_MISSED");}',
      'print("JACOBIAN_UNIT_EXACT_BEZOUT_AND_FAULT_REJECTION_OK");print("INDEPENDENT_MODULAR_LIFTS_COMPLETE");quit;']
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip();base=HERE/'runs'/('check_modular_lifts_p'+str(p));chunks=arithmetic_parts(base,polys,stamp)
    lines=['// Last updated '+stamp+' by X41 (Codex)','short=0;ring RR='+str(p)+',(a2v,a3v,h0,g0,t),lp;ideal I;']
    lines += ['execute(read("'+files.ref(path)+'"));' for path in chunks]+decl+checks
    script=Path(str(base)+'.sing');script.write_text('\n'.join(lines)+'\n');assert script.stat().st_size<1800000
    log=Path(str(base)+'.solver.txt');report=run(script,log,'INDEPENDENT_MODULAR_LIFTS_COMPLETE',seconds=240)
    report.update(updated=stamp+' by X41 (Codex)',prime=p,source_denominator_checks=denominator_count,forward_source_scalars=source_scalars,
      sources={files.ref(path):files.sha(path) for path in paths},geometric_parameter_points=1612,
      scope='Independent Singular RUR, source, Jacobian and unit replay. With prior exact returned-basis dimension checks, proves 1612 distinct nonsingular Q-source special points and therefore at least 1612 distinct Qbar constructed parameter points by Hensel; no upper bound or reverse source inclusion.',
      artifacts=[files.pack(path) for path in chunks+[script,log]])
    Path(str(base)+'.json').write_text(json.dumps(report,indent=2)+'\n');print('PASSED',report['passed'],'SECONDS',round(report['seconds'],3),'PEAK_RSS_KB',report['peak_RSS_KB'],flush=True)
    if not report['passed']:raise SystemExit(75)

if __name__=='__main__':main()
