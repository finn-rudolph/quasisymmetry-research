# Last updated 2026-11-22 18:23 by X41 (Codex), moving-family assistant
"""Exact original-J10 h0 top-block and candidate tail-trade audit."""
import argparse,gzip,hashlib,itertools,json,subprocess,time
from fractions import Fraction
from pathlib import Path
from flint import fmpq,fmpq_mpoly_ctx,Ordering
HERE=Path(__file__).resolve().parent

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--stage',type=int,choices=[10,11],default=10);args=ap.parse_args()
    L=args.stage;n=L-3;an=f'a{n}v';sn=f's{n-1}v';nn=f'nr{n}';ni=f'ni{n}'
    started=time.time();source=HERE/'prior/runs'/f'J_L{L}.json.gz';d=json.loads(gzip.decompress(source.read_bytes()))
    names=['g0']+d['avars'];ctx=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);g=ctx.gens()[0];zero=ctx.constant(0)
    indices=[d['names'].index(nm) for nm in names];hi=d['names'].index('h0');a7i=names.index(an)
    def convert(poly):
        out={}
        for key,text in poly.items():
            mon=tuple(map(int,key.split(',')))
            if mon[hi]:continue
            ex=tuple(mon[i] for i in indices);co=Fraction(text)
            assert all(not e or i in indices or i==hi for i,e in enumerate(mon))
            out[ex]=fmpq(co.numerator,co.denominator)
        return ctx.from_dict(out)
    rows=[];columns=[];tail=[];baddepend=[]
    for stage,label,row in d['rows']:
        rr={nm:convert(f) for nm,f in row.items()};s=rr.get(sn,zero);i=rr.get(ni,zero);r=rr.get(nn,zero)
        tau=-n*s+i;assert not tau
        tail.append({'stage':stage,'label':label,'value':str(tau)})
        w=rr.get('s0',zero).derivative(a7i)
        assert not w+2*r,('background-realnormal identity failed',stage,label)
        for nm,f in rr.items():
            if f.degrees()[a7i]>0 and nm!='s0':baddepend.append((stage,label,nm))
            assert f.degrees()[a7i]<=1
        assert not baddepend
        for f in [w,s,r]:assert not f or not any(f.degrees()[1:])
        rows.append((stage,label,rr));columns.append([w,s,r])
    def det2(M):return M[0][0]*M[1][1]-M[0][1]*M[1][0]
    def det3(M):return M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1])-M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])+M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0])
    active=[i for i,row in enumerate(columns) if any(bool(f) for f in row)];rank3=[]
    for ids in itertools.combinations(active,3):
        determinant=det3([columns[i] for i in ids])
        if determinant:rank3.append((ids,determinant));break
    rank2=[]
    if not rank3:
        for ids in itertools.combinations(active,2):
            for cs in itertools.combinations(range(3),2):
                determinant=det2([[columns[i][j] for j in cs] for i in ids])
                if determinant:rank2.append((ids,cs,determinant));break
            if rank2:break
    print('TOPBLOCK rank',3 if rank3 else 2 if rank2 else '<2','active rows',len(active),flush=True)
    minors=[]
    for ids,determinant in rank3:
        print('RANK3 MINOR',[rows[i][:2] for i in ids],determinant,flush=True)
        minors.append({'rank':3,'rows':[list(rows[i][:2]) for i in ids],'columns':[an+'_derivative_s0',sn,nn],'determinant':str(determinant)})
    for ids,cs,determinant in rank2:
        print('RANK2 MINOR',[rows[i][:2] for i in ids],cs,determinant,flush=True)
        minors.append({'rank':2,'rows':[list(rows[i][:2]) for i in ids],'columns':[[an+'_derivative_s0',sn,nn][j] for j in cs],'determinant':str(determinant)})
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    out={'updated':stamp+' by X41 (Codex)','source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'names':names,
         'stage':L,'tail':f'-{n}*e_{sn} + e_{ni}','tail_original_rows_checked':len(rows),'top_background_appears_only_in_s0_and_linearly':True,
         'exact_identity':f'D_{an}(J_s0) = -2*J_{nn}; J_{ni}={n}*J_{sn}',
         'transport':f'{an} changes bydelta, v_{nn} changes by2*delta, othernormalcoords unchanged; v_s0=1',
         'topblock_columns':[an+'_derivative_s0',sn,nn],'topblock_rows':[{'stage':st,'label':lab,'entries':[str(f) for f in columns[i]]} for i,(st,lab,_) in enumerate(rows)],
         'topblock_rank':3 if rank3 else 2 if rank2 else None,'minors':minors,'elapsed_seconds':time.time()-started}
    dest=HERE/'runs'/f'tail{L}_trade.json';dest.write_text(json.dumps(out,indent=2)+'\n');print('DONE seconds',round(time.time()-started,3),flush=True)

if __name__=='__main__':main()
