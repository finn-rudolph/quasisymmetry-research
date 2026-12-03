"""Direct dual-number recomputation of the fixed-profile witnesses, without the sampler."""
from proj6_modular import PROFILE
from proj6_point import verify

WITNESSES = [
    (13,[3,10,12,8,5,3,7],[7,4,5,12,1,11]),
    (17,[3,1,11,9,0,3,6],[15,0,8,12,5,6]),
    (13,[3,12,6,5,8,4,9],[4,7,6,3,11,12]),
    (17,[10,14,4,10,13,4,10],[9,12,3,8,11,0]),
]

if __name__=='__main__':
    for prime,chart,upper in WITNESSES:
        verify(prime,PROFILE,chart,upper)
