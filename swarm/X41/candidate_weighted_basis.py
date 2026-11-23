# Last updated 2026-11-22 22:38 by X41 (Codex), structural assistant
"""Small weighted candidate GB and exact lift, preserving every parameter denominator."""
import json,time,subprocess,hashlib,resource,os
from pathlib import Path
H=Path(__file__).resolve().parent;start=time.time();source=H/'runs/quadratic_elimination.json';d=json.loads(source.read_text())
stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
def fix(s):
    for a,b in [('h0','h'),('g0','g'),('a2v','X'),('a3v','Y')]:s=s.replace(a,b)
    return s
base=H/'runs/candidate_weighted_basis';cert=str(base)+'.singcert';den=str(base)+'_denominators.txt'
for s in [cert,den]:
    if Path(s).exists():Path(s).unlink()
code='// Last updated '+stamp+' by X41 (Codex)\nring rr=(0,h,g),(Y,X),wp(2,1);\nshort=0;\noption(redSB);\n'
code+='ideal II='+fix(d['F'])+','+fix(d['G'])+';\nideal GG=std(II);\nprint("BASIS_SIZE "+string(size(GG)));\nGG;\n'
code+='matrix TT=lift(II,GG);\nif(size(ideal(matrix(II)*TT-matrix(GG)))!=0){ERROR("LIFT_FAILURE");}\n'
code+='write("'+cert+'","// Last updated '+stamp+' by X41 (Codex)");\n'
code+='write("'+cert+'","ring rr=(0,h,g),(Y,X),wp(2,1);");\n'
code+='write("'+cert+'","ideal II="+string(II)+";");\nwrite("'+cert+'","ideal GG="+string(GG)+";");\n'
code+='write("'+cert+'","matrix TT[2]["+string(ncols(TT))+"]="+string(TT)+";");\n'
code+='int i,j;poly pp;number dd;\nfor(i=1;i<=size(GG);i++){pp=GG[i];while(pp!=0){dd=denominator(leadcoef(pp));write("'+den+'",string(dd));pp=pp-lead(pp);}}\n'
code+='for(i=1;i<=nrows(TT);i++){for(j=1;j<=ncols(TT);j++){pp=TT[i,j];while(pp!=0){dd=denominator(leadcoef(pp));write("'+den+'",string(dd));pp=pp-lead(pp);}}}\n'
code+='for(i=1;i<=size(GG);i++){print("LEADING "+string(lead(GG[i])));}\n'
code+='ideal BB=1,X,X^2,X^3,X^4,X^5,Y,X*Y,X^2*Y;\n'
code+='matrix MX[9][9];matrix MY[9][9];poly qq;\n'
code+='for(i=1;i<=9;i++){pp=reduce(X*BB[i],GG);qq=reduce(Y*BB[i],GG);while(pp!=0){for(j=1;j<=9;j++){if(leadmonom(pp)==BB[j]){MX[j,i]=leadcoef(pp);}}pp=pp-lead(pp);}while(qq!=0){for(j=1;j<=9;j++){if(leadmonom(qq)==BB[j]){MY[j,i]=leadcoef(qq);}}qq=qq-lead(qq);}}\n'
code+='for(i=1;i<=9;i++){pp=0;qq=0;for(j=1;j<=9;j++){pp=pp+BB[j]*MX[j,i];qq=qq+BB[j]*MY[j,i];}if(reduce(X*BB[i]-pp,GG)!=0){ERROR("X_MATRIX_BAD");}if(reduce(Y*BB[i]-qq,GG)!=0){ERROR("Y_MATRIX_BAD");}}\n'
code+='if(size(ideal(MX*MY-MY*MX))!=0){ERROR("COMMUTATOR_BAD");}\n'
code+='write("'+cert+'","matrix MX[9][9]="+string(MX)+";");\nwrite("'+cert+'","matrix MY[9][9]="+string(MY)+";");\n'
code+='print("DIM "+string(dim(GG))+" VDIM "+string(vdim(GG)));\nprint("PASS weighted basis and exact ideal lift");\nquit;\n'
script=Path(str(base)+'.sing');script.write_text(code);log=Path(str(base)+'_singular.txt')
with log.open('w') as out:
    child=subprocess.Popen(['Singular','-q',str(script)],stdout=out,stderr=subprocess.STDOUT)
    peak=0
    while child.poll() is None:
        try:
            data=Path('/proc/'+str(child.pid)+'/status').read_text()
            for ln in data.splitlines():
                if ln.startswith('VmRSS:'):peak=max(peak,int(ln.split()[1]))
        except FileNotFoundError:pass
        if peak>200000:
            child.terminate();child.wait();raise RuntimeError('Light 200MB RSS boundary, no mathematical conclusion')
        time.sleep(.1)
    assert child.returncode==0
text=log.read_text();assert 'PASS weighted basis and exact ideal lift' in text and not any(q.lstrip().startswith(('?','// **','// ?')) for q in text.splitlines()),'Singular diagnostic; inspect retained log'
meta={'updated':stamp,'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'source':source.name,
 'seconds':time.time()-start,'peak_child_rss_kb':peak,'certificate':Path(cert).name,'denominators':Path(den).name,'status':'PASS'}
(H/'runs/candidate_weighted_basis.json').write_text(json.dumps(meta,indent=2)+'\n')
print(meta,flush=True)
