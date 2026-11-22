# Last updated 2026-11-22 18:20 by X41 (Codex), independent assistant
"""Exact counterexample to a degree-only degree-six Macaulay converse.
This is an auxiliary family, not a claimed counterexample within X41's jets.
"""
import json,subprocess,time
from pathlib import Path
from flint import fmpq,fmpq_mat,fmpq_mpoly_ctx,Ordering

HERE=Path(__file__).resolve().parent;ROOT=HERE.parent.parent
def main():
    start=time.monotonic();ctx=fmpq_mpoly_ctx.get(['A','B'],ordering=Ordering.lex);A,B=ctx.gens()
    F=B**2+A**2*B+A**3;G=A**4+A*B**2+1;H1=G+1+B*F;H2=A**2*B**2+B*F
    fs=[F,G,H1,H2];assert H1-G-B*F==1
    U=G-A*F;P=A**9+A**5+1;assert U==1-A**3*B
    assert P==A**6*F+U*(A**3*B+1+A**5)
    rows=[];support=set();labels=[]
    for k,f in enumerate(fs):
        d=int(f.total_degree())
        for i in range(7-d):
            for j in range(7-d-i):
                row=(f*A**i*B**j).to_dict();rows.append(row);support.update(row);labels.append([k,i,j])
    support=sorted(support);M=fmpq_mat([[row.get(mon,0) for mon in support] for row in rows]);red,rank=M.rref()
    pivots=[next(j for j in range(M.ncols()) if red[i,j]) for i in range(rank)]
    vectors=[]
    for free in sorted(set(range(M.ncols()))-set(pivots)):
        v=[fmpq(0)]*M.ncols();v[free]=1
        for i,j in enumerate(pivots):v[j]=-red[i,free]
        vectors.append(v)
    assert M.ncols()==26 and rank<26
    selected=M.transpose().rref()[0];selectedrows=[next(j for j in range(M.nrows()) if selected[i,j]) for i in range(rank)]
    minor=fmpq_mat([[M[i,j] for j in pivots] for i in selectedrows]);assert minor.det()
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip();script=HERE/'runs'/'macaulay_truncation_example.sing'
    lines=['// Last updated '+stamp+' by X41 (Codex)','ring R=0,(A,B),dp;',
      'poly F='+str(F)+';poly G='+str(G)+';poly H1='+str(H1)+';poly H2='+str(H2)+';',
      'if(H1-G-B*F!=1){ERROR("UNIT_IDENTITY_FAILED");}',
      'if(A^9+A^5+1-A^6*F-(G-A*F)*(A^3*B+1+A^5)!=0){ERROR("NONIC_IDENTITY_FAILED");}',
      'matrix M['+str(M.nrows())+']['+str(M.ncols())+']='+','.join(str(M[i,j]) for i in range(M.nrows()) for j in range(M.ncols()))+';',
      'matrix K[26]['+str(len(vectors))+']='+','.join(str(v[i]) for i in range(26) for v in vectors)+';',
      'if(size(ideal(M*K))!=0){ERROR("KERNEL_FAILED");}',
      'matrix T['+str(rank)+']['+str(rank)+']='+','.join(str(minor[i,j]) for i in range(rank) for j in range(rank))+';',
      'if(det(T)==0){ERROR("RANK_LOWER_BOUND_FAILED");}',
      'print("EXACT_COUNTEREXAMPLE_CHECKED RANK '+str(rank)+' COLUMNS 26 UNIT_IDEAL");quit;']
    script.write_text('\n'.join(lines)+'\n');run=subprocess.run(['Singular','-q',str(script.relative_to(ROOT))],capture_output=True,text=True,timeout=10)
    text=run.stdout+run.stderr;ok=run.returncode==0 and 'EXACT_COUNTEREXAMPLE_CHECKED' in text and not any(s.lstrip().startswith('?') for s in text.splitlines())
    (HERE/'runs'/'macaulay_truncation_example.solver.txt').write_text(text)
    out={'updated':stamp+' by X41 (Codex)','passed':ok,'polynomials':dict(zip(('F','G','H1','H2'),map(str,fs))),
      'rows':M.nrows(),'columns':M.ncols(),'rank':rank,'support':[[int(e) for e in mon] for mon in support],
      'kernel_vectors':[[str(c) for c in v] for v in vectors],
      'unit_identity':'H1-G-B*F=1','nonic_identity':'A^9+A^5+1=A^6*F+(G-A*F)*(A^3*B+1+A^5)',
      'scope':'Auxiliary counterexample: finite F/G algebra length9 and a length2 fixed infinity subscheme do not imply full degree6 Macaulay row rank whenever the four-core ideal is unit. Not an actual X41 parameter specialization.'}
    (HERE/'runs'/'macaulay_truncation_example.json').write_text(json.dumps(out,indent=2)+'\n')
    print(text.rstrip());print('PASSED',ok,'SECONDS',round(time.monotonic()-start,3))
    if not ok:raise SystemExit(1)

if __name__=='__main__':main()
