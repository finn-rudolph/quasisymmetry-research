# Last updated 2026-11-22 18:25 by X41 (Codex), moving-family assistant
"""Exact link from the h0 reduction's S,N to the candidate nr2,nr3 maps."""
import gzip,hashlib,json,subprocess
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from schur import parse_generic
HERE=Path(__file__).resolve().parent

def main():
    source=HERE/'runs/guard11_hzero.json.gz';d=json.loads(gzip.decompress(source.read_bytes()));names=d['par']
    ctx=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);G=dict(zip(names,ctx.gens()));g=G['tau'];x=G['a2v'];zero,one=ctx.constant(0),ctx.constant(1)
    parse=lambda s:parse_generic(s,ctx,names)
    def norm(n,z):
        c=n.gcd(z);n=n/c;z=z/c;lc=z.leading_coefficient();return n/lc,z/lc
    def plus(a,b):return norm(a[0]*b[1]+b[0]*a[1],a[1]*b[1])
    vs=(8*x+g**3-6*g,g);N=plus((g*g/2+1,one),(-vs[0],vs[1]))
    normal={'s0':(one,one),'s1v':vs,'ni2':N};checks=[]
    pivots=dict(d['pivots'])
    for name in ['nr2','ni3','s2v','nr3']:
        row=pivots[name];total=(zero,one)
        for col,text in row['r'].items():
            if col==name:continue
            assert col in normal,(name,col)
            v=normal[col];total=plus(total,(parse(text)*v[0],v[1]))
        normal[name]=norm(-total[0],total[1]*parse(row['r'][name]))
        checks.append({'variable':name,'source_label':row['lab'],'numerator':str(normal[name][0]),'denominator':str(normal[name][1])})
    assert normal['nr2'][0]==g*normal['nr2'][1]/2
    target=2*x+g**3/4-4*g/3
    assert normal['nr3'][0]==target*normal['nr3'][1]
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    out={'updated':stamp+' by X41 (Codex)','source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'names':names,
         'hypotheses':'h=0,g=tau!=0; v_s0=1,S=(8a2+g^3-6g)/g,N=g^2/2+1-S; source unit-pivot equations hold.',
         'nr2':str(g/2),'nr3':str(target),'checks':checks,
         'scope':'Exact polynomial/rational identities, requiring no FG equation, no a4..a8 specialization, and no extra guard.'}
    dest=HERE/'runs/hzero_low_link.json';dest.write_text(json.dumps(out,indent=2)+'\n');print('EXACT nr2',g/2,'nr3',target,'no FG or a8 dependence',flush=True)

if __name__=='__main__':main()
