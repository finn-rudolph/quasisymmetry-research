# Last updated 2026-11-22 22:41 by X41 (Codex), structural assistant
"""Genuine original stage11 H1/H2 multiplication in the global candidate basis."""
import json,time,subprocess,hashlib
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
H=Path(__file__).resolve().parent;start=time.time();source=H/'runs/candidate_forward_reduce.json';d=json.loads(source.read_text())
stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
def fix(s):
    for a,b in [('h0','h'),('g0','g'),('a2v','X'),('a3v','Y')]:s=s.replace(a,b)
    return s
base=H/'runs/candidate_obstruction_matrices';cert=str(base)+'.singcert';den=str(base)+'_denominators.txt'
for s in [cert,den]:
    if Path(s).exists():Path(s).unlink()
code='// Last updated '+stamp+' by X41 (Codex)\n<"'+str(H/'runs/candidate_weighted_basis.singcert')+'";\nshort=0;\nattrib(GG,"isSB",1);\n'
code+='poly HH1='+fix(d['nonzero_remainders'][0]['H'])+';\npoly HH2='+fix(d['nonzero_remainders'][1]['H'])+';\n'
code+='ideal BB=1,X,X^2,X^3,X^4,X^5,Y,X*Y,X^2*Y;\nmatrix M1[9][9];matrix M2[9][9];int i,j;poly pp,qq;number dd;\n'
code+='for(i=1;i<=9;i++){pp=reduce(HH1*BB[i],GG);qq=reduce(HH2*BB[i],GG);while(pp!=0){for(j=1;j<=9;j++){if(leadmonom(pp)==BB[j]){M1[j,i]=leadcoef(pp);}}pp=pp-lead(pp);}while(qq!=0){for(j=1;j<=9;j++){if(leadmonom(qq)==BB[j]){M2[j,i]=leadcoef(qq);}}qq=qq-lead(qq);}}\n'
code+='for(i=1;i<=9;i++){pp=0;qq=0;for(j=1;j<=9;j++){pp=pp+BB[j]*M1[j,i];qq=qq+BB[j]*M2[j,i];}if(reduce(HH1*BB[i]-pp,GG)!=0){ERROR("H1_MATRIX_BAD");}if(reduce(HH2*BB[i]-qq,GG)!=0){ERROR("H2_MATRIX_BAD");}}\n'
code+='write("'+cert+'","// Last updated '+stamp+' by X41 (Codex)");\n'
code+='write("'+cert+'","poly HH1="+string(HH1)+";");\nwrite("'+cert+'","poly HH2="+string(HH2)+";");\n'
code+='write("'+cert+'","matrix M1[9][9]="+string(M1)+";");\nwrite("'+cert+'","matrix M2[9][9]="+string(M2)+";");\n'
code+='for(i=1;i<=9;i++){for(j=1;j<=9;j++){dd=denominator(leadcoef(M1[i,j]));write("'+den+'",string(dd));dd=denominator(leadcoef(M2[i,j]));write("'+den+'",string(dd));dd=denominator(leadcoef(MX[i,j]));write("'+den+'",string(dd));dd=denominator(leadcoef(MY[i,j]));write("'+den+'",string(dd));}}\n'
code+='print("PASS original H multiplication and original-degree normal form checks");\nquit;\n'
script=Path(str(base)+'.sing');script.write_text(code);log=Path(str(base)+'_singular.txt')
with log.open('w') as out:
    child=subprocess.Popen(['Singular','-q',str(script)],stdout=out,stderr=subprocess.STDOUT);peak=0
    while child.poll() is None:
        try:
            for ln in Path('/proc/'+str(child.pid)+'/status').read_text().splitlines():
                if ln.startswith('VmRSS:'):peak=max(peak,int(ln.split()[1]))
        except FileNotFoundError:pass
        if peak>200000:
            child.terminate();child.wait();raise RuntimeError('Light 200MB RSS boundary; no mathematical conclusion')
        time.sleep(.1)
    assert child.returncode==0
txt=log.read_text();assert 'PASS original H multiplication' in txt and not any(q.lstrip().startswith(('?','// **','// ?')) for q in txt.splitlines()),'Singular diagnostic; inspect log'
c=fmpq_mpoly_ctx.get(['h','g'],ordering=Ordering.lex);h,g=c.gens();allowed=[g,6*h+g,2*h-g];facts=[]
for s in sorted(set(Path(den).read_text().splitlines()+ (H/'runs/candidate_weighted_basis_denominators.txt').read_text().splitlines())):
    if not s.strip():continue
    q=parse(s.replace('(','').replace(')',''),c,['h','g']);unit,fac=q.factor();check=c.constant(unit)
    for f,e in fac:
        check*=f**e
        assert any(not divmod(f,a)[1] for a in allowed),(s,str(f))
    assert q==check;facts.append({'denominator':s,'unit':str(unit),'factors':[[str(f),int(e)] for f,e in fac]})
assert Path(cert).stat().st_size<1900000
meta={'updated':stamp,'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'source':source.name,
 'source_labels':[q['label'] for q in d['nonzero_remainders']], 'basis':['1','X','X^2','X^3','X^4','X^5','Y','X*Y','X^2*Y'],
 'seconds':time.time()-start,'peak_child_rss_kb':peak,'certificate':Path(cert).name,'denominator_factorizations':facts,
 'guard':'g*(6*h+g)*(2*h-g)','status':'PASS exact original H1,H2 multiplication; all denominators use only the global free-basis guard'}
(H/'runs/candidate_obstruction_matrices.json').write_text(json.dumps(meta,separators=(',',':'))+'\n')
print(meta['status'],'seconds',round(time.time()-start,3),'peak',peak,'bytes',Path(cert).stat().st_size,flush=True)
