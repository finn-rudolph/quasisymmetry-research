"""Check for exponent carries in the two band runs, including the shared producer.
swarm/sw run X250 swarm/X250/review/band_digits.py
"""
import sys
sys.path.insert(0,'swarm/X250')
import band

def bound(p):
    return max((sum(m.to_bytes(64,'little')) for m in p),default=0)

mul=band.mul
def guarded(p,q):
    global count,peak
    total=bound(p)+bound(q)
    assert total<256
    count+=1
    peak=max(total,peak)
    return mul(p,q)

if __name__=='__main__':
    band.mul=band.b.pmul=guarded
    for band.width in (6,4):
        count=peak=0
        band.run()
        print('checked scalar products',count,'peak bound on total exponent',peak)
