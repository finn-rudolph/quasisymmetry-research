# Last updated 2026-11-22 23:16 by X41 (Codex), independent assistant
"""Deterministic independent184-pencil norm replay in Singular, one lambda at a time."""
import argparse,gzip,hashlib,json,math,subprocess
from pathlib import Path
from parameter_inputs import parse_terms
from check_exceptional_lines import arithmetic_parts,read
from audit_runtime import run
import affine_gb as files
HERE=Path(__file__).resolve().parent
def load(stem):
    path=stem.with_name(stem.name+'.manifest.json');manifest=json.loads(path.read_text());blobs=[];paths=[path]
    for rec in manifest['parts']:
        part=stem.with_name(rec['file']);raw=part.read_bytes();assert len(raw)==rec['bytes'] and hashlib.sha256(raw).hexdigest()==rec['sha256'];blobs.append(raw);paths.append(part)
    compressed=b''.join(blobs);assert len(compressed)==manifest['compressed_bytes'] and hashlib.sha256(compressed).hexdigest()==manifest['compressed_sha256'];raw=gzip.decompress(compressed);assert len(raw)==manifest['raw_bytes'] and hashlib.sha256(raw).hexdigest()==manifest['raw_sha256'];return json.loads(raw),paths
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--first',type=int,default=0);ap.add_argument('--last',type=int,default=9);a=ap.parse_args();assert 0<=a.first<=a.last<=9
    matrices,mp=read('constructed_matrix_content');previous=HERE/'runs/check_constructed_matrices.json';prior=json.loads(previous.read_text());assert prior['passed'] and prior['sources'][files.ref(mp)]==files.sha(mp)
    bounds=matrices['degree_bounds_after'];assert [q['bound'] for q in bounds]==[183,56]
    for rec in bounds:
        assert sum(rec['row_weights'])+sum(rec['column_weights'])==rec['bound']
        for M in matrices['matrices']:
            for i,row in enumerate(M['integer_matrix']):
                for j,text in enumerate(row):
                    for co,m in parse_terms(text):assert co.denominator==1 and m.get(rec['parameter'],0)<=rec['row_weights'][i]+rec['column_weights'][j]
    for lam in range(a.first,a.last+1):
        data,paths=load(HERE/'runs'/('constructed_norm_integer_l'+str(lam)));assert data['completed'] and data['lambda']==lam and data['source_sha256']==files.sha(mp);assert (data['r_assignment_bound'],data['z_assignment_bound'])==(183,56)
        polys=[];decl=[]
        def add(name,text):polys.append(text.replace('+-','-'));decl.append('poly '+name+'=I['+str(len(polys))+'];');return name
        for e,mat in enumerate(matrices['matrices']):
            values=[add('Entry'+str(e)+'x'+str(9*i+j),text) for i,row in enumerate(mat['integer_matrix']) for j,text in enumerate(row)];decl.append('matrix K'+str(e)+'[9][9]='+','.join(values)+';')
        rawterms=parse_terms(data['raw_determinant']);assert all(co.denominator==1 and set(m)<={'r','z'} and m.get('r',0)<=183 and m.get('z',0)<=56 for co,m in rawterms)
        raw=add('RawDet',data['raw_determinant']);primitive=add('Primitive',data['primitive_quotient']);constant=int(data['constant_content']);assert constant
        pterms=parse_terms(data['primitive_quotient']);assert all(co.denominator==1 for co,m in pterms) and math.gcd(*(int(co) for co,m in pterms))==1
        factor=str(constant)
        for rec in data['guard_factors']:
            assert rec['guard'] in ['r','r + 6','r - 2'] and rec['exponent']>=0;factor+='*('+rec['guard']+')^'+str(rec['exponent'])
        checks=['if(RawDet-Primitive*('+factor+')!=0){ERROR("EXACT_GUARD_FACTOR_PRODUCT");}',
          'matrix Pencil=K0+'+str(lam)+'*K1;matrix Specialized[9][9];poly Got;poly Expected;int rr;int Completed=0;',
          'for(rr=20;rr<=203;rr++){Specialized=subst(Pencil,r,rr);Got=det(Specialized);Expected=subst(RawDet,r,rr);if(Got!=Expected){ERROR("EXACT_SOURCE_DETERMINANT_PENCIL_MISMATCH");}Completed++;if(Completed%16==0){print("CHECKED_PENCILS "+string(Completed));}}',
          'if(Completed!=184){ERROR("INCOMPLETE_PROVED_DEGREE_GRID");}',
          'if(Got+1==Expected){ERROR("FAULT_NOT_REJECTED");}',
          'print("CONSTRUCTED_NORM_'+str(lam)+'_COMPLETE FAULT_REJECTED");quit;']
        stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip();base=HERE/'runs'/('check_constructed_norm_l'+str(lam));parts=arithmetic_parts(base,polys,stamp);script=Path(str(base)+'.sing');script.write_text('\n'.join(['// Last updated '+stamp+' by X41 (Codex)','ring R=0,(r,z),lp;short=0;ideal I;']+['execute(read("'+files.ref(p)+'"));' for p in parts]+decl+checks)+'\n');assert script.stat().st_size<1800000
        log=Path(str(base)+'.solver.txt');report=run(script,log,'CONSTRUCTED_NORM_'+str(lam)+'_COMPLETE',seconds=10500)
        report.update(updated=stamp+' by X41 (Codex)',lambda_value=lam,exact_source_pencils=184,proved_r_degree_bound=183,proved_z_degree_bound=56,sources={files.ref(p):files.sha(p) for p in paths+[mp,previous]},artifacts=[files.pack(p) for p in parts+[script,log]],scope='Deterministic polynomial identity: independently computed Singular det at184 distinct rational r values equals retained raw polynomial, both have proved rdegree<=183. Exact guard/content multiplication replay. No sampling inference about solution loci.')
        Path(str(base)+'.json').write_text(json.dumps(report,indent=2)+'\n');print('LAMBDA',lam,'PASS',report['passed'],'SECONDS',report['seconds'],'RSS',report['peak_RSS_KB'],flush=True)
        if not report['passed']:raise SystemExit(75)
if __name__=='__main__':main()
