"""IER rock v0.1: dimensionless, finite, cohesive triangular lattice.
No experiential attribution. Python standard library only.
"""
from dataclasses import dataclass
from math import hypot, exp, sqrt
from collections import Counter
import argparse, csv

@dataclass(frozen=True)
class Bond:
    i: int
    j: int
    length: float
    stiffness: float
    limit: float

@dataclass(frozen=True)
class Model:
    reference: tuple
    bonds: tuple
    columns: tuple
    mass: float = 1.0
    damping: float = 0.12
    dt: float = 0.02
    @property
    def n(self): return len(self.reference)

@dataclass(frozen=True)
class State:
    x: tuple
    v: tuple
    intact: tuple
    tick: int = 0
    work: float = 0.
    damp: float = 0.
    fracture: float = 0.

def lattice(nx=5, ny=4, weak=False, damping=.12, dt=.02):
    if min(nx, ny)<2 or dt<=0 or damping<0:
        raise ValueError("Need >=2 rows/columns, positive dt, nonnegative damping")
    ref=tuple((c+.5*(r%2), r*sqrt(3)/2) for r in range(ny) for c in range(nx))
    columns=tuple(c for r in range(ny) for c in range(nx))
    bonds=[]
    for i,p in enumerate(ref):
        for j in range(i+1,len(ref)):
            q=ref[j]; length=hypot(q[0]-p[0],q[1]-p[1])
            if abs(length-1)<1e-9:
                # A finite weak seam in the interior, not a pre-existing cut.
                seam=(columns[i]==nx//2-1 and columns[j]==nx//2 and
                      abs((p[1]+q[1])/2-(ny-1)*sqrt(3)/4)<.9)
                bonds.append(Bond(i,j,length,1.,.045 if weak and seam else .13))
    return Model(ref,tuple(bonds),columns,damping=damping,dt=dt)

def initial(m, strain=0., kick=0., kick_side='left', cut=False):
    cx=sum(p[0] for p in m.reference)/m.n
    maxcol=max(m.columns); mid=(maxcol+1)//2
    x=tuple((cx+(1+strain)*(p[0]-cx),p[1]) for p in m.reference)
    v=tuple((kick if c==(0 if kick_side=='left' else maxcol) else 0.,0.) for c in m.columns)
    intact=tuple(not(cut and (m.columns[b.i]<mid) != (m.columns[b.j]<mid)) for b in m.bonds)
    return State(x,v,intact)

def geometry(m,x):
    out=[]
    for b in m.bonds:
        dx=x[b.j][0]-x[b.i][0]; dy=x[b.j][1]-x[b.i][1]
        L=hypot(dx,dy)
        if L<1e-12: raise ValueError("Coincident endpoints; model outside valid domain")
        out.append((dx/L,dy/L,L-b.length))
    return out

def forces(m,x,intact,external=None):
    f=[list(p) for p in (external or [(0.,0.)]*m.n)]
    for b,active,(ux,uy,e) in zip(m.bonds,intact,geometry(m,x)):
        if active:
            fx=b.stiffness*e*ux; fy=b.stiffness*e*uy
            f[b.i][0]+=fx; f[b.i][1]+=fy
            f[b.j][0]-=fx; f[b.j][1]-=fy
    return tuple(map(tuple,f))

def kinetic(m,v): return .5*m.mass*sum(a*a+b*b for a,b in v)
def elastic(m,x,intact):
    return sum(.5*b.stiffness*g[2]**2 for b,g,on in zip(m.bonds,geometry(m,x),intact) if on)
def energy(m,s): return kinetic(m,s.v)+elastic(m,s.x,s.intact)

def load(m, tick, amplitude=0., until=0.):
    """Balanced outward traction, constant over a single integration step."""
    a=amplitude if tick*m.dt<until else 0.
    return tuple((-a if c==0 else a if c==max(m.columns) else 0.,0.) for c in m.columns)

def step(m,s,external=None,fracture=True):
    """Damping split / velocity Verlet / irreversible tensile bond removal.
    Report breaks at the end tick. Loss = spring energy at removal.
    """
    F=external if external is not None else ((0.,0.),)*m.n
    dt=m.dt; half=dt/(2*m.mass); factor=exp(-m.damping*dt/(2*m.mass))
    v0=tuple((a*factor,b*factor) for a,b in s.v)
    f0=forces(m,s.x,s.intact,F)
    vh=tuple((a+half*c,b+half*d) for (a,b),(c,d) in zip(v0,f0))
    x=tuple((a+dt*c,b+dt*d) for (a,b),(c,d) in zip(s.x,vh))
    g=geometry(m,x); active=list(s.intact); broken=[]; released=0.
    for k,(b,on,(_,_,e)) in enumerate(zip(m.bonds,s.intact,g)):
        if fracture and on and e/b.length>=b.limit:
            active[k]=False; broken.append(k); released+=.5*b.stiffness*e*e
    active=tuple(active)
    f1=forces(m,x,active,F)
    v1=tuple((a+half*c,b+half*d) for (a,b),(c,d) in zip(vh,f1))
    v=tuple((a*factor,b*factor) for a,b in v1)
    work=sum(fx*(a-c)+fy*(b-d) for (fx,fy),(a,b),(c,d) in zip(F,x,s.x))
    damp=kinetic(m,s.v)-kinetic(m,v0)+kinetic(m,v1)-kinetic(m,v)
    return State(x,v,active,s.tick+1,s.work+work,s.damp+damp,s.fracture+released),tuple(broken)

def sign(x,tol=1e-9): return '+' if x>tol else '-' if x< -tol else '0'
def components(m,s):
    parent=list(range(m.n))
    def find(i):
        while parent[i]!=i: i=parent[i]
        return i
    for b,on in zip(m.bonds,s.intact):
        if on: parent[find(b.i)]=find(b.j)
    return len({find(i) for i in range(m.n)})

def metrics(m,s,E0,broken=(),prev=None):
    ke=kinetic(m,s.v); pe=elastic(m,s.x,s.intact)
    strains=[g[2]/b.length for b,g in zip(m.bonds,geometry(m,s.x))]
    margins=[b.limit-e for b,e,on in zip(m.bonds,strains,s.intact) if on]
    maxcol=max(m.columns)
    vrms=lambda sel:sqrt(sum(v[0]**2+v[1]**2 for v,c in zip(s.v,m.columns) if sel(c))/sum(sel(c) for c in m.columns))
    sig='—' if prev is None else ''.join(sign(a-b) for a,b in zip((ke,pe,min(margins,default=0),sum(s.intact)),prev))
    return dict(tick=s.tick,t=s.tick*m.dt,kinetic=ke,elastic=pe,work=s.work,damping=s.damp,
                fracture=s.fracture,residual=ke+pe+s.damp+s.fracture-E0-s.work,
                min_margin=min(margins,default=None),intact=sum(s.intact),components=components(m,s),
                left_v=vrms(lambda c:c==0),right_v=vrms(lambda c:c==maxcol),
                broken=list(broken),signature=sig, strains=strains)

SCENARIOS={
 'rest':dict(),
 'isolated':dict(strain=.035),
 'pulse_elastic':dict(amplitude=.12,until=7.,weak=True,fracture=False),
 'pulse_brittle':dict(amplitude=.12,until=7.,weak=True),
 'kick_full':dict(kick=.15,fracture=False,damping=0.),
 'kick_cut':dict(kick=.15,cut=True,fracture=False,damping=0.),
 'kick_reverse':dict(kick=.15,kick_side='right',fracture=False,damping=0.),
 'kick_reverse_cut':dict(kick=.15,kick_side='right',cut=True,fracture=False,damping=0.),
}
def simulate(name, duration=20., dt=.02, stride=1):
    if duration<0 or stride<1: raise ValueError("Invalid duration/stride")
    cfg=SCENARIOS[name]
    m=lattice(weak=cfg.get('weak',False),damping=cfg.get('damping',.12),dt=dt)
    s=initial(m,**{k:v for k,v in cfg.items() if k in ('strain','kick','kick_side','cut')})
    E0=energy(m,s); rows=[]; states=[]; breaks=(); prev=None; pending=[]
    for i in range(round(duration/dt)+1):
        row=metrics(m,s,E0,breaks,prev)
        prev=(row['kinetic'],row['elastic'],row['min_margin'] or 0.,row['intact'])
        pending.extend(breaks)
        if i%stride==0 or i==round(duration/dt) or breaks:
            row['broken']=pending[:]; pending.clear()
            rows.append(row); states.append(s)
        if i<round(duration/dt):
            s,breaks=step(m,s,load(m,s.tick,cfg.get('amplitude',0.),cfg.get('until',0.)),cfg.get('fracture',True))
    return m,states,rows

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--scenario',choices=SCENARIOS,default='pulse_brittle')
    p.add_argument('--duration',type=float,default=20.)
    p.add_argument('--dt',type=float,default=.02)
    p.add_argument('--csv')
    a=p.parse_args()
    m,states,rows=simulate(a.scenario,a.duration,a.dt)
    print(a.scenario, 'nodes',m.n,'bonds',len(m.bonds),'final intact',rows[-1]['intact'])
    print('Break events:',[(r['tick'],r['broken']) for r in rows if r['broken']])
    print('Max absolute energy-ledger residual:',max(abs(r['residual']) for r in rows))
    print('Observed directional signatures:',dict(Counter(r['signature'] for r in rows)))
    if a.csv:
        with open(a.csv,'w',newline='') as f:
            w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
if __name__=='__main__': main()
