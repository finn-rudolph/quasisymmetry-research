"""Combined exact verifier for Theorem K."""
from pole7 import build
import lin_kill
import lin_mix
def main():
    a,F=build(True)
    F["C42"]=F.pop("A")
    F["C43"]=F.pop("N")
    F["Q4"]=F.pop("B")
    src=(a,F)
    lin_kill.test(src)
    lin_mix.test(src,4)
    print("EXACT_MIXED_AND_LINEAR_SPIN_CHECK_PASS",flush=True)
if __name__=='__main__':main()
