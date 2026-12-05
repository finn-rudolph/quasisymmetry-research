"""Two-prime evidence for the exceptional slopes and generic real-profile chart."""
from contextlib import redirect_stdout
from io import StringIO

from qslib import msolve
from pole_paths import SCRATCH
from pole_system import write as generic
from slope_scalars import write as exceptional


def check():
    for prime in (65521,49157):
        for chart,depth in [("0",5),("+1",6),("-1",6),("generic_real",5)]:
            stem=SCRATCH/f"five_power_{chart}_{prime}"
            path=stem.with_suffix(".ms")
            with redirect_stdout(StringIO()):
                if chart=="generic_real":
                    generic("fullscalar",depth,True,"none",{},path,prime,4)
                else:
                    exceptional(int(chart),depth,False,path,prime,4)
            run=msolve.run_msolve(path,stem.with_suffix(".out"),mode="g2",timeout=75,threads=3,
                                 linalg=44,max_pairs=2000,log_path=stem.with_suffix(".log"))
            if not run.answer.ok:
                print(run.summary(),flush=True)
                raise SystemExit(3)
            assert run.answer.is_unit and len(run.answer.basis)==1
            print(chart,"prime",prime,"depth",depth,"input",run.input_sha256,"basis [1]",flush=True)
    print("EIGHT_MODULAR_UNITS")


if __name__=="__main__":
    check()
