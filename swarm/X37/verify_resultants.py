# Last updated 2026-11-18 22:48 by X37
"""Recompute the stage-9 elimination from its 69 integer terms in Singular."""
import json
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
source = json.loads((HERE/"stage9_equations.json").read_text())
assert source["level"]==9 and source["inverse_b"] and source["scaling"]==[1,1,0]
assert source["names"]==["H","B","W"]
names = ("H","Z","W")
labels = ("T[2,3,0]","T[0,2,3]","T[2,1,2]","T[2,0,3]")
assert set(source["equations"]) == set(labels)
polys = []
for label in labels:
    terms = []
    for mon, text in source["equations"][label]:
        assert len(mon)==3 and all(isinstance(e,int) and e>=0 for e in mon)
        coef = int(text)
        factors = [str(abs(coef))] + [n+"^"+str(e) for e,n in zip(mon,names) if e]
        terms.append(("-" if coef<0 else "+")+"*".join(factors))
    polys.append("".join(terms).lstrip("+"))

for fault in (False,True):
    script = "ring r=0,(H,Z,W),dp;\nideal F="+",\n".join(polys)+";\n"
    if fault:
        script += "int k; for(k=1;k<=size(F);k++){F[k]=F[k]-subst(subst(subst(F[k],H,1),Z,1),W,1);}\n"
    script += """
proc loc(poly f){if(f==0){return(f);} while(subst(f,H,0)==0){f=f/H;} return(f/leadcoef(f));}
poly pp=loc(resultant(F[1],F[2],Z)); poly qq=loc(resultant(F[1],F[3],Z));
poly rr=loc(resultant(F[1],F[4],Z)); poly ss=loc(resultant(F[2],F[3],Z));
poly uf=loc(resultant(pp,qq,W)); poly ug=loc(resultant(pp,rr,W)); poly uh=loc(resultant(pp,ss,W));
poly uv=gcd(uf,ug); poly common=gcd(uv,uh);
print("DEGREES "+string(deg(uf))+" "+string(deg(ug))+" "+string(deg(uh))+" "+string(deg(uv))+" "+string(deg(common)));
if (common!=0 && deg(common)==0){print("X37_CONSTANT");} else {print("X37_NONCONSTANT");}
quit;
"""
    checked = subprocess.run(["Singular","-q"],input=script,capture_output=True,text=True,timeout=55)
    output = (checked.stdout+checked.stderr).splitlines()
    assert checked.returncode==0 and not any(line.lstrip().startswith("?") for line in output), output[:5]
    if fault:
        assert output.count("X37_NONCONSTANT")==1 and "DEGREES 34 34 54 9 1" in output, output
    else:
        assert output.count("X37_CONSTANT")==1 and "DEGREES 31 33 51 8 0" in output, output
    print("planted (1,1,1)" if fault else "certificate", *output, sep=" | ")
