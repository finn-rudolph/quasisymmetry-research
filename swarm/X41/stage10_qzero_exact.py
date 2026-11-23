# Last updated 2026-11-22 23:00 by X41 (Codex), structural assistant
"""Exact full stage10 source over the exceptional cubic parameter field.

Monitor the separately authorized light200MB scheduling boundary. Reaching it
does not settle the mathematical question; preserve the exact queued input.
"""
import gzip,json,time,subprocess,hashlib,argparse
from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq_poly,fmpq,Ordering,nmod_poly
from affine_reduce import parse
from singular_log_audit import fatal_messages
H=Path(__file__).resolve().parent;ap=argparse.ArgumentParser();ap.add_argument('--rss-limit-kb',type=int,default=200000);args=ap.parse_args();start=time.time();source=H/'runs/scaled_offsets_full10.json.gz';d=json.loads(gzip.decompress(source.read_bytes()));names=d['names']
c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);small=fmpq_mpoly_ctx.get(names[:5]+['t'],ordering=Ordering.lex)
C=fmpq_poly([144,4484,-6408,1515]);unit,factors=nmod_poly([144,4484,-6408,1515],65521).factor();assert len(factors)==1 and factors[0][0].degree()==3 and factors[0][1]==1
C=C/C[3];rt=fmpq_poly([0,1]);zt=(2*rt+6)/3
for f in [rt,zt,rt+8,rt+16,rt-2,rt-8,rt+6]:assert C.gcd(f).degree()==0
polys=[]
for row in d['rows']:
    f=parse(row['polynomial'],c,names);terms={}
    for m,co in f.to_dict().items():
        v=(co*(rt**int(m[5]))*(zt**int(m[6])))%C
        for k,a in enumerate(v.coeffs()):
            key=m[:5]+(k,);terms[key]=terms.get(key,0)+a
    polys.append(str(small.from_dict(terms)))
stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip();base=H/'runs/stage10_qzero_exact';script=Path(str(base)+'.sing');log=Path(str(base)+'_singular.txt');cert=Path(str(base)+'.singcert')
if cert.exists():cert.unlink()
code='// Last updated '+stamp+' by X41 (Codex)\nring rr=(0,t),('+','.join(names[:5])+'),dp;\nminpoly='+str(C).replace('x','t')+';\nshort=0;option(redSB);\nideal II='+','.join(polys)+';\n'
code+='ideal GG=std(II);\nprint("DIM "+string(dim(GG))+" VDIM "+string(vdim(GG)));\n'
code+='write("'+str(base)+'_basis.sing","// Last updated '+stamp+' by X41 (Codex)");write("'+str(base)+'_basis.sing","ideal GG="+string(GG)+";");\n'
code+='print("RED_U "+string(reduce(U,GG)));print("RED_V "+string(reduce(V,GG)));print("RED_W "+string(reduce(W,GG)));\n'
code+='if(reduce(U,GG)!=0 || reduce(V,GG)!=0 || reduce(W,GG)!=0){ERROR("OFFSETS_NOT_ZERO");}else{\n'
code+='ideal VV=U,V,W;matrix LL=lift(II,VV);if(size(ideal(matrix(II)*LL-matrix(VV)))!=0){ERROR("LIFT_BAD");}\n'
code+='write("'+str(cert)+'","// Last updated '+stamp+' by X41 (Codex)");\nwrite("'+str(cert)+'","ring rr=(0,t),('+','.join(names[:5])+'),dp;");\nwrite("'+str(cert)+'","minpoly='+str(C).replace('x','t')+';");\n'
code+='write("'+str(cert)+'","ideal II="+string(II)+";");\nwrite("'+str(cert)+'","ideal GG="+string(GG)+";");\nwrite("'+str(cert)+'","matrix LL[17][3]="+string(LL)+";");\nprint("EXACT_SOURCE_MEMBERSHIP_PASS");}\nquit;\n'
script.write_text(code)
with log.open('w') as fh:
    child=subprocess.Popen(['Singular','-q',str(script)],stdout=fh,stderr=subprocess.STDOUT);peak=0;limited=False;last=0
    while child.poll() is None:
        try:
            for ln in Path('/proc/'+str(child.pid)+'/status').read_text().splitlines():
                if ln.startswith('VmRSS:'):peak=max(peak,int(ln.split()[1]))
        except FileNotFoundError:pass
        elapsed=time.time()-start
        if elapsed-last>15:
            rec={'elapsed':elapsed,'peak_rss_kb':peak};Path(str(base)+'_progress.json').write_text(json.dumps(rec)+'\n');print('PROGRESS',rec,flush=True);last=elapsed
        if peak>args.rss_limit_kb:
            child.terminate();child.wait();limited=True;break
        time.sleep(.1)
out={'updated':stamp,'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'field_minpoly':str(C),'irreducibility_prime':65521,
 'parameter_map':{'r':'t','z':'(2*t+6)/3'},'peak_child_rss_kb':peak,'seconds':time.time()-start,'script':script.name,'log':log.name,
 'rss_limit_kb':args.rss_limit_kb,'status':'DEFERRED: monitored auxiliary memory boundary; no mathematical conclusion' if limited else 'FINISHED'}
if not limited:
    text=log.read_text();assert child.returncode==0 and not fatal_messages(text) and not any(s.lstrip().startswith('// **') for s in text.splitlines()),'Singular diagnostic; inspect log'
    out['source_membership_pass']='EXACT_SOURCE_MEMBERSHIP_PASS' in text;out['output']=text
    if out['source_membership_pass']:
        data=cert.read_bytes();parts=[]
        for k,offset in enumerate(range(0,len(data),1500000)):
            part=Path(str(cert)+f'_part{k}.txt.gz');payload=gzip.compress(data[offset:offset+1500000],mtime=0);assert len(payload)<1900000;part.write_bytes(payload);parts.append({'file':part.name,'sha256':hashlib.sha256(payload).hexdigest()})
        out['certificate']={'uncompressed_sha256':hashlib.sha256(data).hexdigest(),'parts':parts};cert.unlink()
(H/'runs/stage10_qzero_exact.json').write_text(json.dumps(out,indent=2)+'\n')
print(out,flush=True)
