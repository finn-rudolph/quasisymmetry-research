"""Illustrate sat indexing on the installed workstation Singular."""
from qslib import singular as sg

def main():
    cmd = sg.ring(0, ["x", "y", "z"]) + '''
LIB "elim.lib";
ideal I=x*z,y*z;
ideal J=z;
def whole=sat(I,J);
def selected=whole[1];
def withExp=sat_with_exp(I,J)[1];
'''
    for name in ('whole', 'selected', 'withExp'):
        cmd += sg.emit(name, 'list(typeof('+name+'),'+name+')')
    result = sg.run(cmd, timeout=10)
    print(result.summary())
    if not result.ok:
        print(result.output[-500:])
        raise SystemExit(3)
    print(result.values)
    assert result.value('selected').startswith('poly')
    assert result.value('whole').startswith('ideal')
    assert result.value('withExp').startswith('ideal')

if __name__ == '__main__':
    try:
        main()
    except Exception:
        import traceback
        traceback.print_exc()
        raise SystemExit(3)
