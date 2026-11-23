# Last updated 2026-11-22 20:34 by X41 (Codex), independent assistant
"""Independent source-to-short-linear-matrix replay for the C-free K chart."""
import json,gzip,subprocess
from fractions import Fraction
from pathlib import Path
from parameter_inputs import parse_terms
from check_exceptional_lines import arithmetic_parts,expanded
from audit_runtime import run
import affine_gb as files
HERE=Path(__file__).resolve().parent
def read(name):
    p=HERE/'runs'/(name+'.json.gz');return json.loads(gzip.decompress(p.read_bytes())),p
def monomial(co,mon):return str(co)+''.join('*'+n+'^'+str(e) for n,e in mon.items() if e)
def main():
    loaded=[read(n) for n in ('scaled_offset_short','scaled_offsets_full','scaled_affine11','affine11','scaled_offset_rank','offset11_linear_certificate')]
    short,offset,scaled,affine,rank,old=[item[0] for item in loaded];paths=[item[1] for item in loaded]
    assert short['source_sha256'][paths[1].name]==files.sha(paths[1]) and short['source_sha256'][paths[4].name]==files.sha(paths[4])
    assert offset['source_sha256']==files.sha(paths[2]) and scaled['source_sha256']==files.sha(paths[3])
    assert rank['source_sha256'][paths[5].name]==files.sha(paths[5])
    old_by_label={(row['stage'],row['label']):row['polynomial'] for row in affine['rows']}
    polys=[];decl=[];checks=[]
    def add(name,text):polys.append(expanded(text));decl.append('poly '+name+'=I['+str(len(polys))+'];')
    def check(expr,label):checks.append('if(('+expr+')!=0){ERROR("'+label+'");}')
    add('Den',short['source_offset_denominator']);check('Den-12*r','OFFSET_DENOMINATOR')
    for i,text in enumerate(short['source_offset_images']):add('Image'+str(i),text)
    check('Image0-(12*r*V+12*(8*A+8-14*r+r^3+8*z-6*r*z))','S_SHIFT')
    check('Image1-(12*r*U+6*r*(r-4))','R2_SHIFT')
    check('Image2-(12*r*W+24*(r-4)*A+3*r^4-18*r^3-18*r^2+180*r-96+z*(-16*r^2+108*r-96))','R3_SHIFT')
    selected=[]
    for rec in short['source_rows']:
        i=rec['index'];selected.append(i);assert rec==offset['rows'][i]
        source=scaled['rows'][i];assert source['labels']==rec['labels'];weight=source['weight_max']
        # Independent inverse weight map checks the selected rows against
        # their unconditional pre-scaling affine polynomials over Q.
        back={}
        for co,mon in parse_terms(source['polynomial']):
            h=weight-mon.get('r',0)-2*mon.get('S',0)-mon.get('R2',0)-3*mon.get('R3',0)-3*mon.get('A',0)-5*mon.get('B',0)-2*mon.get('z',0)
            assert h>=0
            m=(h,mon.get('r',0),mon.get('S',0),mon.get('R2',0),mon.get('R3',0),mon.get('A',0),mon.get('B',0));assert m not in back;back[m]=co
        for label in source['labels']:
            expected={tuple(mon.get(n,0) for n in ('h0','g0','vs1','vr2','vr3','a2v','a3v')):co for co,mon in parse_terms(old_by_label[tuple(label)])}
            assert back==expected
        units=parse_terms(rec['removed_unit']);assert len(units)==1 and units[0][0] and set(units[0][1])<={'r','z'}
        add('f'+str(i),rec['polynomial']);add('Scale'+str(i),rec['removed_unit'])
        degree=max(sum(mon.get(n,0) for n in ('S','R2','R3')) for co,mon in parse_terms(source['polynomial']));assert degree==rec['clearing_power']
        groups={}
        for co,mon in parse_terms(source['polynomial']):
            ex=tuple(mon.pop(n,0) for n in ('S','R2','R3'));groups.setdefault(ex,[]).append(monomial(co,mon))
        terms=[]
        for j,(ex,cf) in enumerate(groups.items()):
            name='Source'+str(i)+'C'+str(j);add(name,'+'.join(cf));terms.append(name+'*Den^'+str(degree-sum(ex))+''.join('*Image'+str(k)+'^'+str(v) for k,v in enumerate(ex)))
        check('+'.join(terms)+'-Scale'+str(i)+'*f'+str(i),'UNCONDITIONAL_SOURCE_SHIFT_'+str(i))
    assert selected==[0,2,3,9,23]
    for i,row in enumerate(short['linear_rows']):
        assert len(row)==3
        for j,text in enumerate(row):
            assert all(not(set(mon)&{'U','V','W'}) for co,mon in parse_terms(text));add('L'+str(i)+'_'+str(j),text)
        checks.append('poly Lin'+str(i)+'=L'+str(i)+'_0*U+L'+str(i)+'_1*V+L'+str(i)+'_2*W;')
    check('Lin0-f2','LINEAR_ROW0')
    check('r*Lin1-6*(f0-f3)','LINEAR_ROW1')
    check('803*(r+8)*Lin2-33*(31*f23-11*f9-2*(r+8)*(10*r-93)*f0)','LINEAR_ROW2')
    add('K',short['K']);add('RankK',rank['K']);check('K-RankK','K_SOURCE')
    add('Mult',short['determinant_multiplier']);check('5511315456*Mult+r^2*(r+8)^2','ONLY_PARAMETER_DETERMINANT_MULTIPLIER')
    checks.append('poly Det=L0_0*(L1_1*L2_2-L1_2*L2_1)-L0_1*(L1_0*L2_2-L1_2*L2_0)+L0_2*(L1_0*L2_1-L1_1*L2_0);')
    check('Det-Mult*K','EXACT_K_DETERMINANT')
    oldtext=max((t for t,e in old['determinant_factors']),key=lambda t:len(parse_terms(t)))
    ts=parse_terms(oldtext);weights={'h0':1,'g0':1,'a2v':3,'a3v':5};assert all(set(mon)<=set(weights) for co,mon in ts)
    weight=max(sum(weights[n]*e for n,e in mon.items()) for co,mon in ts);assert weight==rank['old_K_weight']==22
    terms=[]
    for co,mon in ts:
        gap=weight-sum(weights[n]*e for n,e in mon.items());assert gap%2==0
        terms.append(monomial(co,{'A':mon.get('a2v',0),'B':mon.get('a3v',0),'r':mon.get('g0',0),'z':gap//2}))
    add('OldKScaled','+'.join(terms));add('OldKUnit',rank['old_K_scaling_unit']);assert len(parse_terms(rank['old_K_scaling_unit']))==1 and not parse_terms(rank['old_K_scaling_unit'])[0][1]
    check('OldKScaled-OldKUnit*K','SAME_WEIGHT22_K')
    checks += ['if(Det-Mult*K+1==0){ERROR("FAULT_INJECTION_MISSED");}',
      'print("FIVE_UNCONDITIONAL_SOURCE_SHIFTS_THREE_LINEAR_ROWS_AND_C_FREE_K_OK");print("SCALED_OFFSET_SHORT_COMPLETE");quit;']
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip();base=HERE/'runs/check_scaled_offset_short';chunks=arithmetic_parts(base,polys,stamp)
    lines=['// Last updated '+stamp+' by X41 (Codex)','short=0;ring R=0,(U,V,W,A,B,r,z),lp;ideal I;']+['execute(read("'+files.ref(p)+'"));' for p in chunks]+decl+checks
    script=Path(str(base)+'.sing');script.write_text('\n'.join(lines)+'\n');log=Path(str(base)+'.solver.txt');report=run(script,log,'SCALED_OFFSET_SHORT_COMPLETE',seconds=180)
    report.update(updated=stamp+' by X41 (Codex)',sources={files.ref(p):files.sha(p) for p in paths},source_rows=selected,
      scope='Exact independent selected-source scaling/offset identities, three necessary linear forms and determinant unit*K. On the original parameter chart K!=0 forces all three offsets zero, including C=0. No background is inverted; no finiteness assertion on K=0.',
      artifacts=[files.pack(p) for p in chunks+[script,log]])
    Path(str(base)+'.json').write_text(json.dumps(report,indent=2)+'\n');print('PASSED',report['passed'],'SECONDS',report['seconds'],flush=True)
    if not report['passed']:raise SystemExit(75)
if __name__=='__main__':main()
