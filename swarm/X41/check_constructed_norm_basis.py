# Last updated 2026-11-22 23:18 by X41 (Codex), structural assistant
"""Independent source/basis certificate for the modular degree828 norm plane.

Source lift, both ideal inclusions, every Buchberger pair, and a planted error
are checked. The monitored200MB boundary is scheduling only, never a result.
"""
import argparse,json,time,subprocess,hashlib,gzip,os
from pathlib import Path
from qslib.msolve import parse_input,parse_answer
from singular_log_audit import fatal_messages
H=Path(__file__).resolve().parent;ap=argparse.ArgumentParser();ap.add_argument('--prime',type=int,default=65521);ap.add_argument('--rss-limit-kb',type=int,default=200000);args=ap.parse_args();p=args.prime;start=time.time()
inp=H/'cluster/inputs'/f'constructed_norm_plane_p{p}.ms';answer=H/'runs'/f'constructed_norm_plane_p{p}.basis.txt'
raw=parse_input(inp.read_text());ans=parse_answer(answer.read_text(),mode='g2');assert raw.report.ok and raw.char==p and raw.variables==('r','z') and ans.ok and ans.char==p and ans.variables==('r','z')
assert len(raw.polys)==10 and len(ans.basis)==41 and ans.vdim()==828
print('INPUT_DEGREES',[max(map(sum,f)) for f in raw.polys],flush=True)
stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip();base=H/'runs'/f'check_constructed_norm_basis_p{p}';script=Path(str(base)+'.sing');log=Path(str(base)+'_singular.txt')
source_text=','.join(s.strip() for s in '\n'.join(inp.read_text().splitlines()[2:]).strip().rstrip(',').split(','))
code='// Last updated '+stamp+' by X41 (Codex)\nring rr='+str(p)+',(r,z),dp;\nshort=0;option(redSB);\nideal II='+source_text+';\nideal GG='+','.join(ans.basis)+';\n'
code+='print("INPUT_READY "+string(size(II))+" "+string(size(GG)));\nmatrix TT;ideal BB=liftstd(II,TT);\nprint("LIFTSTD_DONE "+string(size(BB)));\n'
code+='attrib(BB,"isSB",1);matrix UU=lift(BB,GG);matrix CC=TT*UU;\n'
code+='if(size(ideal(matrix(II)*CC-matrix(GG)))!=0){ERROR("FORWARD_SOURCE_IDENTITY_FAILED");}\nprint("FORWARD_SOURCE_IDENTITY_OK");\n'
code+='attrib(GG,"isSB",1);if(size(reduce(II,GG))!=0){ERROR("REVERSE_SOURCE_INCLUSION_FAILED");}\nprint("REVERSE_SOURCE_INCLUSION_OK");\n'
code+='int i,j,k,n,ct;intvec ei,ej;poly lm,sp;\nfor(i=1;i<=size(GG);i++){if(leadcoef(GG[i])!=1){ERROR("NONMONIC");}for(j=i+1;j<=size(GG);j++){ei=leadexp(GG[i]);ej=leadexp(GG[j]);lm=1;for(k=1;k<=2;k++){n=ei[k];if(ej[k]>n){n=ej[k];}lm=lm*var(k)^n;}sp=(lm/lead(GG[i]))*GG[i]-(lm/lead(GG[j]))*GG[j];if(reduce(sp,GG)!=0){ERROR("BUCHBERGER_FAILED");}ct++;}}\nprint("BUCHBERGER_PAIRS "+string(ct));\n'
code+='if(dim(GG)!=0 || vdim(GG)!=828){ERROR("DIMENSION_FAILED");}\nprint("EXACT_MODULAR_QUOTIENT_DIMENSION 828");\n'
code+='string fn;poly pp;int blocks;\nfor(j=1;j<=ncols(CC);j++){fn="'+str(base)+'_column"+string(j)+".singcert";write(fn,"// Last updated '+stamp+' by X41 (Codex)");for(i=1;i<=nrows(CC);i++){if(CC[i,j]!=0){write(fn,"CC["+string(i)+","+string(j)+"]="+string(CC[i,j])+";");}}}\n'
code+='CC[1,1]=CC[1,1]+1;if(size(ideal(matrix(II)*CC-matrix(GG)))==0){ERROR("FAULT_INJECTION_MISSED");}\nprint("FAULT_INJECTION_REJECTED");\nprint("CERTIFICATE_COMPLETE");quit;\n'
script.write_text(code);assert script.stat().st_size<1900000
with log.open('w') as fh:
    child=subprocess.Popen(['Singular','-q',str(script)],stdout=fh,stderr=subprocess.STDOUT);peak=0;limited=False;last=0
    while child.poll() is None:
        rss=0
        try:
            for ln in Path('/proc/'+str(child.pid)+'/status').read_text().splitlines():
                if ln.startswith('VmRSS:'):rss=int(ln.split()[1]);peak=max(peak,rss)
        except FileNotFoundError:pass
        elapsed=time.time()-start
        if elapsed-last>15:
            record={'elapsed':elapsed,'rss_kb':rss,'peak_rss_kb':peak};Path(str(base)+'_progress.json').write_text(json.dumps(record)+'\n');print('PROGRESS',record,flush=True);last=elapsed
        if peak>args.rss_limit_kb:
            child.terminate();child.wait();limited=True;break
        time.sleep(.1)
out={'updated':stamp,'prime':p,'source_hashes':{q.name:hashlib.sha256(q.read_bytes()).hexdigest() for q in [inp,answer]},'seconds':time.time()-start,'peak_child_rss_kb':peak,
 'source_rows':10,'returned_basis_rows':41,'script':script.name,'log':log.name,'rss_limit_kb':args.rss_limit_kb,'status':'DEFERRED: monitored memory scheduling boundary, no mathematical conclusion' if limited else 'FINISHED'}
if not limited:
    txt=log.read_text();assert child.returncode==0 and 'CERTIFICATE_COMPLETE' in txt and not fatal_messages(txt) and not any(s.lstrip().startswith('// **') for s in txt.splitlines()),'Singular diagnostic; inspect retained log'
    out['fatal_log_audit']={'passed':True,'fatal_messages':[]}
    out['status']='PASS: exact source↔basis equality, all820 S-pairs, quotient length828, planted error rejected';out['certificate_columns']=[]
    for j in range(1,42):
        path=Path(str(base)+'_column'+str(j)+'.singcert');data=path.read_bytes();digest=hashlib.sha256(data).hexdigest();parts=[]
        for k,offset in enumerate(range(0,len(data),1500000)):
            part=Path(str(path)+f'_part{k}.txt.gz');payload=gzip.compress(data[offset:offset+1500000],mtime=0);assert len(payload)<1900000;part.write_bytes(payload);parts.append({'file':part.name,'sha256':hashlib.sha256(payload).hexdigest()})
        path.unlink();out['certificate_columns'].append({'column':j,'uncompressed_sha256':digest,'parts':parts})
    out['buchberger_pairs']=820;out['quotient_dimension']=828
Path(str(base)+'.json').write_text(json.dumps(out,indent=2)+'\n');print(out['status'],'seconds',round(out['seconds'],3),'peak',peak,flush=True)
