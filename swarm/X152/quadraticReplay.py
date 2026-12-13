"""Check the q2 mixed products in the slot variables before substitutions."""
from quadraticP import build
from recheck import replay

if __name__=='__main__':
    try:
        G=build(11)
        for i in (1,2):
            replay(G,i)
        print('Degree-two mixed products PASS')
    except Exception:
        import traceback;traceback.print_exc()
        raise SystemExit(3)
