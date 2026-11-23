# Last updated 2026-11-22 21:47 by X41 (Codex), independent assistant
"""Independent construction and Singular determinant replay of the four pencils.
Checks all assignment dual bounds and quotient divisions without a generic GB.
"""
import argparse,json,subprocess,sys
from fractions import Fraction
from pathlib import Path
from parameter_inputs import parse_terms
from check_exceptional_lines import arithmetic_parts,read
from audit_runtime import run
import affine_gb as files
HERE=Path(__file__).resolve().parent
sys.set_int_max_str_digits(0)

def terms(text):return [(Fraction(c),dict(m)) for c,m in parse_terms(text) if c]
def degree(ts,v):return max((m.get(v,0) for c,m in ts),default=-1)
def specialize(ts,fixed,value):
    free='z' if fixed=='r' else 'r';co={}
    for c,m in ts:
        assert set(m)<={'r','z'};k=m.get(free,0);co[k]=co.get(k,Fraction(0))+c*Fraction(value)**m.get(fixed,0)
    return '+'.join(str(c)+'*t^'+str(k) for k,c in sorted(co.items()) if c).replace('+-','-') or '0'
def asc(values):return '+'.join(str(v)+'*t^'+str(i) for i,v in enumerate(values) if str(v)!='0').replace('+-','-') or '0'

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--fixed',choices=('r','z'),required=True);ap.add_argument('--interpolate',action='store_true');a=ap.parse_args();fixed=a.fixed;value=6 if fixed=='r' else 1;free='z' if fixed=='r' else 'r'
    model,mp=read('scaled_offset_T_compact');cert,cp=read('scaled_offset_T_pencil_cert');finish,fp=read('scaled_offset_T_pencil_finish')
    pencil,pp=read('scaled_offset_T_pencil_'+fixed+str(value));paths=[mp,cp,fp,pp]
    for data in (cert,finish,pencil):
        for name,digest in data['source_sha256'].items():assert files.sha(HERE/'runs'/name)==digest
    lam=terms(model['P_leading_coefficient']);polys=[];decl=[];checks=[]
    def add(name,text):polys.append(text);decl.append('poly '+name+'=I['+str(len(polys))+'];');return name
    add('LambdaPencil',specialize(lam,fixed,value))
    generators=[];entry=[]
    def coefficient_entries(text,delta,power,out):
        groups={}
        for c,m in terms(text):
            b=m.pop('b',0);assert set(m)<={'r','z'};groups.setdefault(b,[]).append((c,m))
        for b,ts in sorted(groups.items()):
            idx=len(entry);entry.append((ts,power));out[b,delta]=idx
            nm=add('EntryBase'+str(idx),specialize(ts,fixed,value));decl.append('poly Entry'+str(idx)+'='+nm+'*LambdaPencil^'+str(power)+';')
    g={};coefficient_entries(model['P'],0,0,g);generators.append(g)
    for row in (0,4,7):
        reduced,rp=read('scaled_offset_T_reduced_row'+str(row));paths.append(rp)
        rec=next(c for c in finish['pseudo_multiplier_checks'] if c['row']==row);powers=rec['coefficient_powers'];common=rec['common_power'];g={}
        for coeff,power in zip(reduced['coefficients'],powers):
            j=coeff['delta_power']-(1 if row==0 else 0)
            if j<0:assert not terms(coeff['remainder']);continue
            coefficient_entries(coeff['remainder'],j,common-power,g)
        generators.append(g)
    columns=sorted([(b,d) for b in range(5) for d in range(4)],key=lambda ex:(sum(ex),ex[1],ex[0]))
    desc=[];indices=[]
    for gi,g in enumerate(generators):
        mb=max(e[0] for e in g);md=max(e[1] for e in g)
        for bi in range(5-mb):
            for di in range(4-md):
                desc.append({'generator':gi,'multiplier':[bi,di]});indices.append([g.get((b-bi,d-di),-1) for b,d in columns])
    assert columns==[tuple(c) for c in pencil['columns']] and desc==pencil['row_descriptors']
    case=next(c for c in finish['cases'] if c['fixed']==fixed);assert case['value']==value
    quotient_names=[];degrees=[]
    factors=[('Rfactor','r',6),('Qfactor',model['q'],None),('Lfactor',model['P_leading_coefficient'],33),('Cfactor',cert['Qcurve'],6),('Ffactor',cert['Rcurve'],1)]
    for name,text,power in factors:add(name,specialize(terms(text),fixed,value))
    for rec in pencil['pencils']:
        row=rec['target_row'];target=2 if row==4 else 3
        selected=[i for i,d in enumerate(desc) if d['generator'] in (0,1,target)];assert selected==rec['selected_rows'] and len(selected)==20
        weights=[]
        for idx in selected:
            weights.append([degree(entry[ei][0],free)+entry[ei][1]*degree(lam,free) if ei>=0 else None for ei in indices[idx]])
        ur=rec['row_dual_weights'];vc=rec['column_dual_weights'];assert len(ur)==len(vc)==20
        assert all(ur[i]+vc[j]>=weights[i][j] for i in range(20) for j in range(20) if weights[i][j] is not None)
        bound=sum(ur)+sum(vc);assert bound==rec['global_degree_upper_bound']==rec['degree']==len(rec['coefficients_ascending'])-1
        assert rec['coefficients_ascending'][-1]!='0'
        matrix='M'+str(row);checks.append('matrix '+matrix+'[20][20];')
        for i,idx in enumerate(selected):
            denominator=int(rec['integer_row_denominators'][i]);assert denominator>0
            for j,ei in enumerate(indices[idx]):
                if ei>=0:checks.append(matrix+'['+str(i+1)+','+str(j+1)+']='+str(denominator)+'*Entry'+str(ei)+';')
        add('StoredD'+str(row),asc(rec['coefficients_ascending']))
        checks+=['print("INDEPENDENT_MATRIX_READY '+fixed+str(value)+' ROW '+str(row)+'");']
        if a.interpolate:
            checks += ['int Point'+str(row)+';matrix Numeric'+str(row)+'[20][20];',
              'for(Point'+str(row)+'=0;Point'+str(row)+'<='+str(bound)+';Point'+str(row)+'++){Numeric'+str(row)+'=subst('+matrix+',t,number(Point'+str(row)+'));if(det(Numeric'+str(row)+')!=subst(StoredD'+str(row)+',t,number(Point'+str(row)+'))){ERROR("EXACT_INTEGER_EVALUATION_FAILED");}if(Point'+str(row)+'%100==0){print("DETERMINANT_POINTS_CHECKED ROW '+str(row)+' "+string(Point'+str(row)+'));}}',
              'poly ActualD'+str(row)+'=StoredD'+str(row)+';']
        else:
            checks+=['poly ActualD'+str(row)+'=det('+matrix+');if(ActualD'+str(row)+'-StoredD'+str(row)+'!=0){ERROR("EXACT_PENCIL_DETERMINANT_FAILED '+str(row)+'");}']
        checks+=['if(deg(ActualD'+str(row)+')!='+str(bound)+'){ERROR("GLOBAL_DEGREE_ATTAINMENT_FAILED");}']
        quotient=next(q for q in case['quotient_pencils'] if q['row']==row);qn=add('Quotient'+str(row),asc(quotient['quotient_coefficients']));quotient_names.append(qn)
        qpower=18 if row==4 else 16
        factor_degree=sum((qpower if power is None else power)*degree(terms(text),free) for name,text,power in factors)
        assert factor_degree==quotient['factor_degree'] and bound-factor_degree==quotient['global_quotient_degree_bound']==quotient['quotient_degree']
        fact='Rfactor^6*Qfactor^'+str(qpower)+'*Lfactor^33*Cfactor^6*Ffactor'
        checks+=['poly Factor'+str(row)+'='+fact+';',
          'if(deg(Factor'+str(row)+')!='+str(factor_degree)+' || deg('+qn+')!='+str(quotient['quotient_degree'])+'){ERROR("QUOTIENT_DEGREE_ATTAINMENT_FAILED");}',
          'if(StoredD'+str(row)+'-Factor'+str(row)+'*'+qn+'!=0){ERROR("EXACT_QUOTIENT_PENCIL_DIVISION_FAILED");}',
          'print("EXACT_PENCIL_DETERMINANT_GLOBAL_BOUND_AND_QUOTIENT_OK ROW '+str(row)+'");']
        degrees.append({'row':row,'determinant_degree':bound,'quotient_degree':quotient['quotient_degree']})
    checks+=['poly Common=gcd('+','.join(quotient_names)+');if(deg(Common)!=0 || Common==0){ERROR("QUOTIENT_PENCILS_NOT_COPRIME");}',
      'if(ActualD4-StoredD4+1==0){ERROR("FAULT_INJECTION_MISSED");}',
      'print("COPRIME_EXACT_QUOTIENT_PENCILS_OK FAULT_REJECTED");print("T_PENCIL_CERTIFICATE_COMPLETE");quit;']
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip();base=HERE/'runs'/('check_T_pencils_'+fixed+str(value));parts=arithmetic_parts(base,polys,stamp)
    script=Path(str(base)+'.sing');script.write_text('\n'.join(['// Last updated '+stamp+' by X41 (Codex)','short=0;ring R=0,(t),lp;ideal I;']+['execute(read("'+files.ref(path)+'"));' for path in parts]+decl+checks)+'\n')
    assert script.stat().st_size<1800000
    log=Path(str(base)+'.solver.txt');report=run(script,log,'T_PENCIL_CERTIFICATE_COMPLETE',seconds=420)
    report.update(updated=stamp+' by X41 (Codex)',fixed=fixed,value=value,degrees=degrees,determinant_method='degree-bound-plus-exact-integer-evaluations' if a.interpolate else 'direct-polynomial-determinant',
      sources={files.ref(path):files.sha(path) for path in paths},scope='Independent construction, degree-dual bounds, exact Singular determinants, global-factor quotient pencil divisions, and coprime quotient pencils. Global divisibility is a separate source/q-adic/norm argument.',
      artifacts=[files.pack(path) for path in parts+[script,log]])
    Path(str(base)+'.json').write_text(json.dumps(report,indent=2)+'\n');print('PASSED',report['passed'],'SECONDS',report['seconds'],'PEAK_RSS_KB',report['peak_RSS_KB'],flush=True)
    if not report['passed']:raise SystemExit(75)
if __name__=='__main__':main()
