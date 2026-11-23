# Last updated 2026-11-22 21:41 by X41 (Codex), independent assistant
"""Independent source, pseudo-reduction and global norm-factor identities.
Only exact polynomial arithmetic/resultants/gcds in Singular; no GB.
"""
import json,subprocess
from pathlib import Path
from parameter_inputs import parse_terms
from check_exceptional_lines import arithmetic_parts,expanded,read
from audit_runtime import run
import affine_gb as files
HERE=Path(__file__).resolve().parent

def main():
    names=['scaled_offset_T_compact','scaled_offset_T_alternative','scaled_offset_T_pencil_cert','scaled_offset_T_pencil_finish',
      'scaled_offset_T_norm_factors','scaled_offsets_full','scaled_affine11','affine11']
    loaded={name:read(name) for name in names}
    for row in (0,4,7):
        for stem in ('scaled_offset_T_compact_row','scaled_offset_T_reduced_row'):loaded[stem+str(row)]=read(stem+str(row))
    for label in ('L','J','V'):loaded['scaled_offset_T_norm_'+label]=read('scaled_offset_T_norm_'+label)
    model,alt,cert,finish,norms,offset,scaled,affine=[loaded[n][0] for n in names]
    for name,(data,path) in loaded.items():
        hashes=data.get('source_sha256')
        if isinstance(hashes,dict):
            for basename,digest in hashes.items():assert files.sha(HERE/'runs'/basename)==digest,'changed source '+basename
    assert offset['source_sha256']==files.sha(loaded['scaled_affine11'][1]) and scaled['source_sha256']==files.sha(loaded['affine11'][1])
    polys=[];decl=[];checks=[];units=[]
    def add(name,text):polys.append(expanded(text));decl.append('poly '+name+'=I['+str(len(polys))+'];');return name
    def check(expr,label):checks.append('if(('+expr+')!=0){ERROR("'+label+'");}')
    def unit(text,name):add(name,text);checks.append('assertUnit('+name+');');units.append(name)
    for name,key in [('P','P'),('Lam','P_leading_coefficient'),('q','q'),('C','C')]:add(name,model[key])
    check('q-(2*r-3*z+6)','Q_PARAMETER_DEFINITION')
    for j,s in enumerate(model['direction']):add('Pi'+str(j),s)
    for j,s in enumerate(alt['direction']):add('Alt'+str(j),s)
    bylabel={(row['stage'],row['label']):row['polynomial'] for row in affine['rows']}
    add('Den',offset['common_denominator']);check('Den-12*r','OFFSET_DENOMINATOR')
    for j,s in enumerate(offset['images_numerators']):add('Image'+str(j),s)
    check('Image0-(12*r*V+12*(8*A+8-14*r+r^3+8*z-6*r*z))','OFFSET_MAP_S')
    check('Image1-(12*r*U+6*r*(r-4))','OFFSET_MAP_R2')
    check('Image2-(12*r*W+24*(r-4)*A+3*r^4-18*r^3-18*r^2+180*r-96+z*(-16*r^2+108*r-96))','OFFSET_MAP_R3')
    for row in (0,4,7):
        data=loaded['scaled_offset_T_compact_row'+str(row)][0];red=loaded['scaled_offset_T_reduced_row'+str(row)][0]
        original=offset['rows'][row];src=scaled['rows'][row]
        assert data['source_row']==row and data['labels']==original['labels']==src['labels']
        assert red['source_row']==row
        back={};groups={};degree=original['clearing_power']
        for co,mon in parse_terms(src['polynomial']):
            h=src['weight_max']-mon.get('r',0)-2*mon.get('S',0)-mon.get('R2',0)-3*mon.get('R3',0)-3*mon.get('A',0)-5*mon.get('B',0)-2*mon.get('z',0);assert h>=0
            ex=(h,mon.get('r',0),mon.get('S',0),mon.get('R2',0),mon.get('R3',0),mon.get('A',0),mon.get('B',0));assert ex not in back;back[ex]=co
            ex=tuple(mon.pop(v,0) for v in ('S','R2','R3'));assert sum(ex)<=degree
            groups.setdefault(ex,[]).append(str(co)+''.join('*'+v+'^'+str(e) for v,e in mon.items()))
        for label in src['labels']:
            expected={tuple(mon.get(v,0) for v in ('h0','g0','vs1','vr2','vr3','a2v','a3v')):co for co,mon in parse_terms(bylabel[tuple(label)])};assert back==expected
        expr=[]
        for k,(ex,terms) in enumerate(groups.items()):
            nm=add('SC'+str(row)+'_'+str(k),'+'.join(terms));expr.append(nm+'*Den^'+str(degree-sum(ex))+''.join('*Image'+str(j)+'^'+str(e) for j,e in enumerate(ex)))
        add('Offset'+str(row),original['polynomial']);unit(original['removed_unit'],'ShiftUnit'+str(row))
        check('+'.join(expr)+'-ShiftUnit'+str(row)+'*Offset'+str(row),'ORIGINAL_WEIGHT_AND_SHIFT_'+str(row))
        groups={};maxa=0;maxq=0
        for co,mon in parse_terms(original['polynomial']):
            ex=tuple(mon.pop(v,0) for v in ('U','V','W'));a=mon.pop('A',0);bb=mon.pop('B',0)
            assert set(mon)<={'r','z'};maxa=max(maxa,a);maxq=max(maxq,a+2*bb)
            groups.setdefault((ex,a,bb),[]).append(str(co)+''.join('*'+v+'^'+str(e) for v,e in mon.items()))
        assert maxa==data['clearing_16_power'] and maxq==data['clearing_q_power']
        coeffs=[[] for _ in data['delta_coefficients']]
        for k,((ex,a,bb),terms) in enumerate(groups.items()):
            nm=add('CC'+str(row)+'_'+str(k),'+'.join(terms))
            coeffs[sum(ex)].append(nm+'*(-C)^'+str(a)+'*number(16)^'+str(maxa-a)+'*q^'+str(maxq-a-2*bb)+'*b^'+str(bb)+''.join('*Pi'+str(j)+'^'+str(e) for j,e in enumerate(ex)))
        unit(data['removed_parameter_unit'],'CompactUnit'+str(row))
        powers=[]
        for j,text in enumerate(data['delta_coefficients']):
            nm=add('G'+str(row)+'C'+str(j),text);check(('+'.join(coeffs[j]) or '0')+'-CompactUnit'+str(row)+'*'+nm,'ACTUAL_COMPACT_SOURCE_'+str(row)+'_'+str(j))
            rec=red['coefficients'][j];assert rec['delta_power']==j
            for suffix,key in (('M','multiplier'),('Q','P_quotient'),('R','remainder')):add('Red'+str(row)+'_'+str(j)+suffix,rec[key])
            check('Red'+str(row)+'_'+str(j)+'M*'+nm+'-Red'+str(row)+'_'+str(j)+'Q*P-Red'+str(row)+'_'+str(j)+'R','EXACT_PSEUDO_REDUCTION_'+str(row)+'_'+str(j))
            assert all(mon.get('b',0)<=2 for co,mon in parse_terms(rec['remainder']))
            pwr=finish['pseudo_multiplier_checks'][[0,4,7].index(row)]['coefficient_powers'][j];powers.append(pwr)
            check('Red'+str(row)+'_'+str(j)+'M-Lam^'+str(pwr),'ONLY_LAMBDA_PSEUDO_MULTIPLIER_'+str(row)+'_'+str(j))
        assert max(powers)==(3 if row==0 else 5)
        checks.append('print("EXACT_ORIGINAL_COMPACT_ROW_AND_PSEUDO_REDUCTIONS_OK '+str(row)+'");')
    check('G0C0','ROW_ZERO_HAS_NO_CONSTANT')
    # Leading b coefficient from source support, independently extracted.
    terms=parse_terms(model['P']);assert max(mon.get('b',0) for co,mon in terms)==3
    lc='+'.join(str(co)+''.join('*'+v+'^'+str(e) for v,e in mon.items() if v!='b') for co,mon in terms if mon.get('b',0)==3)
    add('ActualLam',lc);check('Lam-ActualLam','ACTUAL_CUBIC_LEADING_COEFFICIENT')
    add('J',cert['J']);add('Qc',cert['Qcurve']);add('Rc',cert['Rcurve'])
    for rec in cert['direction_proportionality']:
        j=rec['component'];add('Prop'+str(j),rec['P_quotient']);check('Pi'+str(j)+'*Alt0-Pi0*Alt'+str(j)+'-P*Prop'+str(j),'EXACT_KERNEL_PROPORTIONALITY_'+str(j))
    assert sorted(r['component'] for r in cert['direction_proportionality'])==[1,2]
    for rec in cert['top_scalar_divisions']:
        row=rec['row'];add('TopQuot'+str(row),rec['g3_over_J']);check('G'+str(row)+'C3-J*TopQuot'+str(row),'CUBIC_TOP_J_DIVISION_'+str(row))
    for label in ('L','J','V'):
        norm=loaded['scaled_offset_T_norm_'+label][0];add('Target'+label,norm['target']);add('Norm'+label,norm['norm']);check('resultant(P,Target'+label+',b)-Norm'+label,'EXACT_NORM_'+label)
        check('Target'+label+'-'+('G0C1' if label=='L' else 'J'),'ACTUAL_NORM_TARGET_'+label) if label!='V' else None
        rec=next(r for r in norms['factorizations'] if r['target']==label);expr=[rec['unit']]
        for i,(factor,power) in enumerate(rec['factors']):add('NF'+label+str(i),factor);expr.append('NF'+label+str(i)+'^'+str(power))
        check('Norm'+label+'-'+ '*'.join('('+s+')' for s in expr),'EXACT_NORM_FACTORIZATION_'+label)
    qf=loaded['scaled_offset_T_norm_J'][0]['Q_factorization'];expr=[qf['unit']]
    for j,(text,power) in enumerate(qf['factors']):add('QFactor'+str(j),text);expr.append('QFactor'+str(j)+'^'+str(power))
    check('G0C2-'+ '*'.join('('+s+')' for s in expr),'EXACT_SCALAR_Q_FACTORIZATION')
    checks += ['ideal Jideal=J;attrib(Jideal,"isSB",1);if(reduce(G0C2,Jideal)!=0){ERROR("Q_NOT_DIVISIBLE_BY_J");}',
      'poly NJ=NormJ/(Qc*Rc);if(deg(NJ)!=0 || NJ==0 || NJ*Qc*Rc!=NormJ){ERROR("EXACT_J_NORM_CURVES_FAILED");}',
      'poly LJgcd=gcd(NormL,NormJ);if(LJgcd*leadcoef(Qc)-Qc*leadcoef(LJgcd)!=0){ERROR("L_J_SHARED_CURVE_FAILED");}']
    add('OldNorm',cert['norm_old_U']);add('AltNorm',cert['norm_alternative_U'])
    check('resultant(P,Pi0,b)-OldNorm','EXACT_OLD_U_NORM');check('resultant(P,Alt0,b)-AltNorm','EXACT_ALTERNATIVE_U_NORM')
    checks+=['poly OldRest=OldNorm/Qc;if(OldRest*Qc!=OldNorm || deg(gcd(OldRest,Qc))!=0 || deg(gcd(AltNorm,Qc))!=0){ERROR("QC_EXACT_NORM_VALUATION_FAILED");}',
      'poly Guard=r*z*(r+8)*(r+16)*(r-2)*(r-8)*q*Lam;if(deg(gcd(Qc,Rc))!=0 || deg(gcd(Qc,Guard))!=0 || deg(gcd(Rc,Guard))!=0){ERROR("GLOBAL_DIVISOR_COPRIMALITY_FAILED");}',
      'print("EXACT_SOURCE_NORMS_AND_GLOBAL_QC_RC_DIVISIBILITY_DATA_OK");ideal Rtwo=r^2;attrib(Rtwo,"isSB",1);poly LowL=reduce(G0C1,Rtwo);poly LowQ=reduce(G0C2,Rtwo);poly SS;poly Qpower;']
    for row in (4,7):
        checks+=['SS=reduce(G'+str(row)+'C3,Rtwo);Qpower=1;']
        for j in (2,1,0):checks.append('Qpower=reduce(Qpower*LowQ,Rtwo);SS=reduce(-LowL*SS+G'+str(row)+'C'+str(j)+'*Qpower,Rtwo);')
        check('SS','GLOBAL_RAW_SCALAR_R_SQUARED_'+str(row))
    checks+=['if(SS+1==0){ERROR("FAULT_INJECTION_MISSED");}','print("T_SOURCE_AND_GLOBAL_FACTOR_CERTIFICATE_COMPLETE");quit;']
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip();base=HERE/'runs/check_T_source';parts=arithmetic_parts(base,polys,stamp)
    unitproc='proc assertUnit(poly f){if(f==0){ERROR("ZERO_SOURCE_UNIT");}list factors=r,z,r+8,r+16,r-2,r-8,2*r-3*z+6;int k;ideal divisor;for(k=1;k<=size(factors);k++){divisor=factors[k];attrib(divisor,"isSB",1);while(deg(f)>0 && reduce(f,divisor)==0){f=f/factors[k];}}if(deg(f)!=0 || f==0){ERROR("UNDECLARED_SOURCE_DIVISOR");}return(1);}'
    script=Path(str(base)+'.sing');script.write_text('\n'.join(['// Last updated '+stamp+' by X41 (Codex)','short=0;ring R=0,(b,r,z,U,V,W,A,B),lp;ideal I;',unitproc]+['execute(read("'+files.ref(p)+'"));' for p in parts]+decl+checks)+'\n')
    assert script.stat().st_size<1800000
    log=Path(str(base)+'.solver.txt');report=run(script,log,'T_SOURCE_AND_GLOBAL_FACTOR_CERTIFICATE_COMPLETE',seconds=480)
    report.update(updated=stamp+' by X41 (Codex)',sources={files.ref(path):files.sha(path) for d,path in loaded.values()},original_rows=[0,4,7],source_parameter_unit_checks=len(units),
      scope='Exact independent original affine-weight/offset/compact source identities, Lambda-only pseudo-reductions, norms/proportionality/global factor data and r² scalar divisibility. q-adic multiplicities and determinant pencils are separate checks.',
      artifacts=[files.pack(path) for path in parts+[script,log]])
    Path(str(base)+'.json').write_text(json.dumps(report,indent=2)+'\n');print('PASSED',report['passed'],'SECONDS',report['seconds'],'PEAK_RSS_KB',report['peak_RSS_KB'],flush=True)
    if not report['passed']:raise SystemExit(75)
if __name__=='__main__':main()
