"""Optional cluster continuation of the fixed normalized a0 dual basis.

Locally invoke only via swarm/sw run X34. Reuses completed modular records;
no claim is accepted until exact rational verification and a second replay.
"""
import argparse,json,subprocess,sys,time
from pathlib import Path
from flint import fmpz

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--primes',type=int,default=30)
    ap.add_argument('--seconds',type=int,default=7000)
    ap.add_argument('--per-prime',type=int,default=240)
    a=ap.parse_args()
    assert 1<=a.primes<=100 and 1<=a.seconds<=10800 and 1<=a.per_prime<=10800
    root=Path('swarm/X34');base=root/'runs/x33_a0_rank.json'
    summary=root/'runs/x33_a0_dual.json';events=[];start=time.monotonic()
    candidate=1000000007
    for iteration in range(a.primes):
        while not fmpz(candidate).is_prime():candidate+=2
        prime=candidate;candidate+=2
        remaining=a.seconds-(time.monotonic()-start)
        if remaining<2:break
        state=json.loads(summary.read_text()) if summary.exists() else {}
        if state.get('verified_characteristic_zero'):break
        if prime in state.get('modular_primes',[]):continue
        cmd=[sys.executable,str(root/'cert_tools/dual_certificate.py'),str(base),
             '--prime',str(prime),'--tag','x33_a0_dual']
        log=root/'runs'/f'x33_a0_dual_cluster_p{prime}.txt'
        began=time.monotonic()
        with log.open('w') as output:
            try:rc=subprocess.run(cmd,stdout=output,stderr=subprocess.STDOUT,
                                  timeout=min(a.per_prime,remaining)).returncode
            except subprocess.TimeoutExpired:rc=124
        event=dict(prime=prime,returncode=rc,seconds=time.monotonic()-began,log=str(log))
        events.append(event)
        (root/'runs/x33_a0_dual_cluster_status.json').write_text(json.dumps(events,indent=2)+'\n')
        print(json.dumps(event),flush=True)
        # Failed prime or an interrupted verification never counts as progress.
        state=json.loads(summary.read_text()) if summary.exists() else {}
        if state.get('verified_characteristic_zero'):break
    state=json.loads(summary.read_text()) if summary.exists() else {}
    if state.get('verified_characteristic_zero'):
        subprocess.run([sys.executable,str(root/'cert_tools/dual_certificate.py'),str(base),
                        '--tag','x33_a0_dual','--verify-only'],check=True)
        print('EXACT_Q_DUAL_CERTIFICATE_REPLAYED',flush=True)
    else:print('INCONCLUSIVE_NO_Q_CERTIFICATE',flush=True)

if __name__=='__main__':main()
