from vbound import source,check
from vtie import check as tie
if __name__=='__main__':
    r,F=source()
    check(r,F)
    tie(r,F)
