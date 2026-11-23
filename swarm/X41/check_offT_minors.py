# Last updated 2026-11-22 22:44 by X41 (Codex), independent assistant
"""Exact actual B-free minor sources and corrected resultant degree bound."""
import gzip,json,subprocess
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
from parameter_inputs import parse_terms
from check_exceptional_lines import arithmetic_parts,read
from check_guard_on_exact import determinant,univ
from audit_runtime import run
import affine_gb as files
HERE=Path(__file__).resolve().parent
def main():
    tags=['scaled_offset_bmodule_support','scaled_offset_bmodule_prolong1','scaled_offset_bfree_local_minors','scaled_offset_bmodule_local','offT74_profile_minor','scaled_offset_bmodule_profile74','bfree_leading_identity','scaled_offset_T','scaled_offset_A18']
    loaded=[read(n) for n in tags];support,prolong,local,localsource,profile,profilesource,leading,tdata,adata=[d for d,path in loaded]
    priorpaths=[]
    for kind,index in [('prolong',1),('local',3),('profile',5)]:
        pp=HERE/'runs'/('check_bfree_sources_'+kind+'.json');pr=json.loads(pp.read_text());assert pr['passed'] and pr['sources'][files.ref(loaded[index][1])]==files.sha(loaded[index][1]);priorpaths.append(pp)
    for d in (support,local,profile,leading):
        for name,digest in d['source_sha256'].items():assert files.sha(HERE/'runs'/name)==digest
    polys=[];decl=[];checks=[];serial=0;cofactors={};names=['A','r','z'];ctx=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex)
    def add(prefix,text):
        nonlocal serial
        serial+=1;name=prefix+str(serial);polys.append(text.replace('+-','-'));decl.append('poly '+name+'=I['+str(len(polys))+'];');return name
    def eq(expr,label):checks.append('if(('+expr+')!=0){ERROR("'+label+'");}')
    T=add('ActualT',tdata['T']);D=add('ActualD',adata['A18_leading']);N=add('ActualN',adata['A18_constant']);decl.append('poly ActualE='+D+'*A+'+N+';')
    source={r['id']:r['coefficients'] for r in prolong['B_free_linear_rows']};rows=[]
    for i,rec in enumerate(support['rows']):
        common=add('RowContent',rec['common']);checks.append('assertUnit('+common+');');out=[]
        for j,(text,primitive,original) in enumerate(zip(rec['source_coefficients'],rec['primitive_coefficients'],source[rec['source_row']])):
            old=add('SourceRow',original);saved=add('StoredSource',text);value=add('PrimitiveRow',primitive);eq(old+'-'+saved,'ACTUAL_PROLONGED_SOURCE_'+str(i)+'_'+str(j));eq(common+'*'+value+'-'+old,'ACTUAL_PRIMITIVE_ROW_'+str(i)+'_'+str(j));out.append(value)
        rows.append(out)
    common=add('MinorContent',support['gcd']);checks.append('assertUnit('+common+');');G=parse(support['gcd'],ctx,names);cofactors['bfree']=[]
    for i,rec in enumerate(support['determinants']):
        value=add('ActualDet',rec['determinant']);eq(value+'-('+determinant([rows[j] for j in rec['row_indices']])+')','ACTUAL_FIRST_MODULE_DETERMINANT_'+str(i))
        # The preparation quotient is never trusted: its exact product identity
        # is independently checked by Singular immediately below.
        q,rem=divmod(parse(rec['determinant'],ctx,names),G);assert not rem;text=str(q);cofactors['bfree'].append(text);quot=add('Cofactor',text);eq(common+'*'+quot+'-'+value,'ACTUAL_COMMON_FACTOR_DIVISION_'+str(i))
    original={r['id']:r['coefficients'] for r in localsource['B_free_linear_rows']};rows=[]
    for i,(label,row) in enumerate(zip(local['row_ids'],local['rows'])):
        out=[]
        for j,(text,actual) in enumerate(zip(row,original[label])):
            value=add('LocalRow',text);old=add('LocalOriginal',actual);eq(value+'-'+old,'ACTUAL_LOCAL_MODULE_SOURCE_'+str(i)+'_'+str(j));out.append(value)
        rows.append(out)
    cofactors['bfreelocal']=[]
    for i,rec in enumerate(local['determinants']):
        raw=add('LocalRaw',rec['actual_determinant']);eq(raw+'-('+determinant([rows[j] for j in rec['row_indices']])+')','ACTUAL_LOCAL_MODULE_DETERMINANT_'+str(i));unit=add('LocalUnit',rec['removed_localization_unit']);checks.append('assertUnit('+unit+');');cofactor=add('LocalCofactor',rec['determinant']);eq(raw+'-'+unit+'*'+cofactor,'ONLY_DECLARED_LOCAL_MINOR_UNITS_'+str(i));cofactors['bfreelocal'].append(rec['determinant'])
    original={r['id']:r['coefficients'] for r in profilesource['B_free_linear_rows']};rows=[]
    for i,(label,row) in enumerate(zip(profile['selected_rows'],profile['selected_coefficients'])):
        out=[]
        for j,(text,actual) in enumerate(zip(row,original[label])):
            value=add('ProfileRow',text);old=add('ProfileOriginal',actual);eq(value+'-'+old,'ACTUAL_COMPLEMENTARY_PROFILE_SOURCE_'+str(i)+'_'+str(j));out.append(value)
        rows.append(out)
    raw=add('ProfileRaw',profile['actual_determinant']);eq(raw+'-('+determinant(rows)+')','ACTUAL_COMPLEMENTARY_PROFILE_DETERMINANT');unit=add('ProfileUnit',profile['removed_localization_unit']);checks.append('assertUnit('+unit+');');cofactor=add('ProfileCofactor',profile['cofactor']);eq(raw+'-'+unit+'*'+cofactor,'ONLY_DECLARED_PROFILE_UNITS')
    for i,text in enumerate(profile['old_cofactors']):saved=add('ProfileOld',text);actual=add('ActualOld',cofactors['bfree'][i]);eq(saved+'-'+actual,'ACTUAL_PROFILE_OLD_COFACTOR_'+str(i))
    cofactors['bfreeprofile']=[cofactors['bfree'][0],profile['cofactor']]
    checks.append('print("ALL_ACTUAL_BFREE_MINORS_AND_ONLY_DECLARED_UNIT_DIVISIONS_OK");')
    # Independently assemble the leading matrix coefficient-by-coefficient.
    coefficients=[]
    for text in cofactors['bfree'][:2]:
        by={}
        for co,ex in parse_terms(text):a=ex.pop('A',0);assert set(ex)<={'r','z'};by.setdefault(a,[]).append((co,ex))
        coefficients.append([by.get(j,[]) for j in range(max(by)+1)])
    m,n=len(coefficients[0])-1,len(coefficients[1])-1;assert [m,n]==[13,14];matrix=[]
    for i in range(n):matrix.append([[]]*i+coefficients[0]+[[]]*(n-i-1))
    for i in range(m):matrix.append([[]]*i+coefficients[1]+[[]]*(m-i-1))
    u,v=leading['row_dual'],leading['column_dual'];assert sum(u)+sum(v)==leading['assignment_bound']==380
    entries=[];rowbounds=[]
    for i,row in enumerate(matrix):
        degrees=[]
        for j,terms in enumerate(row):
            assert all(ex.get('z',0)<=u[i]+v[j] for co,ex in terms);cs={}
            for co,ex in terms:
                if ex.get('z',0)==u[i]+v[j]:cs[ex.get('r',0)]=cs.get(ex.get('r',0),0)+co
            actual=add('LeadingActual','+'.join(str(c)+'*r^'+str(k) for k,c in cs.items()) or '0');saved=add('LeadingStored',univ(leading['leading_matrix'][i][j],'r'));eq(actual+'-'+saved,'ACTUAL_LEADING_MATRIX_ENTRY_'+str(i)+'_'+str(j));entries.append(actual);degrees.append(max((k for k,c in cs.items() if c),default=-1))
        rowbounds.append(max(degrees))
    assert rowbounds==leading['row_degree_bounds'] and sum(rowbounds)==leading['leading_determinant_degree_bound']==81
    assert leading['evaluations']==[{'r':i,'determinant':'0'} for i in range(82)]
    checks.append('matrix Leading[27][27]='+','.join(entries)+';')
    for i in range(82):eq('det(subst(Leading,r,'+str(i)+'))','EXACT_LEADING_DETERMINANT_ZERO_'+str(i))
    checks+=['print("ALL82_EXACT_LEADING_DETERMINANTS_AND_DEGREE81_BOUND_OK");print("GLOBAL_Z_DEGREE_AT_MOST379_CERTIFIED");print("OFFT_MINOR_DEGREE_CERTIFICATE_COMPLETE");quit;']
    proc='proc assertUnit(poly f){if(f==0){ERROR("ZERO_UNIT");}list factors=r,z,r+8,r+16,r-2,r-8,'+T+',ActualE,7*r+z-24,r-3;int k;ideal divs;for(k=1;k<=size(factors);k++){divs=factors[k];attrib(divs,"isSB",1);while(deg(f)>0 && reduce(f,divs)==0){f=f/factors[k];}}if(deg(f)!=0 || f==0){ERROR("UNLISTED_LOCALIZATION_FACTOR");}}'
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip();base=HERE/'runs/check_offT_minors';parts=arithmetic_parts(base,polys,stamp)
    script=Path(str(base)+'.sing');script.write_text('\n'.join(['// Last updated '+stamp+' by X41 (Codex)','ring R=0,(A,B,r,z),lp;short=0;ideal I;']+['execute(read("'+files.ref(path)+'"));' for path in parts]+decl+[proc]+checks)+'\n');assert script.stat().st_size<1800000
    log=Path(str(base)+'.solver.txt');report=run(script,log,'OFFT_MINOR_DEGREE_CERTIFICATE_COMPLETE',seconds=10500)
    if report['passed']:
        dest=HERE/'runs/check_offT_cofactors.json.gz';dest.write_bytes(gzip.compress(json.dumps({'updated':stamp+' by X41 (Codex)','names':names,'cofactors':cofactors,'source_hashes':{files.ref(path):files.sha(path) for d,path in loaded}},separators=(',',':')).encode(),mtime=0));assert dest.stat().st_size<1800000;report['verified_cofactor_artifact']={'path':files.ref(dest),'sha256':files.sha(dest)}
    report.update(updated=stamp+' by X41 (Codex)',source_row_trace_checks=priorpaths and 3,leading_matrix_size=27,leading_determinant_degree_bound=81,exact_zero_evaluations=82,corrected_resultant_z_degree_bound=379,sources={files.ref(path):files.sha(path) for d,path in loaded}|{files.ref(path):files.sha(path) for path in priorpaths},artifacts=[files.pack(path) for path in parts+[script,log]],scope='Independent exact original B-free row/minor/unit provenance and82 degree-bounded leading-determinant evaluations. Verifies global zdegree<=379. Exact four-source resultant pencils are the remaining arithmetic gate.')
    Path(str(base)+'.json').write_text(json.dumps(report,indent=2)+'\n');print('PASSED',report['passed'],'SECONDS',report['seconds'],'RSS',report['peak_RSS_KB'],flush=True)
    if not report['passed']:raise SystemExit(75)
if __name__=='__main__':main()
