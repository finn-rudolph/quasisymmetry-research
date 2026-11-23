# Last updated 2026-11-22 20:55 by X41 (Codex), independent assistant
"""Independent original guard-affine offsets, modules and selected rank minors.
No GB. Only the exact selected minors feeding the checked resultants are needed.
"""
import argparse,json,gzip,subprocess
from fractions import Fraction
from pathlib import Path
from parameter_inputs import parse_terms
from check_exceptional_lines import arithmetic_parts,expanded,read
from audit_runtime import run
import affine_gb as files
HERE=Path(__file__).resolve().parent;ROOT=HERE.parent.parent
def monomial(co,mon):return str(co)+''.join('*'+v+'^'+str(e) for v,e in mon.items() if e)
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--line',choices=('g_m16','g_m8','g_2','g_8'),required=True);args=ap.parse_args();line=args.line
    loaded=[read(n) for n in ('guard_offsets_'+line,'guard_affine_'+line,'guard_rank_elim_'+line)]
    off,aff,elim=[x[0] for x in loaded];paths=[x[1] for x in loaded]
    assert off['source_sha256']==files.sha(paths[1]);source=ROOT/aff['source'];paths.append(source);assert aff['source_sha256']==files.sha(source)
    assert aff['normalization']=='v_s0=1'
    for text in aff['normalizations']+[p['coefficient'] for p in aff['pivots']]:
        ts=parse_terms(text);assert len(ts)==1 and ts[0][0] and set(ts[0][1])<={'tau'}
    regularpath=HERE/'runs/candidate_regular.json';paths.append(regularpath);regular=json.loads(regularpath.read_text())
    n=len(off['normal_names']);assert n in (3,4) and off['names']==['e'+str(i) for i in range(n)]+['A','B','z']
    ratios={'g_m16':-16,'g_m8':-8,'g_2':2,'g_8':8};ratio=ratios[line];assert off['ratio']==ratio
    polys=[];decl=[];checks=[];unit_checks=0
    def add(name,text):polys.append(expanded(text));decl.append('poly '+name+'=I['+str(len(polys))+'];');return name
    def check(expr,label):checks.append('if(('+expr+')!=0){ERROR("'+label+'");}')
    def zunit(text,name):
        nonlocal unit_checks
        ts=parse_terms(text);assert len(ts)==1 and ts[0][0] and set(ts[0][1])<={'z'};unit_checks+=1;return add(name,text)
    def vector(name,coefficients,mons):
        assert len(coefficients)==len(mons);terms=[]
        for j,text in enumerate(coefficients):
            assert all(set(mon)<={'A','B','z'} for co,mon in parse_terms(text))
            if text=='0':continue
            cf=add(name+'C'+str(j),text);terms.append(cf+''.join('*e'+str(i)+'^'+str(e) for i,e in enumerate(mons[j]) if e))
        checks.append('poly '+name+'='+ ('+'.join(terms) or '0')+';');return name
    for j,(nm,w,text) in enumerate(zip(off['normal_names'],off['normal_weights'],off['normal_images'])):
        add('Image'+str(j),text);mapping=regular['normal_maps'][nm];den=parse_terms(mapping['denominator']);assert len(den)==1;dc,dm=den[0];assert set(dm)<={'h0','g0'}
        expected=[]
        for co,mon in parse_terms(mapping['numerator']):
            assert set(mon)<={'h0','g0','a2v','a3v'}
            gap=w-mon.get('h0',0)-mon.get('g0',0)-3*mon.get('a2v',0)-5*mon.get('a3v',0)+sum(dm.values());assert gap>=0 and gap%2==0
            value=co*Fraction(ratio)**(mon.get('g0',0)-dm.get('g0',0))/dc
            expected.append(monomial(value,{'A':mon.get('a2v',0),'B':mon.get('a3v',0),'z':gap//2}))
        add('Expected'+str(j),'+'.join(expected));check('Image'+str(j)+'-e'+str(j)+'-Expected'+str(j),'REGULAR_INVERTIBLE_OFFSET_'+str(j))
    assert len(off['rows'])==len(aff['rows']);labels=[]
    for row,old in zip(off['rows'],aff['rows']):
        i=row['index'];assert row['labels']==old['labels'];labels.append(row['labels']);W=row['source_weight'];groups={}
        add('Shifted'+str(i),row['polynomial']);zunit(row['removed_unit'],'OffsetUnit'+str(i))
        for co,mon in parse_terms(old['polynomial']):
            allowed={'tau','a2v','a3v'}|{'u_'+nm for nm in off['normal_names']};assert set(mon)<=allowed
            ex=tuple(mon.get('u_'+nm,0) for nm in off['normal_names']);weight=mon.get('tau',0)+3*mon.get('a2v',0)+5*mon.get('a3v',0)+sum(w*e for w,e in zip(off['normal_weights'],ex));gap=W-weight;assert gap>=0 and gap%2==0
            groups.setdefault(ex,[]).append(monomial(co,{'A':mon.get('a2v',0),'B':mon.get('a3v',0),'z':gap//2}))
        terms=[]
        for j,(ex,cf) in enumerate(groups.items()):
            name=add('Original'+str(i)+'C'+str(j),'+'.join(cf));terms.append(name+''.join('*Image'+str(k)+'^'+str(e) for k,e in enumerate(ex) if e))
        check(('+'.join(terms) or '0')+'-OffsetUnit'+str(i)+'*Shifted'+str(i),'ORIGINAL_AFFINE_WEIGHTED_SHIFT_'+str(i))
    checks.append('print("ALL_ORIGINAL_AFFINE_ROWS_AND_REGULAR_OFFSET_IDENTITIES_OK");')
    matrices={};totals=[]
    for degree in (2,3):
        tag='guard_module_'+line+'_d'+str(degree);module,mp=read(tag);rank,rp=read(tag+'_rank'+('_subset' if line=='g_2' and degree==3 else ''));paths += [mp,rp]
        assert module['source_sha256']==files.sha(paths[0]) and not module['products'];mons=module['monomials'];assert module['offset_names']==off['names'][:n]
        linear_mons=mons[-n:];assert sorted(linear_mons)==sorted([[int(i==j) for i in range(n)] for j in range(n)])
        prefix='D'+str(degree);ids={}
        for k,row in enumerate(module['initial']):
            assert not any(row['offset_multiplier']);index=row['source_index'];source_row=off['rows'][index]
            assert not source_row['constant_terms'] and 1<=source_row['offset_degree']<=degree
            name=vector(prefix+'Current'+str(k),row['coefficients'],mons);ids[row['id']]=name;check(name+'-Shifted'+str(index),'MODULE_INITIAL_'+prefix+'_'+str(k))
        for k,step in enumerate(module['steps']):
            for j,text in enumerate(step['multipliers']):
                assert all(set(mon)<={'A','B','z'} for co,mon in parse_terms(text));add(prefix+'M'+str(k)+'_'+str(j),text)
            unit=zunit(step['removed_z_unit'],prefix+'Unit'+str(k));after=vector(prefix+'After'+str(k),step['row_after'],mons)
            check(prefix+'M'+str(k)+'_0*'+ids[step['row']]+'-'+prefix+'M'+str(k)+'_1*'+ids[step['pivot']]+'-'+unit+'*'+after,'MODULE_OPERATION_'+prefix+'_'+str(k));checks.append(ids[step['row']]+'='+after+';')
        for k,row in enumerate(module['pivots']):
            name=vector(prefix+'Pivot'+str(k),row['coefficients'],mons);check(name+'-'+ids[row['id']],'MODULE_PIVOT_'+prefix+'_'+str(k))
        final={}
        for k,row in enumerate(module['linear_consequences']):
            name=vector(prefix+'Final'+str(k),row['coefficients'],linear_mons);check(name+'-'+ids[row['id']],'MODULE_LINEAR_'+prefix+'_'+str(k));final[row['id']]=name
        matrix=[]
        for k,row in enumerate(rank['linear_rows']):
            unit=zunit(row['unit_removed'],prefix+'RankUnit'+str(k));name=vector(prefix+'RankRow'+str(k),row['coefficients'],linear_mons)
            check(unit+'*'+name+'-'+final[row['id']],'NORMALIZED_LINEAR_MATRIX_'+prefix+'_'+str(k))
            matrix.append([prefix+'RankRow'+str(k)+'C'+str(j) if text!='0' else '0' for j,text in enumerate(row['coefficients'])])
        matrices[degree]=(rank,matrix);totals.append({'degree':degree,'initial':len(module['initial']),'operations':len(module['steps']),'linear_consequences':len(module['linear_consequences']),'normalized_linear_rows':len(matrix)})
        checks.append('print("ALL_DEGREE_'+str(degree)+'_MODULE_OPERATIONS_AND_LINEAR_ROWS_OK");')
    for k,row in enumerate(elim['necessary_polynomials']):
        rank,matrix=matrices[row['source_degree']];minor=rank['maximal_minors'][row['source_minor_index']];assert len(minor['rows'])==n
        entries=[matrix[i][j] for i in minor['rows'] for j in range(n)];checks.append('matrix Selected'+str(k)+'['+str(n)+']['+str(n)+']='+','.join(entries)+';')
        add('StoredMinor'+str(k),minor['polynomial']);add('Necessary'+str(k),row['polynomial']);add('Quotient'+str(k),row['quotient_by_base']);unit=zunit(row['removed_z_unit'],'MinorUnit'+str(k))
        check('det(Selected'+str(k)+')-StoredMinor'+str(k),'SOURCE_SELECTED_MINOR_'+str(k))
        check('StoredMinor'+str(k)+'-Quotient'+str(k)+'*Necessary0-'+unit+'*Necessary'+str(k),'NECESSARY_MINOR_REMAINDER_'+str(k))
    checks += ['if(StoredMinor0-MinorUnit0*Necessary0+1==0){ERROR("FAULT_INJECTION_MISSED");}',
      'print("ALL_SELECTED_MINOR_REMAINDERS_AND_FAULT_REJECTION_OK");print("ORIGINAL_GUARD_SOURCE_CERTIFICATE_COMPLETE");quit;']
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip();base=HERE/'runs'/('check_guard_sources_'+line);chunks=arithmetic_parts(base,polys,stamp)
    lines=['// Last updated '+stamp+' by X41 (Codex)','short=0;ring R=0,(e0,e1,e2,e3,A,B,z),lp;ideal I;']+['execute(read("'+files.ref(path)+'"));' for path in chunks]+decl+checks
    script=Path(str(base)+'.sing');script.write_text('\n'.join(lines)+'\n');assert script.stat().st_size<1800000
    log=Path(str(base)+'.solver.txt');report=run(script,log,'ORIGINAL_GUARD_SOURCE_CERTIFICATE_COMPLETE',seconds=300)
    report.update(updated=stamp+' by X41 (Codex)',line=line,source_rows=len(off['rows']),module_counts=totals,unit_checks=unit_checks,selected_minors=len(elim['necessary_polynomials']),sources={files.ref(path):files.sha(path) for path in paths},
      scope='Independent original guard-affine weighted offsets, degree2/3 module traces, normalized matrices and every selected minor/remainder feeding the checked resultants. Only rational/tau/z units removed. Upstream original-J triangular elimination is provenance-audited, not reimplemented. No finite/proper exclusion or claim about unselected minor gcds.',
      artifacts=[files.pack(path) for path in chunks+[script,log]])
    Path(str(base)+'.json').write_text(json.dumps(report,indent=2)+'\n');print('PASSED',report['passed'],'SECONDS',report['seconds'],'PEAK_RSS_KB',report['peak_RSS_KB'],flush=True)
    if not report['passed']:raise SystemExit(75)
if __name__=='__main__':main()
