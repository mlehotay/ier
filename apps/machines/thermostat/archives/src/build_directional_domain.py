"""Exact directional-domain enumeration for organization.py; Python stdlib + dot for SVG."""
from fractions import Fraction as F
from itertools import product
from math import gcd,lcm,ceil,floor
from pathlib import Path
from collections import Counter
import csv,json,sys,subprocess,hashlib
ARCHIVES=Path(__file__).resolve().parents[1]
ROOT=ARCHIVES/'data'/'directional'; ROOT.mkdir(parents=True,exist_ok=True)
FIG=ARCHIVES/'figures'/'directional'; FIG.mkdir(parents=True,exist_ok=True)
sys.path.insert(0,str(ARCHIVES))
from v2 import State,Parameters,step,run
from dataclasses import replace
# affine expressions in h,r,b,w,constant. Inequalities e>=0 or e>0.
def e(*a): return tuple(map(F,a))
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def scale(a,k): return tuple(x*k for x in a)
def sub(a,b): return add(a,scale(b,-1))
X=[e(*(int(i==j) for i in range(5))) for j in range(4)]
ZERO=e(0,0,0,0,0)
def const(k): return e(0,0,0,0,k)
def norm(a):
    d=lcm(*(x.denominator for x in a)); v=[int(x*d) for x in a]; g=gcd(*v) or 1
    return tuple(F(x//g) for x in v)
def clean(rows):
    out={}
    for a,s in rows:
        a=norm(a)
        if not any(a[:-1]):
            if a[-1]<0 or (a[-1]==0 and s): return None,(a,s)
            continue
        out[a]=out.get(a,False) or s
    return list(out.items()),None
# eliminate h,r,b in order; last coordinate w has exact lattice constraint.
def solve(rows,wear):
    stages=[]
    for j in range(3):
        rows,bad=clean(rows)
        if bad: return None,f'contradiction at elimination {j}: {bad}'
        stages.append(rows)
        pos=[(a,s) for a,s in rows if a[j]>0]; neg=[(a,s) for a,s in rows if a[j]<0]
        rows=[(a,s) for a,s in rows if not a[j]]
        rows += [(add(scale(a,-b[j]),scale(b,a[j])),s or t) for a,s in pos for b,t in neg]
    rows,bad=clean(rows)
    if bad: return None,f'constant contradiction: {bad}'
    lo=0; hi=None
    for a,s in rows:
        v=-a[-1]/a[3]*64
        if a[3]>0: lo=max(lo,floor(v)+1 if s else ceil(v))
        else:
            k=ceil(v)-1 if s else floor(v); hi=k if hi is None else min(hi,k)
    if not wear: hi=0 if hi is None else min(hi,0)
    if hi is not None and lo>hi: return None,f'wear lattice empty: k >= {lo}, k <= {hi}'
    x=[F(0)]*3+[F(lo,64)]
    for j in reversed(range(3)):
        lower=[]; upper=[]
        for a,s in stages[j]:
            if not a[j]: continue
            v=-(a[-1]+sum(a[i]*x[i] for i in range(j+1,4)))/a[j]
            (lower if a[j]>0 else upper).append((v,s))
        L=max((v for v,s in lower),default=None); U=min((v for v,s in upper),default=None)
        if L is None: x[j]=U-1 if U is not None else F(0)
        elif U is None: x[j]=L+1
        else: x[j]=(L+U)/2
    return x,''
def val(a,x): return sum(v*y for v,y in zip(a[:-1],x))+a[-1]
def signrows(a,s): return [(a,True)] if s=='+' else [(scale(a,-1),True)] if s=='-' else [(a,False),(scale(a,-1),False)]
def delta(x,q):
    h,r,b,w=x
    return [scale(add(sub(r,h),const(2*q)),F(1,4)),scale(add(sub(h,scale(r,F(7,4))),scale(b,F(1,4))),F(1,16)),scale(sub(r,b),F(1,4))]
def cases(sig,wear,x=X):
    for q,qn in product(range(2),repeat=2):
        if sg(qn-q)!=sig[3] or ('+' if wear and q==1 and qn==0 else '0')!=sig[4]: continue
        d=delta(x,q); y=[add(a,b) for a,b in zip(x[:3],d)]+[add(x[3],const(F(1,64) if wear and q==1 and qn==0 else 0))]
        z=add(y[2],x[3]); a=sub(z,const(2)); b=sub(const(1),z)
        # q'=0: upper region or deadband if q=0; equivalently z>1 for q=0.
        if q==0: guard=[(sub(z,const(1)),True)] if qn==0 else [(b,False)]
        else: guard=[(a,False)] if qn==0 else [(scale(a,-1),True)]
        rows=guard+sum([signrows(v,s) for v,s in zip(d,sig[:3])],[])
        yield q,qn,y,rows

def sg(v): return '+' if v>0 else '-' if v<0 else '0'
def sig(a,b): return ''.join(sg(y-x) for x,y in zip((a.heater,a.room,a.sensor,a.contact,a.recession),(b.heater,b.room,b.sensor,b.contact,b.recession)))
def st(x,q): return State(*x[:3],q,x[3])
def fields(s): return [str(v) for v in (s.heater,s.room,s.sensor,s.contact,s.recession)]
def write(name,header,rows):
    with (ROOT/name).open('w',newline='') as f: w=csv.writer(f);w.writerow(header);w.writerows(rows)
SIGS=[''.join(s) for s in product('+-0','+-0','+-0','+-0','0+')]
BASE=[(a,False) for a in X]
summary={}
for wear in (False,True):
    mode='wear-on' if wear else 'wear-off'; p=replace(Parameters(),recession_per_opening=F(1,64) if wear else F(0)); feasible={}; rows=[]; pieces={}
    for s in SIGS:
        reasons=[]; good=[]
        for q,qn,y,c in cases(s,wear):
            x,why=solve(BASE+c,wear)
            if x is None: reasons.append(f'q={q}->{qn}: {why}');continue
            assert all(val(a,x)>0 if strict else val(a,x)>=0 for a,strict in BASE+c)
            a=st(x,q); assert sig(a,step(a,p))==s
            good.append((q,qn,y,c)); feasible.setdefault(s,a)
        pieces[s]=good
        rows.append([s,'feasible' if good else 'excluded',*(fields(feasible[s]) if good else ['']*5),'' if good else '; '.join(reasons) or 'contact/wear update incompatible'])
    write(mode+'-signatures.csv',['signature','status','h','r','b','q','w','exclusion_reason'],rows)
    edges=[]; failures=[]
    for s,t in product(feasible,repeat=2):
        found=None; reasons=[]
        for q,qn,y,c in pieces[s]:
            for tq,tqn,yy,cc in cases(t,wear,y):
                if tq!=qn: continue
                x,why=solve(BASE+c+cc,wear)
                if x is None: reasons.append(f'{q}->{qn}->{tqn}: {why}');continue
                assert all(val(a,x)>0 if strict else val(a,x)>=0 for a,strict in BASE+c+cc)
                a=st(x,q);b=step(a,p);d=step(b,p);assert (sig(a,b),sig(b,d))==(s,t)
                found=fields(a)+fields(b)+fields(d);break
            if found:break
        if found: edges.append([s,t,*found])
        else: failures.append([s,t,'; '.join(reasons) or 'incompatible intermediate contact'])
    write(mode+'-edges.csv',['source','target']+[f'{v}{i}' for i in range(3) for v in 'hrbqw'],edges)
    write(mode+'-excluded-edges.csv',['source','target','reason'],failures)
    states=run(State(),p,512); ss=[sig(a,b) for a,b in zip(states,states[1:])]; counts=Counter(ss); ec=Counter(zip(ss,ss[1:])); assert set(counts)<=set(feasible); assert set(ec)<={(a,b) for a,b,*_ in edges}
    write(mode+'-native.csv',['tick','signature','h','r','b','q','w'],[[i,ss[i],*fields(states[i])] for i in range(512)]+[[512,'',*fields(states[-1])]])
    # disappearance of each sign: first absent tick after presence, until next present; right censor at last observed signature.
    mobility=[]
    for j,v in enumerate('hrbqw'):
        for d in '+-0':
            for i in range(1,len(ss)):
                if ss[i-1][j]==d and ss[i][j]!=d:
                    k=next((k for k in range(i+1,len(ss)) if ss[k][j]==d),None)
                    mobility.append([v,d,i,k if k is not None else '',(k-i) if k is not None else len(ss)-i,'observed' if k is not None else 'right-censored'])
    write(mode+'-mobility.csv',['coordinate','direction','first_absent_tick','return_tick','absent_steps','status'],mobility)
    # Graph adjacency matrix SVG for legibility; observed edges highlighted.
    keys=sorted(feasible); n=len(keys); cell=12; pad=100; size=pad+n*cell+20
    svg=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size+45}" viewBox="0 0 {size} {size+45}"><rect width="100%" height="100%" fill="white"/><g font-family="monospace" font-size="9" fill="#182b3a">',f'<text x="8" y="15" font-size="13">{mode}: exact one-step regime adjacency</text>']
    for i,k in enumerate(keys):
        z=pad+i*cell;svg += [f'<text x="{pad-5}" y="{z+9}" text-anchor="end">{k}</text>',f'<text transform="translate({z+9},{pad-5}) rotate(-90)">{k}</text>']
    for i,a in enumerate(keys):
        for j,b in enumerate(keys):
            color='#087e80' if (a,b) in ec else '#9eb4c7' if (a,b) in {(r[0],r[1]) for r in edges} else '#f0f2f4'
            svg.append(f'<rect x="{pad+j*cell}" y="{pad+i*cell}" width="{cell-1}" height="{cell-1}" fill="{color}"/>')
    svg += [f'<text x="8" y="{size+5}">Rows: source | columns: target</text>',f'<text x="8" y="{size+20}">Teal: native observed | blue: feasible only | pale: excluded</text>','</g></svg>'];(FIG/(mode+'-adjacency.svg')).write_text(''.join(svg))
    summary[mode]={'feasible':len(feasible),'excluded':162-len(feasible),'edges':len(edges),'excluded_edges':len(failures),'observed_signatures':len(counts),'observed_edges':len(ec),'signature_counts':dict(counts),'mobility':{v+d:{'observed':sum(r[0]==v and r[1]==d and r[-1]=='observed' for r in mobility),'censored':sum(r[0]==v and r[1]==d and r[-1]=='right-censored' for r in mobility),'durations':sorted(set(r[4] for r in mobility if r[0]==v and r[1]==d and r[-1]=='observed'))} for v in 'hrbqw' for d in '+-0'}}
    print(mode,summary[mode],flush=True)
summary['model_sha256']=hashlib.sha256((ARCHIVES/'v2.py').read_bytes()).hexdigest(); (ROOT/'summary.json').write_text(json.dumps(summary,indent=2))
