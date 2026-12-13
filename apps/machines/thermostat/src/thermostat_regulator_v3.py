"""Proposed regulator view of thermostat v2. Exact rational arithmetic.
No free actuator choice, new physical laws, or experiential attribution.
Run: python thermostat_regulator_v3.py [--wear] [--steps 512] [--csv path]
"""
from dataclasses import dataclass, replace
from fractions import Fraction as Q
import argparse, csv

@dataclass(frozen=True)
class State:
    h: Q = Q(1)
    r: Q = Q(1)
    b: Q = Q(1)
    q: int = 1
    w: Q = Q(0)
    def __post_init__(self):
        if self.q not in (0, 1) or min(self.h,self.r,self.b,self.w)<0:
            raise ValueError('Outside declared nonnegative domain')

def fluxes(s):
    return (2*s.q, s.h-s.r, (s.r-s.b)/4, s.r/2)

def guard_coordinate(s):
    return (3*s.b+s.r)/4+s.w

def regulator(s):
    z=guard_coordinate(s)
    return ('open' if s.q==1 and z>=2 else
            'close' if s.q==0 and z<=1 else 'persist')

def step(s, erosion=Q(0)):
    if erosion<0: raise ValueError('Negative erosion')
    supply, hr, rb, ra=fluxes(s)
    h=s.h+(supply-hr)/4
    r=s.r+(hr-rb-ra)/16
    b=s.b+rb
    action=regulator(s)
    q=0 if action=='open' else 1 if action=='close' else s.q
    w=s.w+erosion*(action=='open')
    return State(h,r,b,q,w)

def sign(x): return '+' if x>0 else '-' if x<0 else '0'
def energy(s): return s.h+4*s.r+s.b/4

def record(s, erosion=Q(0)):
    t=step(s,erosion)
    delta=tuple(getattr(t,k)-getattr(s,k) for k in ('h','r','b','q','w'))
    z=guard_coordinate(s)
    return {'h':s.h,'r':s.r,'b':s.b,'q':s.q,'w':s.w,
            'z':z,'open_margin':z-2,'close_margin':1-z,
            'action':regulator(s),'signature':''.join(map(sign,delta)),
            'delta_z':guard_coordinate(t)-z}

def run(steps=512, erosion=Q(0), initial=State()):
    s=initial; rows=[]
    for i in range(steps):
        rows.append({'tick':i,**record(s,erosion)})
        s=step(s,erosion)
    return s,rows

def reference(s, erosion):
    h=s.h+(2*s.q-s.h+s.r)/4
    r=s.r+(4*s.h+s.b-7*s.r)/64
    b=s.b+(s.r-s.b)/4
    q=0 if b>=2-s.w else 1 if b<=1-s.w else s.q
    return State(h,r,b,q,s.w+erosion*(s.q==1 and q==0))

def self_test():
    for eps in (Q(0),Q(1,64)):
        s=State()
        for _ in range(512):
            t=step(s,eps)
            assert t==reference(s,eps)
            assert energy(t)-energy(s)==(2*s.q-s.r/2)/4
            assert guard_coordinate(t)-guard_coordinate(s)==(4*s.h+41*s.r-47*s.b)/256+(t.w-s.w)
            s=t
        for q in (0,1):
            for z in (Q(1),Q(3,2),Q(2)):
                s=State(z,z,z,q,Q(0))
                assert step(s,eps)==reference(s,eps)
    assert step(State())==State(Q(3,2),Q(31,32),Q(1),1,Q(0))

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--wear',action='store_true'); p.add_argument('--steps',type=int,default=512)
    p.add_argument('--csv'); a=p.parse_args()
    if a.steps<0: p.error('steps must be nonnegative')
    self_test(); eps=Q(1,64) if a.wear else Q(0)
    last,rows=run(a.steps,eps)
    events=[(r['tick']+1,r['action']) for r in rows if r['action']!='persist']
    sig={r['signature'] for r in rows}; adj={(a['signature'],b['signature']) for a,b in zip(rows,rows[1:])}
    print('Self-tests passed (1024 native recurrence comparisons plus threshold probes).')
    print('Events:',events); print('Observed signatures:',len(sig),'adjacencies:',len(adj)); print('Final wear:',last.w)
    if a.csv and rows:
        with open(a.csv,'w',newline='') as f:
            writer=csv.DictWriter(f,fieldnames=list(rows[0])); writer.writeheader(); writer.writerows(rows)
