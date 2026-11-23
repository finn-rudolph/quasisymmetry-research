# Last updated 2026-11-23 00:03 by X41 (Codex), independent assistant
"""Original J10 triangular elimination, invertible shifts/scaling and augmentation.
Fresh Singular polynomial arithmetic; every division is a rational/tau unit.
"""
import gzip,json,subprocess
from pathlib import Path
from fractions import Fraction
from parameter_inputs import parse_terms
from check_exceptional_lines import arithmetic_parts,read
from audit_runtime import run
import affine_gb as files
H=Path(__file__).resolve().parent;ROOT=H.parent.parent
def monomial(c,m):return str(c)+''.join('*'+v+'^'+str(e) for v,e in m.items() if e)
def main():
    tags=['guard10_hzero','guard10_affine_hzero','hzero10_offsets','hzero10_extra_U_p0.model','hzero10_extra_V_p0.model','hzero10_augment_U']
    loaded=[read(t) for t in tags];normal,aff,off,scaled,scaledv,aug=[d for d,p in loaded];paths=[p for d,p in loaded]
    src=ROOT/normal['source'];raw=json.loads(gzip.decompress(src.read_bytes()));paths.append(src);assert normal['source_sha256']==files.sha(src) and normal['L']==10
    assert aff['source_sha256']==files.sha(paths[0]) and off['source_sha256']==files.sha(paths[1]) and scaled['source_sha256']==scaledv['source_sha256']==files.sha(paths[2])
    assert normal['normalization']==aff['normalization']=='v_s0=1' and normal['guards']==['tau'] and aff['guard']=='tau!=0'
    normals=['u_'+s for s in raw['cols'] if s!='s0'];avars=raw['avars'];ringvars=['u','v','U','V','A','B','z','inv']+normals+avars+['tau'];nvars=len(ringvars)
    polys=[];decl=[];checks=[];serial=0
    def add(prefix,text):
        nonlocal serial
        serial+=1;name=prefix+str(serial);polys.append(text.replace('+-','-'));decl.append('poly '+name+'=I['+str(len(polys))+'];');return name
    def eq(ex,label):checks.append('if(('+ex+')!=0){ERROR("'+label+'");}')
    def rowpoly(rec):
        terms=[]
        for nm,s in rec['r'].items():
            for co,m in parse_terms(s):
                if nm!='s0':m['u_'+nm]=1
                terms.append(monomial(co,m))
        return '+'.join(terms) or '0'
    # Source coefficients specialize h=0 BEFORE all eliminations, independently.
    originals=[];labels=[];ni=raw['names'];allowed={'h0','g0'}|set(avars)
    for stage,label,row in raw['rows']:
        assert stage<=10;terms=[]
        for normalname,coeffs in row.items():
            for powers,c in coeffs.items():
                ex=list(map(int,powers.split(',')));m=dict(zip(ni,ex));assert not any(e for v,e in m.items() if v not in allowed)
                if m.get('h0',0):continue
                mm={a:m.get(a,0) for a in avars};mm['tau']=m.get('g0',0)
                if normalname!='s0':mm['u_'+normalname]=1
                terms.append(monomial(Fraction(c),mm))
        originals.append(add('LiteralSource','+'.join(terms) or '0'));labels.append((stage,label))
    assert len(labels)==len(set(labels));checks.append('ideal Current='+','.join(originals)+';int i;int j;poly coefficient;poly pivot;poly c;int matched;')
    checks.append('for(i=1;i<=size(Current);i++){Current[i]=tauClean(Current[i]);}')
    for k,(name,rec) in enumerate(normal['pivots']):
        index=labels.index((rec['st'],rec['lab']))+1;stored=add('SavedNormalPivot',rowpoly(rec));co=add('NormalPivotCoefficient',rec['r'][name]);ts=parse_terms(rec['r'][name]);assert len(ts)==1 and ts[0][0] and set(ts[0][1])<={'tau'}
        checks.append('if(tauClean(Current['+str(index)+'])!=tauClean('+stored+')){ERROR("ACTUAL_NORMAL_PIVOT_'+str(k)+'");}pivot='+stored+';coefficient='+co+';if(!tauUnit(coefficient)){ERROR("NONUNIT_NORMAL_PIVOT");}')
        checks.append('for(i=1;i<=size(Current);i++){if(i!='+str(index)+'){c=diff(Current[i],u_'+name+');Current[i]=tauClean(coefficient*Current[i]-c*pivot);}}Current['+str(index)+']=0;')
    saved=[add('RetainedNormalResidual',rowpoly(rec)) for rec in normal['residual']]
    checks.append('ideal Saved='+','.join(saved)+';sameRows(Current,Saved);print("LITERAL_J10_ALL_NORMAL_PIVOTS_AND_RESIDUALS_PASS");')
    # Independently confirm all original invisible normals and all residual free normals.
    for name in normal['original_invisible_normal_columns']:
        checks.append('for(i=1;i<=size(Current);i++){if(diff(Current[i],u_'+name+')!=0){ERROR("INVISIBLE_COLUMN_CHANGED");}}')
        for f in originals:checks.append('if(diff('+f+',u_'+name+')!=0){ERROR("ORIGINAL_INVISIBLE_COLUMN");}')
    for name in normal['free_after_elimination']:checks.append('for(i=1;i<=size(Saved);i++){if(diff(Saved[i],u_'+name+')!=0){ERROR("FREE_RESIDUAL_NORMAL");}}')
    checks.append('Current=Saved;')
    residual_labels=[(rec['st'],rec['lab']) for rec in normal['residual']]
    for k,rec in enumerate(aff['pivots']):
        idx=residual_labels.index((rec['stage'],rec['label']))+1;name=rec['variable'];co=add('BackgroundCoefficient',rec['coefficient']);constant=add('BackgroundConstant',rec['constant']);ts=parse_terms(rec['coefficient']);assert len(ts)==1 and ts[0][0] and set(ts[0][1])<={'tau'}
        checks.append('pivot='+co+'*'+name+'+'+constant+';if(tauClean(Current['+str(idx)+'])!=tauClean(pivot)){ERROR("ACTUAL_BACKGROUND_PIVOT_'+str(k)+'");}if(!tauUnit('+co+')){ERROR("BACKGROUND_DIVISION_NOT_UNIT");}')
        checks.append('for(i=1;i<=size(Current);i++){if(i!='+str(idx)+'){Current[i]=tauClean(clearVariable(Current[i],'+str(ringvars.index(name)+1)+','+co+','+constant+'));}}Current['+str(idx)+']=0;')
    affine=[add('RetainedAffine',r['polynomial']) for r in aff['rows']];checks.append('Saved='+','.join(affine)+';sameRows(Current,Saved);print("ALL_THREE_TAU_UNIT_BACKGROUND_PIVOTS_PASS");')
    for name in aff['free_directions']:checks.append('for(i=1;i<=size(Saved);i++){if(diff(Saved[i],'+name+')!=0){ERROR("FREE_BACKGROUND_DIRECTION");}}')
    # Exact invertible offset substitution, allowing only the recorded tau unit.
    checks+=['poly D=2*tau;poly Snum=D*u+16*a2v+2*tau^3-12*tau;poly Nnum=D*v+14*tau-tau^3-16*a2v;']
    offset=[]
    assert len(off['rows'])==len(aff['rows'])==12
    for i,(rec,old) in enumerate(zip(off['rows'],aff['rows'])):
        assert rec['index']==i and rec['labels']==old['labels'];text=old['polynomial'];gg={}
        for c,m in parse_terms(text):
            ex=(m.pop('u_s1v',0),m.pop('u_ni2',0));assert set(m)<={'tau','a2v','a3v'};gg.setdefault(ex,[]).append(monomial(c,m))
        deg=max(sum(ex) for ex in gg);expr='+'.join(add('ShiftCoefficient','+'.join(cs))+'*D^'+str(deg-sum(ex))+'*Snum^'+str(ex[0])+'*Nnum^'+str(ex[1]) for ex,cs in gg.items())
        f=add('OffsetRow',rec['polynomial']);offset.append(f);unit=add('OffsetUnit',rec['tau_unit_normalization']);ts=parse_terms(rec['tau_unit_normalization']);assert len(ts)==1 and ts[0][0] and set(ts[0][1])<={'tau'};eq('('+expr+')-'+unit+'*'+f,'EXACT_INVERTIBLE_OFFSET_'+str(i))
    checks.append('print("ALL_ORIGINAL_INVERTIBLE_OFFSET_ROWS_PASS");')
    # Independent finite double-cover scaling; compare both chart source files.
    scaled_names=[]
    for i,(rec,srec,vrec) in enumerate(zip(off['rows'],scaled['rows'],scaledv['rows'])):
        assert srec==vrec and srec['index']==i;weight=srec['weight'];terms=[]
        for co,m in parse_terms(rec['polynomial']):
            gap=weight-m.get('tau',0)-2*m.get('u',0)-2*m.get('v',0)-3*m.get('a2v',0)-5*m.get('a3v',0);assert gap>=0 and gap%2==0
            terms.append(monomial(co,dict(U=m.get('u',0),V=m.get('v',0),A=m.get('a2v',0),B=m.get('a3v',0),z=gap//2)))
        expected=add('ScaledExpected','+'.join(terms));actual=add('ScaledSource',srec['polynomial']);eq(expected+'-'+actual,'ACTUAL_WEIGHTED_SCALING_'+str(i));scaled_names.append(actual)
    # Literal strict input compared using a separate source decoder, then saved lifts.
    from qslib import msolve
    source_input=H/'runs'/aug['source'];paths.append(source_input);assert files.sha(source_input)==aug['source_sha256'];parsed=msolve.parse_input(source_input.read_text());assert parsed.report.ok and parsed.char==0 and list(parsed.variables)==['inv','U','V','A','B','z'] and len(parsed.polys)==13
    literal=[]
    for i,dd in enumerate(parsed.polys):
        text='+'.join(monomial(Fraction(c),dict(zip(parsed.variables,m))) for m,c in dd.items()) or '0';n=add('LiteralStrictInput',text);literal.append(n);eq(n+'-'+(scaled_names[i] if i<12 else 'inv*z*U-1'),'STRICT_INPUT_SOURCE_'+str(i))
    assert aug['chart']=='U' and aug['original_rows']==13
    augmented_input=H/'runs'/aug['augmented_input'];paths.append(augmented_input);assert files.sha(augmented_input)==aug['augmented_input_sha256'];ap=msolve.parse_input(augmented_input.read_text());assert ap.report.ok and ap.char==0 and ap.variables==parsed.variables and len(ap.polys)==13+len(aug['exact_members'])
    for i,rec in enumerate(aug['exact_members']):
        assert len(rec['multipliers'])==13;f=add('AugmentedMember',rec['polynomial']);terms=[add('Multiplier',s)+'*'+source for s,source in zip(rec['multipliers'],literal)];eq('('+ '+'.join(terms)+')-'+f,'ORIGINAL_IDEAL_AUGMENTATION_'+str(i));text='+'.join(monomial(Fraction(c),dict(zip(ap.variables,m))) for m,c in ap.polys[13+i].items()) or '0';eq(f+'-'+add('LiteralAugmentedInput',text),'ACTUAL_AUGMENTED_INPUT_'+str(i))
    checks+=['if('+literal[0]+'==0){ERROR("FAULT_CONTROL_SOURCE_IS_ZERO");}','print("HZERO10_LITERAL_SOURCE_EQUIVALENCE_COMPLETE FAULT_REJECTED");quit;']
    helper=(H/'check_stage10_models.py').read_text().split("    procs='''",1)[1].split("'''",1)[0].split('proc inverseCoefficient',1)[0]
    procs=helper+'''proc tauUnit(poly f){if(f==0 || size(f)!=1){return(0);}intvec e=leadexp(f);int jj;for(jj=1;jj<nvars(basering);jj++){if(e[jj]){return(0);}}return(1);}
proc tauClean(poly f){if(f==0){return(f);}int n=outerDegree(f,nvars(basering));poly tmp=f;intvec e;while(tmp!=0){e=leadexp(tmp);if(e[nvars(basering)]<n){n=e[nvars(basering)];}tmp=tmp-lead(tmp);}return((f/tau^n)/leadcoef(f));}
proc sameRows(ideal left,ideal right){int a;int b;int found;for(a=1;a<=size(left);a++){if(left[a]==0){continue;}found=0;for(b=1;b<=size(right);b++){if(tauClean(left[a])==tauClean(right[b])){found=1;}}if(!found){ERROR("SOURCE_ROW_NOT_RETAINED");}}for(a=1;a<=size(right);a++){if(right[a]==0){continue;}found=0;for(b=1;b<=size(left);b++){if(tauClean(right[a])==tauClean(left[b])){found=1;}}if(!found){ERROR("RETAINED_ROW_NOT_SOURCE");}}}
proc clearVariable(poly f,int variable,poly a,poly b){if(f==0){return(f);}int d=outerDegree(f,variable);poly answer=0;int j;for(j=0;j<=d;j++){answer=answer+outerCoefficient(f,variable,j)*(-b)^j*a^(d-j);}return(answer);}
'''
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip();base=H/'runs/check_hzero10_sources';parts=arithmetic_parts(base,polys,stamp);script=Path(str(base)+'.sing');script.write_text('\n'.join(['// Last updated '+stamp+' by X41 (Codex)','ring R=0,('+','.join(ringvars)+'),lp;short=0;ideal I;',procs]+['execute(read("'+files.ref(p)+'"));' for p in parts]+decl+checks)+'\n');assert script.stat().st_size<1800000
    log=Path(str(base)+'.solver.txt');report=run(script,log,'HZERO10_LITERAL_SOURCE_EQUIVALENCE_COMPLETE',seconds=10500);report.update(updated=stamp+' by X41 (Codex)',sources={files.ref(p):files.sha(p) for p in paths},normal_pivots=len(normal['pivots']),background_pivots=len(aff['pivots']),original_rows=len(originals),scaled_rows=len(scaled_names),augmentation_members=len(aug['exact_members']),original_invisible_normals=normal['original_invisible_normal_columns'],free_residual_normals=normal['free_after_elimination'],free_backgrounds=aff['free_directions'],artifacts=[files.pack(p) for p in parts+[script,log]],scope='Literal original J10 specialization before pivots; exact polynomial triangular ideal equivalences with only rational/tau units, invertible offset/finite-cover scaling, original chart input and redundant augmentation membership. No unit ideal solver or all-background completeness claim.')
    Path(str(base)+'.json').write_text(json.dumps(report,indent=2)+'\n');print('PASS',report['passed'],'SECONDS',report['seconds'],'RSS',report['peak_RSS_KB'],flush=True)
    if not report['passed']:raise SystemExit(75)
if __name__=='__main__':main()
