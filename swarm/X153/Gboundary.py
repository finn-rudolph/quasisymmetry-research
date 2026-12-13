from iso_end import *
def test():
 for tag in ['x','u']:
    q=Horizon(tag).extend()
    j=q.g['J']
    mp={'x':q.zero,'v':-j,'c':q.zero,'K':q.zero} if tag=='u' else {'u':q.zero,'v':q.zero,'c':q.zero,'K':q.zero}
    for k,h in {**q.F,'R':q.Q}.items():
        if k not in ['a','b','s','y','R']:continue
        f=q.map(h,**mp)
        print(tag,k,len(f),'diff',q.map(h-(q.R if k=='R' else q.field[k]),**mp),f if len(f)<28 else '-',flush=True)
if __name__=='__main__':test()
