"""Check the two residual guards of the complex zero-quadrupole class."""
from axis_unit import verify
from full_g0 import G0Curve


def check():
    for amplitude,zero_current,label in (
        ("0",False,"A=0"),
        ("A",True,"I2=0 on the irreducible conic"),
    ):
        curve=G0Curve(amplitude,zero_current)
        assert verify(curve.r,curve.run(5),label)
    print("COMPLEX_G0_EXCEPTIONAL_GUARDS_CERTIFIED")


if __name__=="__main__":
    check()
