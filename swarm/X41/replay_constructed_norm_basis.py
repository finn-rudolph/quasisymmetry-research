# Last updated 2026-11-22 23:29 by X41 (Codex), independent assistant
"""Fresh streamed modular norm-source certificate replay, without any GB solve.
Requires completed producer transformation columns. Each column is replayed
in a fresh Singular process to bound memory; all emitted chunks stay small.
"""
import argparse,gzip,hashlib,json,re,subprocess
from pathlib import Path
from fractions import Fraction
from qslib.msolve import read_answer
from parameter_inputs import parse_terms
from check_constructed_norms import load
from check_exceptional_lines import arithmetic_parts
from audit_runtime import run
import affine_gb as files
HERE=Path(__file__).resolve().parent
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--prime',type=int,default=65521);ap.add_argument('--first-column',type=int,default=1);ap.add_argument('--last-column',type=int,default=41);args=ap.parse_args();p=args.prime;assert p in (65521,65519)
    cp=HERE/'runs'/('check_constructed_norm_basis_p'+str(p)+'.json');cert=json.loads(cp.read_text());assert cert['status'].startswith('PASS:') and cert['quotient_dimension']==828
    ip=HERE/'cluster/inputs'/('constructed_norm_plane_p'+str(p)+'.ms');apath=HERE/'runs'/('constructed_norm_plane_p'+str(p)+'.basis.txt');assert cert['source_hashes'][ip.name]==files.sha(ip) and cert['source_hashes'][apath.name]==files.sha(apath)
    text=ip.read_text().splitlines();assert text[0].replace(' ','')=='r,z' and int(text[1])==p;source_texts=[s.strip() for s in ''.join(text[2:]).strip().rstrip(',').split(',')];assert len(source_texts)==10
    def terms(s):
        d={}
        for c,m in parse_terms(s.replace(' ','').replace('+-','-')):
            assert set(m)<={'r','z'} and c.denominator%p;key=(m.get('r',0),m.get('z',0));d[key]=(d.get(key,0)+c.numerator*pow(c.denominator,-1,p))%p
        return {m:c for m,c in d.items() if c}
    sources=[ip,apath,cp]
    for lam,s in enumerate(source_texts):
        data,paths=load(HERE/'runs'/('constructed_norm_integer_l'+str(lam)));sources+=paths;assert terms(s)==terms(data['primitive_quotient'])
    ans=read_answer(apath,mode='g2');assert ans.ok and ans.char==p and ans.variables==('r','z') and len(ans.basis)==41;leads=[]
    for s in ans.basis:
        f=terms(s);m=max(f,key=lambda m:(sum(m),-m[1]));assert f[m]==1;leads.append(m)
    rx=min(m[0] for m in leads if m[1]==0);zy=min(m[1] for m in leads if m[0]==0);staircase=[(i,j) for i in range(rx) for j in range(zy) if not any(i>=a and j>=b for a,b in leads)];assert len(staircase)==828
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip();base=HERE/'runs'/('replay_constructed_norm_basis_p'+str(p));inputs=source_texts+list(ans.basis);parts=arithmetic_parts(base,inputs,stamp);sourcefile=Path(str(base)+'.source.sing');sourcefile.write_text('\n'.join(['// Last updated '+stamp+' by X41 (Codex)','ring R='+str(p)+',(r,z),dp;short=0;ideal I;']+['execute(read("'+files.ref(path)+'"));' for path in parts]+['ideal Source='+','.join('I['+str(i+1)+']' for i in range(10))+';ideal G='+','.join('I['+str(i+11)+']' for i in range(41))+';kill I;ideal I;attrib(G,"isSB",1);'])+'\n')
    checks=['execute(read("'+files.ref(sourcefile)+'"));','if(size(reduce(Source,G))!=0){ERROR("SOURCE_NOT_IN_RETURNED_BASIS");}','int i;int j;int k;intvec ei;intvec ej;poly lm;poly sp;int count=0;']
    for i,m in enumerate(leads):checks.append('if(lead(G['+str(i+1)+'])!=r^'+str(m[0])+'*z^'+str(m[1])+'){ERROR("ACTUAL_LEADING_MONOMIAL");}')
    checks+=['for(i=1;i<=41;i++){for(j=i+1;j<=41;j++){ei=leadexp(G[i]);ej=leadexp(G[j]);lm=1;for(k=1;k<=2;k++){if(ei[k]>ej[k]){lm=lm*var(k)^ei[k];}else{lm=lm*var(k)^ej[k];}}sp=(lm/lead(G[i]))*G[i]-(lm/lead(G[j]))*G[j];if(reduce(sp,G)!=0){ERROR("ACTUAL_BUCHBERGER_PAIR_FAILED");}count++;}}',
      'if(count!=820 || dim(G)!=0 || vdim(G)!=828){ERROR("WHOLE_RETURNED_DIMENSION");}print("NORM_BASIS_FORWARD_AND_ALL820_PAIRS_COMPLETE");quit;']
    script=Path(str(base)+'.forward.sing');script.write_text('// Last updated '+stamp+' by X41 (Codex)\n'+'\n'.join(checks)+'\n');log=Path(str(base)+'.forward.txt');forward=run(script,log,'NORM_BASIS_FORWARD_AND_ALL820_PAIRS_COMPLETE',seconds=10500);assert forward['passed'];artifacts=parts+[sourcefile,script,log];reports=[]
    for col in range(args.first_column,args.last_column+1):
        rec=next(q for q in cert['certificate_columns'] if q['column']==col);raw=[]
        for part in rec['parts']:
            path=cp.parent/part['file'];blob=path.read_bytes();assert hashlib.sha256(blob).hexdigest()==part['sha256'];raw.append(gzip.decompress(blob));sources.append(path)
        joined=b''.join(raw);assert hashlib.sha256(joined).hexdigest()==rec['uncompressed_sha256'];lines=[s for s in joined.decode().splitlines() if s.strip() and not s.lstrip().startswith('//')];coeffs=['0']*10;seen=set()
        for line in lines:
            m=re.fullmatch(r'CC\[(\d+),(\d+)\]=(.*);',line.strip());assert m and int(m[2])==col;i=int(m[1])-1;assert 0<=i<10 and i not in seen;seen.add(i);coeffs[i]=m[3]
        cb=Path(str(base)+'_column'+str(col));cparts=arithmetic_parts(cb,[s.replace(' ','').replace('+-','-') for s in coeffs],stamp);cscript=Path(str(cb)+'.sing');cscript.write_text('\n'.join(['// Last updated '+stamp+' by X41 (Codex)','execute(read("'+files.ref(sourcefile)+'"));']+['execute(read("'+files.ref(path)+'"));' for path in cparts]+['poly Reconstructed=0;int i;for(i=1;i<=10;i++){Reconstructed=Reconstructed+Source[i]*I[i];}if(Reconstructed!=G['+str(col)+']){ERROR("SOURCE_TRANSFORMATION_COLUMN_FAILED");}if(Reconstructed+Source[1]==G['+str(col)+']){ERROR("FAULT_NOT_REJECTED");}print("NORM_REVERSE_COLUMN_'+str(col)+'_COMPLETE FAULT_REJECTED");quit;'])+'\n');clog=Path(str(cb)+'.txt');rr=run(cscript,clog,'NORM_REVERSE_COLUMN_'+str(col)+'_COMPLETE',seconds=10500);rr['column']=col;reports.append(rr);artifacts+=cparts+[cscript,clog];assert rr['passed'];print('REPLAY_COLUMN',col,'PASS','SECONDS',rr['seconds'],'RSS',rr['peak_RSS_KB'],flush=True)
        out={'updated':stamp+' by X41 (Codex)','passed':args.first_column==1 and col==41,'prime':p,'forward':forward,'reverse_columns':reports,'native_staircase_dimension':len(staircase),'leading_monomials':leads,'source_input_exact_primitive_reduction':True,'sources':{files.ref(path):files.sha(path) for path in sources},'artifacts':[files.pack(path) for path in artifacts],'scope':'Fresh arithmetic only: exact source-to-G reductions and all820 S-pairs, native828 staircase, every G column expressed in original10 exact norm sources. Complete only after all41 reverse columns pass.'};Path(str(base)+'.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
