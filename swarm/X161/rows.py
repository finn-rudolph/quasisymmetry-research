"""Five raw longitudinal identities and their explicit differential combinations.

The multiplier tables are the sparse lists in X151. Use the whole forced
rows including both phases of all transported pairs. No C42 or C42 jet.
"""
import sys,traceback,re
from pathlib import Path
from flint import fmpq_mpoly
HOME=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(HOME/'X152'))
import transfer

def poly(r,line):
    names=dict(x='X',ni='h',nu='n',ki='L')
    line=re.sub(r'\b(x|ni|nu|ki)\b',lambda m:names[m[0]],line)
    return fmpq_mpoly(line,r.R)

def table(name):
    return (HOME/'X151'/(name+'.txt')).read_text().splitlines()

def combine(r,raw,big=True,parse=None):
    if parse is None:parse=lambda line:poly(r,line)
    F=dict(Q=raw['Q2'],C=raw['C32'],M=raw['Q3'])
    jets={}
    def diff(name,z):
        key=(name,z)
        if key not in jets:
            if not z:jets[key]=raw['C32'] if name=='rawC' else F[name]
            else:jets[key]=r.D(diff(name,z-1))
        return jets[key]
    count=dict(C=0,M=0)
    for line in table('row_lifts'):
        match=re.fullmatch(r'(CQ|MC|MQ)([0-9]+) (.*)',line)
        if not match:continue
        (name,src),z,value=match.groups()
        F[name]+=parse(value)*diff('rawC' if src=='C' else 'Q',int(z))
        count[name]+=1
    assert count==dict(C=3,M=5)
    F['C'],F['M']=r.red(F['C']),r.red(F['M'])
    for key,label in [('N','C43')]+([('B','Q4')] if big else []):
        row=raw[label]
        for line in table('drop'+label.lstrip('C')):
            match=re.fullmatch(r'(jet [0-9]+|[QCM]1*) (.*)',line)
            if not match:continue
            sym,value=match.groups()
            if sym.startswith('jet '):src,z='Q',int(sym[4:])
            else:src,z=sym[0],len(sym)-1
            row-=parse(value)*diff(src,z)
        F[key]=r.red(row)
    return F

def build(big=False):
    r,R=transfer.raw()
    return r,combine(r,{k:R[k] for k in ['Q2','C32','Q3','C43','Q4']},big)

def verify():
    r,R=transfer.raw()
    F=combine(r,{k:R[k] for k in ['Q2','C32','Q3','C43','Q4']})
    other=transfer.reduced(r,R)
    for key,label in [('N','C43'),('B','Q4')]:
        other[key]=transfer.lower(r,other,R[label],'drop'+label.lstrip('C'))
    for name,val in F.items():
        f=val-other[name]
        print(name,'terms',len(val),'difference',len(f),str(f)[:220],flush=True)
    assert F==other
    print('PASS')
if __name__=='__main__':
    try:verify()
    except Exception:traceback.print_exc();raise SystemExit(3)
