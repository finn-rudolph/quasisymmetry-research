# Last updated 2026-11-22 23:45 by X41 (Codex), independent assistant
"""Independent Singular replay of the entire stage10 source/case-split chain."""
import json,subprocess,itertools
from pathlib import Path
from fractions import Fraction
from parameter_inputs import parse_terms
from check_exceptional_lines import arithmetic_parts,expanded,read
from check_guard_on_exact import determinant
from audit_runtime import run
import affine_gb as files
HERE=Path(__file__).resolve().parent
def main():
    names=['scaled_offsets_full10','scaled_offsets_stage10_filtered','scaled_affine10','affine10','scaled_offset_module_stage10_cubic','stage10_linear_minors','stage10_source_link','scaled_offset_scalar','scaled_offset_scalar09','stage10_background_probe']
    loaded=[read(n) for n in names];offset,filtered,scaled,affine,module,minor,link,scalar,scalar09,bg=[q[0] for q in loaded]
    assert offset['source_sha256']==files.sha(loaded[2][1]) and scaled['source_sha256']==files.sha(loaded[3][1])
    assert module['source_sha256']==files.sha(loaded[1][1])
    for rec in link['files']:assert files.sha(HERE/'runs'/rec['file'])==rec['sha256']
    monomials=module['monomials'];assert monomials[-3:]==[[1,0,0],[0,1,0],[0,0,1]]
    assert len({tuple(m) for m in monomials})==len(monomials) and all(1<=sum(m)<=3 for m in monomials)
    bylabel={(q['stage'],q['label']):q['polynomial'] for q in affine['rows']};polys=[];decl=[];checks=[];serial=0;integral=0
    def add(prefix,text):
        nonlocal serial,integral
        serial+=1;name=prefix+str(serial);text=expanded(text).replace('+-','-')
        for co,ex in parse_terms(text):assert co.denominator%65521;integral+=1
        polys.append(text);decl.append('poly '+name+'=I['+str(len(polys))+'];');return name
    def eq(expr,label):checks.append('if(('+expr+')!=0){ERROR("'+label+'");}')
    def unit(text):
        terms=parse_terms(expanded(text));value=Fraction(0)
        for co,m in terms:assert set(m)<={'r','z'};value+=co*6**m.get('r',0)
        assert value and value.numerator%65521 and value.denominator%65521
        name=add('Unit',text);checks.append('assertUnit('+name+');');return name
    def row(prefix,coefficients,mons=monomials):
        assert len(coefficients)==len(mons);name=prefix;terms=[]
        for j,(text,ex) in enumerate(zip(coefficients,mons)):
            if text=='0':continue
            assert all(set(m)<={'A','B','r','z'} for co,m in parse_terms(text))
            c=add('Coef',text);terms.append(c+''.join('*'+v+'^'+str(e) for v,e in zip(('U','V','W'),ex) if e))
        checks.append('poly '+name+'='+('+'.join(terms) or '0')+';');return name
    den=add('Den',offset['common_denominator']);eq(den+'-12*r','SHIFT_DENOMINATOR');images=[add('Image',v) for v in offset['images_numerators']]
    expected=['12*r*V+12*(8*A+8-14*r+r^3+8*z-6*r*z)','12*r*U+6*r*(r-4)','12*r*W+24*(r-4)*A+3*r^4-18*r^3-18*r^2+180*r-96+z*(-16*r^2+108*r-96)']
    for i,s in enumerate(expected):eq(images[i]+'-('+s+')','INVERTIBLE_LOW_NORMAL_SHIFT_'+str(i))
    originals=[];assert len(offset['rows'])==len(filtered['rows'])==len(scaled['rows'])==17
    for i,(rr,ff,src) in enumerate(zip(offset['rows'],filtered['rows'],scaled['rows'])):
        assert rr['labels']==src['labels'] and all(label[0]<=10 for label in src['labels'])
        raw=add('Original',rr['polynomial']);originals.append(raw);eq(raw+'-'+add('Filtered',ff['polynomial']),'NO_STAGE11_CONSTRAINT_'+str(i))
        back={};groups={};degree=rr['clearing_power']
        for co,mon in parse_terms(src['polynomial']):
            h=src['weight_max']-mon.get('r',0)-2*mon.get('S',0)-mon.get('R2',0)-3*mon.get('R3',0)-3*mon.get('A',0)-5*mon.get('B',0)-2*mon.get('z',0);assert h>=0
            m=(h,mon.get('r',0),mon.get('S',0),mon.get('R2',0),mon.get('R3',0),mon.get('A',0),mon.get('B',0));assert m not in back;back[m]=co
            ex=tuple(mon.pop(n,0) for n in ('S','R2','R3'));assert sum(ex)<=degree
            groups.setdefault(ex,[]).append(str(co)+''.join('*'+v+'^'+str(e) for v,e in mon.items()))
        for label in src['labels']:
            target={tuple(mon.get(n,0) for n in ('h0','g0','vs1','vr2','vr3','a2v','a3v')):co for co,mon in parse_terms(bylabel[tuple(label)])};assert back==target
        terms=[]
        for ex,cf in groups.items():terms.append(add('SourceCoeff','+'.join(cf))+'*'+den+'^'+str(degree-sum(ex))+''.join('*'+images[k]+'^'+str(e) for k,e in enumerate(ex)))
        u=unit(rr['removed_unit']);eq('+'.join(terms)+'-'+u+'*'+raw,'ALL_ORIGINAL_WEIGHT_SHIFT_'+str(i))
    ids={}
    for rec in module['initial']:
        assert 'parent' not in rec;idx=rec['source_index'];assert rec['labels']==filtered['rows'][idx]['labels']
        assert [label for label in rec['labels'] if label[0]<=10]==offset['rows'][idx]['labels']
        name=row('Current'+str(idx),rec['coefficients']);ids[rec['id']]=name;eq(name+'-'+originals[idx],'INITIAL_STAGE10_SOURCE_'+str(idx))
    for k,step in enumerate(module['steps']):
        mult=[add('Multiplier',s) for s in step['multipliers']];u=unit(step['removed_parameter_unit']);after=row('After'+str(k),step['row_after'])
        eq(mult[0]+'*'+ids[step['row']]+'-'+mult[1]+'*'+ids[step['pivot']]+'-'+u+'*'+after,'NECESSARY_MODULE_OPERATION_'+str(k));checks.append(ids[step['row']]+'='+after+';')
    rows=[]
    for k,rec in enumerate(module['linear_consequences']):
        name=row('Final'+str(k),rec['coefficients'],monomials[-3:]);eq(name+'-'+ids[rec['id']],'NECESSARY_LINEAR_'+str(k));rows.append([add('MatrixEntry',s) for s in rec['coefficients']])
    T=add('T',minor['T_scaled']);E=add('E',minor['common_divided_by_T']);eq(add('Common',minor['common_after_parameter_units'])+'-'+T+'*'+E,'COMMON_TE')
    eq(determinant([rows[i] for i in [0,1,4]])+'-(27/5)*r^2*(r+8)^2*'+T+'*'+E,'SINGLE_ACTUAL_MINOR_TE')
    assert len(link['all_minor_quotients_by_E'])==20
    assert link['all_maximal_minors_divisible_by_TE']
    for rec in link['all_minor_quotients_by_E']:
        quotient=add('MinorQuotient',rec['quotient_by_E']);eq(determinant([rows[i] for i in rec['rows']])+'-'+E+'*'+quotient,'ALL_MINORS_DIVISIBLE_E')
        eq(quotient+'-'+T+'*'+add('TEMinorQuotient',rec['quotient_by_TE']),'ALL_MINORS_DIVISIBLE_TE')
    bgp={k:add('Background'+k,s) for k,s in bg['polynomials'].items()};eq(T+'-'+bgp['T'],'T_SOURCE');eq(E+'-'+bgp['E'],'E_SOURCE')
    for si,d in enumerate([scalar,scalar09]):
        direction=[add('Direction',s) for s in d['direction']];u=unit(d['cross_removed_parameter_unit']);a,b=rows[:2]
        cross=[a[1]+'*'+b[2]+'-'+a[2]+'*'+b[1],a[2]+'*'+b[0]+'-'+a[0]+'*'+b[2],a[0]+'*'+b[1]+'-'+a[1]+'*'+b[0]]
        for expr,v in zip(cross,direction):eq(expr+'-'+u+'*'+v,'ACTUAL_SOURCE_COFACTOR')
        ls=[];qs=[]
        for rec in d['equations']:
            linear=add('Linear',rec['linear']);quadratic=add('Quadratic',rec['quadratic']);l=add('PrimitiveLinear',rec['primitive_linear']);q=add('PrimitiveQuadratic',rec['primitive_quadratic']);ls.append(l);qs.append(q);u=unit(rec['common'])
            expr=originals[rec['source_index']]
            for v,dd in zip(('U','V','W'),direction):expr='subst('+expr+','+v+',delta*'+dd+')'
            eq(expr+'-delta*'+linear+'-delta^2*'+quadratic,'ORIGINAL_SCALAR_SUBSTITUTION_'+str(rec['source_index']));eq(linear+'-'+u+'*'+l,'SCALAR_LINEAR_UNIT');eq(quadratic+'-'+u+'*'+q,'SCALAR_QUADRATIC_UNIT')
            checks.append('if(reduce('+q+',Jideal)!=0){ERROR("COMMON_J_DIVISOR");}')
        if si==0:eq(ls[0]+'-'+bgp['L'],'L0_SOURCE')
        H=add('Compatibility',d['primitive_consistency']);eq(H+'-('+ls[0]+'*'+qs[1]+'-'+ls[1]+'*'+qs[0]+')','SCALAR_COMPATIBILITY')
        fac=d['consistency_factorization'];prod='('+fac['unit']+')'
        for f,k in fac['factors']:prod+='*'+add('Factor',f)+'^'+str(k)
        eq(H+'-'+prod,'COMPLETE_COMPATIBILITY_FACTORS');u=unit(link['checked_scalar_links'][si]['compatibility_unit']);eq(add('Jsource',link['checked_scalar_links'][si]['J'])+'-'+bgp['J'],'COMMON_J_SOURCE');eq(H+'-'+u+'*'+bgp['J']+'*'+bgp['R' if si==0 else 'S'],'EXACT_JR_JS_COMPATIBILITY')
    # Jideal is a one-generator Groebner basis in any global monomial order.
    checks.insert(next(i for i,s in enumerate(checks) if 'COMMON_J_DIVISOR' in s),'ideal Jideal='+bgp['J']+';attrib(Jideal,"isSB",1);')
    checks+=['if('+T+'-'+bgp['T']+'+1==0){ERROR("FAULT_NOT_REJECTED");}','print("STAGE10_SOURCE_CASE_SPLIT_COMPLETE FAULT_REJECTED");quit;']
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip();base=HERE/'runs/check_stage10_sources';parts=arithmetic_parts(base,polys,stamp)
    proc='proc assertUnit(poly f){list fs=r,z,r+8,r+16,r-2,r-8;int i;ideal dd;if(f==0){ERROR("ZERO_UNIT");}for(i=1;i<=size(fs);i++){dd=fs[i];attrib(dd,"isSB",1);while(deg(f)>0 && reduce(f,dd)==0){f=f/fs[i];}}if(deg(f)!=0 || f==0){ERROR("UNRECORDED_PARAMETER_FACTOR");}return(1);}'
    script=Path(str(base)+'.sing');script.write_text('\n'.join(['// Last updated '+stamp+' by X41 (Codex)','ring R=0,(U,V,W,delta,A,B,r,z),lp;short=0;ideal I;',proc]+['execute(read("'+files.ref(p)+'"));' for p in parts]+decl+checks)+'\n');assert script.stat().st_size<1800000
    log=Path(str(base)+'.solver.txt');report=run(script,log,'STAGE10_SOURCE_CASE_SPLIT_COMPLETE',seconds=10500)
    report.update(updated=stamp+' by X41 (Codex)',sources={files.ref(p):files.sha(p) for d,p in loaded},original_rows=17,module_operations=len(module['steps']),linear_rows=6,minor_identities=20,p_integral_coefficients=integral,artifacts=[files.pack(p) for p in parts+[script,log]])
    Path(str(base)+'.json').write_text(json.dumps(report,indent=2)+'\n');print('PASS',report['passed'],'SECONDS',report['seconds'],'RSS',report['peak_RSS_KB'],flush=True)
    if not report['passed']:raise SystemExit(75)
if __name__=='__main__':main()
