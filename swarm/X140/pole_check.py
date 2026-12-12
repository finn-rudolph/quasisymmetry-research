"""Test the exact local obstruction in (31), using Singular over Q."""
import sys
from qslib import singular as sg
import pole


def main():
    import argparse
    ap=argparse.ArgumentParser()
    ap.add_argument('--limit',type=int,default=8)
    ap.add_argument('--timeout',type=int,default=30)
    ap.add_argument('--case', choices=['both','zero','other','unsplit'],default='both')
    params=ap.parse_args()
    vals=pole.generate(params.limit)
    print("PASS all defining equations through order",params.limit,flush=True)
    vals=[vals[i] for i in range(1,params.limit+1)]
    for i,val in enumerate(vals):
        print('R',i+1,'terms',len(val),'degrees',val.degrees())
    names = ('A0','S0','E0','C','G','h','invh')
    ring=sg.ring(0,names)
    ideal=sg.ideal(vals)
    extra={'zero':'invh*h-1,8*C+4*G-1','other':'invh*h*(8*C+4*G-1)-1','unsplit':'invh*h-1'}
    for name in (['zero','other'] if params.case=='both' else [params.case]):
        body='\n'.join([ring,ideal,'ideal J=I,'+extra[name]+';',
             'option(redSB); ideal basis=std(J);',sg.emit('dim','dim(basis)'),
             sg.emit('size','size(basis)'),sg.emit('basis','basis')])
        res=sg.run(body, timeout=params.timeout)
        print(name,res.summary(),flush=True)
        if not res.ok:
            print(res.output[-400:],res.errors[-400:])
            sys.exit(3)
        print("dim",res.value('dim'),"size",res.value('size'))
        print('basis',res.value('basis')[:500],flush=True)
        if params.limit >= 8:
            if (str(res.value('dim')).strip(), str(res.value('size')).strip(),
                    str(res.value('basis')).strip()) != ('-1', '1', '1'):
                raise ArithmeticError("expected the unit ideal for " + name)
    print("Done.")


if __name__=='__main__':
    try:
        main()
    except Exception as exc:
        import traceback
        traceback.print_exc()
        print('INCOMPLETE:',exc,file=sys.stderr)
        sys.exit(3)
