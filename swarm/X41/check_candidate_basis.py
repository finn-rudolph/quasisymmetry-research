# Last updated 2026-11-22 22:58 by X41 (Codex), independent assistant
"""Exact replay of global9-basis relations and genuine obstruction matrices.
Only polynomial/lift/reduction identities, no Groebner computation.
"""
import json,subprocess
from fractions import Fraction
from pathlib import Path
from parameter_inputs import parse_terms
from audit_runtime import run
import affine_gb as files
HERE=Path(__file__).resolve().parent
def main():
    bp=HERE/'runs/candidate_weighted_basis.singcert';hp=HERE/'runs/candidate_obstruction_matrices.singcert';mp=HERE/'runs/candidate_obstruction_matrices.json';meta=json.loads(mp.read_text());fp=HERE/'runs/quadratic_elimination.json';forwardp=HERE/'runs/candidate_forward_reduce.json';fg=json.loads(fp.read_text());forward=json.loads(forwardp.read_text());bmeta=json.loads((HERE/'runs/candidate_weighted_basis.json').read_text());assert bmeta['source_sha256']==files.sha(fp) and meta['source_sha256']==files.sha(forwardp)
    assert 'ring rr=(0,h,g),(Y,X),wp(2,1);'in bp.read_text();stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip();base=HERE/'runs/check_candidate_basis';lines=['// Last updated '+stamp+' by X41 (Codex)','execute(read("'+files.ref(bp)+'"));execute(read("'+files.ref(hp)+'"));short=0;']
    def fix(s):
        for a,b in [('h0','h'),('g0','g'),('a2v','X'),('a3v','Y')]:s=s.replace(a,b)
        return s
    lines+=['poly ActualF='+fix(fg['F'])+';poly ActualG='+fix(fg['G'])+';',
      'if(II[1]!=ActualF || II[2]!=ActualG){ERROR("ACTUAL_FG_SOURCE");}',
      'poly ActualH1='+fix(forward['nonzero_remainders'][0]['H'])+';poly ActualH2='+fix(forward['nonzero_remainders'][1]['H'])+';',
      'if(HH1!=ActualH1 || HH2!=ActualH2){ERROR("ACTUAL_GENUINE_FORWARD_H_SOURCE");}',
      'if(size(GG)!=3 || nrows(TT)!=2 || ncols(TT)!=3 || size(ideal(matrix(II)*TT-matrix(GG)))!=0){ERROR("EXACT_THREE_RELATION_LIFT");}',
      'int i;int j;int k;int Found;ideal ExpectedLeads=4608*(6*h+g)*Y^2,1179648*(2*h-g)*X^3*Y,120795955200*g*(2*h-g)^2*X^6;',
      'for(i=1;i<=3;i++){Found=0;for(j=1;j<=3;j++){if(lead(GG[i])==ExpectedLeads[j]){Found++;}}if(Found!=1){ERROR("EXACT_UNIT_LEADING_MONOMIALS");}}']
    denoms=[];gdenoms=[]
    for i,rec in enumerate(meta['denominator_factorizations']):
        assert Fraction(rec['unit']);product=rec['unit'];onlyg=True
        for text,e in rec['factors']:
            terms=parse_terms(text);pair={'h':Fraction(0),'g':Fraction(0)}
            for c,m in terms:assert len(m)==1 and next(iter(m)) in pair and next(iter(m.values()))==1;pair[next(iter(m))]+=c
            a,b=pair['h'],pair['g'];assert (not a and b) or (b and a==6*b) or (b and a==-2*b);onlyg&=not a;assert e>0;product+='*('+text+')^'+str(e)
        name='Denom'+str(i);lines+=['number '+name+'=('+rec['denominator']+');if('+name+'-('+product+')!=0){ERROR("EXACT_DENOMINATOR_FACTOR_PRODUCT_'+str(i)+'");}'];denoms.append(name)
        if onlyg:gdenoms.append(name)
    lines+=['list AllowedD='+','.join(denoms)+';list OnlyG='+','.join(gdenoms)+';',
      '''proc auditDen(poly f,int onlyg){list ds=AllowedD;if(onlyg){ds=OnlyG;}number dd;int i;int found;while(f!=0){dd=denominator(leadcoef(f));found=0;for(i=1;i<=size(ds);i++){if(dd==ds[i]){found++;}}if(found==0){ERROR("UNLISTED_ACTUAL_COEFFICIENT_DENOMINATOR");}f=f-lead(f);}}''',
      'for(i=1;i<=3;i++){auditDen(GG[i],0);}for(i=1;i<=2;i++){for(j=1;j<=3;j++){auditDen(TT[i,j],1);}}',
      'ideal BB=1,X,X^2,X^3,X^4,X^5,Y,X*Y,X^2*Y;attrib(GG,"isSB",1);',
      '''proc checkMatrix(matrix MM,poly f){int i;int j;poly q;if(nrows(MM)!=9 || ncols(MM)!=9){ERROR("WRONG_MATRIX_DIMENSION");}for(i=1;i<=9;i++){q=0;for(j=1;j<=9;j++){if(deg(MM[j,i])>0){ERROR("MATRIX_ENTRY_NOT_IN_PARAMETER_RING");}auditDen(MM[j,i],0);q=q+BB[j]*MM[j,i];}if(reduce(f*BB[i]-q,GG)!=0){ERROR("ACTUAL_SOURCE_MULTIPLICATION_COLUMN");}}}''',
      'checkMatrix(MX,X);checkMatrix(MY,Y);checkMatrix(M1,HH1);checkMatrix(M2,HH2);',
      'if(size(ideal(MX*MY-MY*MX))!=0){ERROR("XY_COMMUTATOR");}',
      'poly Corrupted=0;for(i=1;i<=9;i++){Corrupted=Corrupted+BB[i]*MX[i,1];}Corrupted=Corrupted+1;if(reduce(X*BB[1]-Corrupted,GG)==0){ERROR("FAULT_INJECTION_NOT_REJECTED");}',
      'print("ACTUAL_FG_THREE_UNIT_LEADING_RELATIONS_AND_LIFT_OK");print("ALL_GENUINE_H_MULTIPLICATION_COLUMNS_AND_DENOMINATORS_OK");print("CANDIDATE_FREE_BASIS_CERTIFICATE_COMPLETE");quit;']
    script=Path(str(base)+'.sing');script.write_text('\n'.join(lines)+'\n');assert script.stat().st_size<1800000;log=Path(str(base)+'.solver.txt');report=run(script,log,'CANDIDATE_FREE_BASIS_CERTIFICATE_COMPLETE',seconds=10500)
    paths=[bp,hp,mp,fp,forwardp,HERE/'runs/candidate_weighted_basis.json'];report.update(updated=stamp+' by X41 (Codex)',distinct_denominators=len(denoms),source_labels=meta['source_labels'],sources={files.ref(path):files.sha(path) for path in paths},artifacts=[files.pack(script),files.pack(log)],scope='Exact fresh replay of genuine F/G/H sources, three relation lifts and unit leading monomials, every matrix column membership, all actual coefficient denominator factorizations and fault injection. Global free9 conclusion uses the previously proved generic dimension9 plus torsionfree kernel; no unverified GB specialization assumed.')
    Path(str(base)+'.json').write_text(json.dumps(report,indent=2)+'\n');print('PASSED',report['passed'],'SECONDS',report['seconds'],'RSS',report['peak_RSS_KB'],flush=True)
    if not report['passed']:raise SystemExit(75)
if __name__=='__main__':main()
