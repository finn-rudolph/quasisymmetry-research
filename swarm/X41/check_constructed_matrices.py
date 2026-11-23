# Last updated 2026-11-22 23:16 by X41 (Codex), independent assistant
"""Independent exact change of basis/guard clearing for the norm matrices."""
import json,re,subprocess
from pathlib import Path
from fractions import Fraction
from parameter_inputs import parse_terms
from check_exceptional_lines import read,arithmetic_parts
from audit_runtime import run
import affine_gb as files
HERE=Path(__file__).resolve().parent
def main():
    scaled,sp=read('constructed_scaled_matrices');data,dp=read('constructed_matrix_content');source=HERE/'runs/candidate_obstruction_matrices.singcert';previous=HERE/'runs/check_candidate_basis.json';pr=json.loads(previous.read_text());assert pr['passed'] and pr['sources'][files.ref(source)]==files.sha(source);assert scaled['source_sha256']==files.sha(source) and data['source_sha256']==files.sha(sp)
    assert scaled['basis_weights']==[0,3,6,9,12,15,5,8,11] and scaled['obstruction_weight']==16;raw=source.read_text();polys=[];decl=[];qc=[];fc=[];serial=0
    def add(prefix,text):
        nonlocal serial
        serial+=1;name=prefix+str(serial);polys.append(text.replace('+-','-'));decl.append('poly '+name+'=I['+str(len(polys))+'];');return name
    def eq(expr,label,target=qc):target.append('if(('+expr+')!=0){ERROR("'+label+'");}')
    rows=[add('RowFactor',s) for s in data['row_factors']];cols=[add('ColFactor',s) for s in data['column_factors']];clearers=[add('RowClearer',s) for s in scaled['row_clearers']]
    factor=add('DeterminantFactor',data['determinant_factor']);eq('*'.join(rows+cols)+'-'+factor,'ALL_ROW_COLUMN_DETERMINANT_FACTORS');prod='1'
    for text,e in data['factorization']:
        tt={tuple(sorted(m.items())):co for co,m in parse_terms(text)};assert tt in [{(('r',1),):Fraction(1)},{(('r',1),):Fraction(1),():Fraction(6)},{(('r',1),):Fraction(1),():Fraction(-2)}];prod+='*('+text+')^'+str(e)
    eq(factor+'-('+prod+')','ONLY_GUARDED_DETERMINANT_FACTORS')
    for i,rec in enumerate(scaled['row_clearer_factorizations']):
        prod='('+rec['unit']+')'
        for text,e in rec['factors']:
            tt={tuple(sorted(m.items())):co for co,m in parse_terms(text)};assert tt in [{(('r',1),):Fraction(1)},{(('r',1),):Fraction(1),():Fraction(6)},{(('r',1),):Fraction(1),():Fraction(-2)}];prod+='*('+text+')^'+str(e)
        eq(clearers[i]+'-('+prod+')','ONLY_CHART_ROW_CLEARER_'+str(i));assert Fraction(scaled['row_rational_scales'][i])
    for e,tag in enumerate(['M1','M2']):
        cells=re.search(r'matrix '+tag+r'\[9\]\[9\]=(.*);',raw).group(1).split(',');assert len(cells)==81
        for i in range(9):
            for j in range(9):
                orig=cells[9*i+j];entry=scaled['matrices'][e]['rational_entries'][i][j];num=add('Numerator',entry['numerator']);den=add('Denominator',entry['denominator']);old=add('ScaledInteger',scaled['matrices'][e]['integer_matrix'][i][j]);new=add('ReducedInteger',data['matrices'][e]['integer_matrix'][i][j]);eq(old+'*'+den+'-('+scaled['row_rational_scales'][i]+')*'+clearers[i]+'*'+num,'ACTUAL_ROW_CLEARING_'+str(e)+'_'+str(i)+'_'+str(j));eq(old+'-'+rows[i]+'*'+cols[j]+'*'+new,'ACTUAL_ROW_COLUMN_REMOVAL_'+str(e)+'_'+str(i)+'_'+str(j))
                assert all(set(m)<={'r'} for co,m in parse_terms(entry['denominator']));qc.append('ideal DD'+str(serial)+'='+den+';attrib(DD'+str(serial)+',"isSB",1);if('+den+'==0 || reduce('+clearers[i]+',DD'+str(serial)+')!=0){ERROR("ENTRY_DENOMINATOR_NOT_CLEARED_BY_GUARD");}')
                weight=16+scaled['basis_weights'][j]-scaled['basis_weights'][i];actual=re.sub(r'\bg\b','(r*h)',orig);identity='h^('+str(weight)+')*subst('+num+',z,1/h^2)-('+actual+')*'+den;eq(identity,'EXACT_WEIGHTED_SOURCE_'+str(e)+'_'+str(i)+'_'+str(j),fc)
    bounds=data['degree_bounds_after'];assert [rec['bound'] for rec in bounds]==[183,56]
    for rec in bounds:
        assert sum(rec['row_weights'])+sum(rec['column_weights'])==rec['bound'];v=rec['parameter']
        for M in data['matrices']:
            for i,row in enumerate(M['integer_matrix']):
                for j,text in enumerate(row):
                    for co,m in parse_terms(text):assert co.denominator==1 and m.get(v,0)<=rec['row_weights'][i]+rec['column_weights'][j]
    fc+=['if(('+identity+')+1==0){ERROR("FAULT_NOT_REJECTED");}print("ALL162_WEIGHTED_AND_GUARD_MATRIX_IDENTITIES_COMPLETE FAULT_REJECTED");quit;']
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip();base=HERE/'runs/check_constructed_matrices';parts=arithmetic_parts(base,polys,stamp);script=Path(str(base)+'.sing');script.write_text('\n'.join(['// Last updated '+stamp+' by X41 (Codex)','ring Q=0,(r,z),lp;short=0;ideal I;']+['execute(read("'+files.ref(p)+'"));' for p in parts]+decl+qc+['print("ALL162_POLYNOMIAL_CLEARING_AND_CONTENT_IDENTITIES_OK");ring F=(0,h,r),(z),lp;short=0;ideal I=imap(Q,I);']+decl+fc)+'\n');assert script.stat().st_size<1800000
    log=Path(str(base)+'.solver.txt');report=run(script,log,'ALL162_WEIGHTED_AND_GUARD_MATRIX_IDENTITIES_COMPLETE',seconds=10500)
    report.update(updated=stamp+' by X41 (Codex)',sources={files.ref(p):files.sha(p) for p in [source,sp,dp,previous]},assignment_bounds=[183,56],artifacts=[files.pack(p) for p in parts+[script,log]],scope='All162 exact original-source weighted rational identities, all integer row clearings and shared row/column content identities; only r,r+6,r-2 inverted; uniform determinant assignment bounds.')
    Path(str(base)+'.json').write_text(json.dumps(report,indent=2)+'\n');print('PASS',report['passed'],'SECONDS',report['seconds'],'RSS',report['peak_RSS_KB'],flush=True)
    if not report['passed']:raise SystemExit(75)
if __name__=='__main__':main()
