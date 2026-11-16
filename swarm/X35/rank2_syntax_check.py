import subprocess
from pathlib import Path
p=Path('swarm/X35/runs/rank2_syntax.sing');p.write_text('''ring r=0,(P,W,X,Y),(dp,C);
short=0;
module M=[P,1],[P+1,1],[P,1],[P+1,1],[P,1],[P+1,1],[P,1];
matrix TT; module K=liftstd(M,TT);
vector target=[0,1];
vector redv=reduce(target,K); if(redv==0){print("VECTOR_ZERO_PASS");} else {print("VECTOR_ZERO_FAIL");}
matrix qlift=lift(K,module(target)); matrix certmat=TT*qlift;
matrix checkmat=M*certmat;
if(checkmat[1,1]!=target[1] || checkmat[2,1]!=target[2]){ERROR("representation verification failed");}
else {write(":w swarm/X35/runs/rank2_syntax_coef.txt",string(certmat[1,1])); print("RANK2_SYNTAX_PASS");}
quit;
''');r=subprocess.run(['Singular','-q',str(p)],capture_output=True,text=True,timeout=5);print(r.stdout);print(r.stderr);assert r.returncode==0 and 'RANK2_SYNTAX_PASS' in r.stdout
