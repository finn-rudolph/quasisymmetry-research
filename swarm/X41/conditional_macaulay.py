# Last updated 2026-11-22 17:23 by X41 (Codex), parameter-input assistant
"""Exact small Macaulay determinants giving conditional parameter containers.

Only A,B are unknowns in the coefficient matrix; r,z remain polynomial
parameters. Full-support square minors are selected by exact evaluation at
(r,z)=(6,1). A nonzero determinant yields a symbolic adjugate certificate for1.
No determinant is expanded in two parameters and no GB is run.
"""
import gzip,hashlib,itertools,json,resource,subprocess,time
from pathlib import Path
from flint import fmpq,fmpq_mat,fmpq_mpoly_ctx,Ordering
from schur import parse_generic

HERE=Path(__file__).resolve().parent


def main():
    start=time.monotonic();source=HERE/'runs'/'scaled_conditional.json';raw=source.read_bytes();data=json.loads(raw)
    names=data['names'];ctx=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex)
    parameters=fmpq_mpoly_ctx.get(['r','z'],ordering=Ordering.lex)
    polynomials=[parse_generic(row['poly'],ctx,names) for row in data['rows']]
    core_labels={'D[0,0,5]','D[3,0,3]','D[0,0,7]','D[6,0,1]'}
    core=[i for i,row in enumerate(data['rows']) if any(label in core_labels for st,label in row['labels'])]
    reports=[];certificates=[]
    for kind,indices in [('core',core),('all',list(range(len(polynomials))))]:
        for degree in range(4,8):
            rows=[];rowlabels=[];support=set()
            for index in indices:
                f=polynomials[index];fg=f.to_dict();bgdegree=max(int(m[0]+m[1]) for m in fg)
                if bgdegree>degree:continue
                for i in range(degree-bgdegree+1):
                    for j in range(degree-bgdegree+1-i):
                        groups={}
                        for m,c in fg.items():
                            mon=(int(m[0])+i,int(m[1])+j);param=(int(m[2]),int(m[3]))
                            groups.setdefault(mon,{})[param]=c
                        row={mon:parameters.from_dict(co) for mon,co in groups.items()}
                        rows.append(row);rowlabels.append({'source_index':index,'A_power':i,'B_power':j})
                        support.update(row)
            support=sorted(support);assert (0,0) in support
            evalrow=lambda row:[sum((c*fmpq(6)**m[0] for m,c in row.get(mon,parameters.constant(0)).to_dict().items()),fmpq(0)) for mon in support]
            evaluated=[evalrow(row) for row in rows]
            point=fmpq_mat(evaluated);rref,rank=point.transpose().rref()
            record={'kind':kind,'degree':degree,'rows':len(rows),'columns':len(support),'rank_at_6_1':rank}
            reports.append(record);print('MACAULAY',record,'MAXRSS_KB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
            if rank!=len(support):continue
            selections=[]
            for variant,order in [('forward',list(range(len(rows)))),('reverse',list(reversed(range(len(rows))))),
                                  ('rotate',list(range(7,len(rows)))+list(range(min(7,len(rows)))) )]:
                permuted=fmpq_mat([evaluated[i] for i in order]);red,rk=permuted.transpose().rref();assert rk==len(support)
                selected=[order[next(j for j in range(red.ncols()) if red[i,j])] for i in range(rk)]
                if set(selected) in [set(s['selected_rows']) for s in selections]:continue
                square=fmpq_mat([evaluated[i] for i in selected]);det=square.det();assert det
                # Every symbolic coefficient entry is explicitly retained.
                matrix=[[str(rows[i].get(mon,parameters.constant(0))) for mon in support] for i in selected]
                item={'variant':variant,'selected_rows':selected,'selected_definitions':[rowlabels[i] for i in selected],
                      'matrix':matrix,'determinant_at_r6_z1':str(det),'determinant_at_r6_z1_sha256':hashlib.sha256(str(det).encode()).hexdigest()}
                selections.append(item)
                print('CERTIFICATE',kind,'DEGREE',degree,'SIZE',len(support),'VARIANT',variant,
                      'POINT_DET_DIGITS',len(str(det)),flush=True)
            certificates.append({'kind':kind,'degree':degree,'support_A_B':support,'constant_column':support.index((0,0)),
              'available_row_definitions':rowlabels,'selections':selections})
            break
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    output={'updated':stamp+' by X41 (Codex)','source_sha256':hashlib.sha256(raw).hexdigest(),'reports':reports,
      'certificates':certificates,'sample_parameters':{'r':'6','z':'1'},
      'identity':'For each square coefficient matrix M with rows monomial*source_f, D=det(M) satisfies D=e_const^T*adj(M)*f_vector. This is a polynomial ideal identity over Q[r,z,A,B].',
      'scope':'Each nonzero determinant is an explicit proper curve container for the CONDITIONAL incidence projection. No full normalized-system necessity or finiteness claim.'}
    target=HERE/'runs'/'conditional_macaulay.json.gz';packed=gzip.compress((json.dumps(output,separators=(',',':'))+'\n').encode(),mtime=0)
    assert len(packed)<1900000;target.write_bytes(packed)
    print('DONE BYTES',len(packed),'SECONDS',round(time.monotonic()-start,3),'MAXRSS_KB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
          'SHA256',hashlib.sha256(packed).hexdigest(),flush=True)


if __name__=='__main__':main()
