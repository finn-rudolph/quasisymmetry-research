# Last updated 2026-11-27 13:01 by X48
"""Check full K0QF compatibility in the exact projected finite algebra."""
import argparse
from hashlib import sha256
from pathlib import Path
import pickle

from qslib import msolve,singular,weights
from i105_a1_algebra import terms_text,unweight_basis
from i105_exact import P,SCRATCH

SOURCE=SCRATCH/"K0QF_g16.ms"
SOURCE_HASH="7998e3947a9da0a5005f1dc412240bf3bad197f1025e15617f18ae7a04a51e5c"
MAT=SCRATCH/"i105_K0Q_full_matrix.pkl"
TRIPLES=[(8,24,27),(8,26,27),(8,24,26)]


def matrix_entry(polynomial):
    """Substitute h=hh, s=hh*S, a=hh*A, and reduce hh² to u."""
    result={}
    for m,c in polynomial.items():
        assert not any(m[j] for j in (2,3,5,6))
        e=m[0]+m[1]+m[4]
        key=(e%2,e//2,m[1],m[4])
        result[key]=(result.get(key,0)+int(c))%P
    return terms_text({m:c for m,c in result.items() if c},("hh","ph","ps","e3_1"))


def make_script(basis,source,active,columns):
    normal=",\n".join(map(unweight_basis,basis.basis))
    equations=",\n".join(unweight_basis(terms_text(f,source.variables)) for f in source.polys)
    head=f"""
ring cc={P},(hh,{','.join(basis.variables)}),(dp(1),wp(16,1,1,1,1));
ideal projected={normal},hh^2-ph;
attrib(projected,"isSB",1);
ideal originals={equations};
print("lifted projected length"); print(vdim(projected));
print("source normal forms"); print(size(reduce(originals,projected)));
matrix entry[{len(active)}][7];
"""
    for j,column in enumerate(columns,1):
        for i,f in enumerate(column,1):
            if f:
                head+=f"entry[{i},{j}]=reduce({matrix_entry(f)},projected);\n"
    head+=f"""
matrix allrows[{len(active)}][5];
int k;
for (k=1;k<={len(active)};k++)
{{
    allrows[k,1]=entry[k,1];
    allrows[k,2]=entry[k,2];
    allrows[k,3]=entry[k,3];
    allrows[k,4]=entry[k,4];
    allrows[k,5]=reduce(entry[k,5]+2*e5_1*entry[k,6]+e5_1^2*entry[k,7],projected);
}}
ideal lost;
matrix three[3][4];
"""
    for ids in TRIPLES:
        for i,row in enumerate(ids,1):
            k=active.index(row)+1
            for j in range(1,5):
                head+=f"three[{i},{j}]=allrows[{k},{j}];\n"
        head+="lost=lost+reduce(minor(three,3),projected);\n"
    head+="""
option(redSB);
ideal pivotloss=std(projected+lost);
print("selected linear pivot failure length"); print(vdim(pivotloss));
ideal compatible=projected;
int first,second;
"""
    head+=f"""
matrix small[{len(active)}][4];
for (first=1;first<=2;first++)
{{
    for (second=first+1;second<=3;second++)
    {{
        if (reduce(1,compatible)==0) {{ break; }}
        for (k=1;k<={len(active)};k++)
        {{
            small[k,1]=reduce(allrows[k,first],compatible);
            small[k,2]=reduce(allrows[k,second],compatible);
            small[k,3]=reduce(allrows[k,4],compatible);
            small[k,4]=reduce(allrows[k,5],compatible);
        }}
        compatible=std(compatible+reduce(minor(small,4),compatible));
        print("compatibility after relative pair"); print(first); print(second);
        print(vdim(compatible));
    }}
}}
print("full compatibility length"); print(vdim(compatible));
short=0;
print("BEGIN COMPATIBLE BASIS");
for (k=1;k<=size(compatible);k++) {{ print(compatible[k]); }}
print("END COMPATIBLE BASIS");
"""
    return head


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("basis",type=Path)
    p.add_argument("--length",type=int,required=True,help="verified unweighted g1 quotient length")
    args=p.parse_args()
    basis=msolve.read_answer(args.basis,mode="g2")
    assert basis.ok and not basis.is_unit and basis.char==P
    assert basis.variables==("zg0","ph","ps","e3_1","e5_1")
    source,source_hash=weights.read_input(SOURCE)
    assert source_hash==SOURCE_HASH and source.variables==basis.variables
    with MAT.open("rb") as f:
        active,columns=pickle.load(f)
    print("basis SHA-256",sha256(args.basis.read_bytes()).hexdigest(),flush=True)
    print("matrix data SHA-256",sha256(MAT.read_bytes()).hexdigest(),flush=True)
    script=make_script(basis,source,list(active),columns)
    result=singular.run(script,timeout=180,script_path=SCRATCH/"i105_K0Q_algebra.sing",
                        log_path=SCRATCH/"i105_K0Q_algebra.singular.txt")
    print(result.output.strip(),flush=True)
    if not result.ok:
        raise SystemExit(result.reason)
    lines=result.output.splitlines()
    assert lines[lines.index("lifted projected length")+1]==str(2*args.length)
    assert lines[lines.index("source normal forms")+1]=="0"


if __name__=="__main__":
    main()
