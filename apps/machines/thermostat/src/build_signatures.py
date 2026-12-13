from pathlib import Path
from fractions import Fraction as Q
from collections import Counter, defaultdict
import csv,json,html
from thermostat_regulator_v3 import State,step,reference,fluxes,guard_coordinate,regulator,self_test,sign
ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/'data'/'signatures'; DATA.mkdir(parents=True,exist_ok=True)
FIG=ROOT/'figures'/'signatures'; FIG.mkdir(parents=True,exist_ok=True)
EXPLORERS=ROOT/'explorers'/'signatures'
keys='hrbqw'; labels=['P','H','B','D','open margin','close margin']
def vec(s): return tuple(Q(getattr(s,k)) for k in keys)
def g(s): return (*fluxes(s),guard_coordinate(s)-2,1-guard_coordinate(s))
def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def sig(a): return ''.join(map(sign,a))
def mv(M,v): return tuple(sum(a*b for a,b in zip(row,v)) for row in M)
L=((0,0,0,2,0),(1,-1,0,0,0),(0,Q(1,4),-Q(1,4),0,0),(0,Q(1,2),0,0,0),(0,Q(1,4),Q(3,4),0,1),(0,-Q(1,4),-Q(3,4),0,-1))
def effects(e): return ((Q(1,4),-Q(1,4),0,0,0,0),(0,Q(1,16),-Q(1,16),-Q(1,16),0,0),(0,0,1,0,0,0),(0,0,0,0,-1,1),(0,0,0,0,e,0))
def row(s,e,i):
 t=step(s,e); d=sub(vec(t),vec(s)); dg=sub(g(t),g(s)); a=(*fluxes(s),int(regulator(s)=='open'),int(regulator(s)=='close'))
 assert t==reference(s,e) and d==mv(effects(e),a) and dg==mv(L,d)
 # invertible coordinates (h-2r,r,b,q,w); inverse h=(h-2r)+2r
 alt=(d[0]-2*d[1],*d[1:]); assert alt[0]+2*alt[1]==d[0]
 return dict(tick=i,x=vec(s),next=vec(t),dx=d,a=a,g=g(s),dg=dg,physical=sig(d),regulatory=sig(dg),process=sig(a),alternative=sig(alt),contact=s.q,next_contact=t.q,actuator=regulator(s))
def writecsv(path,rows):
 with path.open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def encode(v):
 if isinstance(v,Q): return float(v)
 if isinstance(v,tuple):return list(v)
 raise TypeError(type(v))
def witness(rows,key,target):
 groups=defaultdict(dict)
 for r in rows: groups[r[key]].setdefault(r[target],r['tick'])
 return [{"label":k,"outcomes":v} for k,v in sorted(groups.items(),key=lambda kv: str(kv[0])) if len(v)>1]
def main():
 self_test(); modes={}; summaries={}
 for mode,e in [('frozen',Q(0)),('active',Q(1,64))]:
  s=State(); rows=[]
  for i in range(512): rows.append(row(s,e,i));s=step(s,e)
  modes[mode]=rows
  p=Counter(r['physical'] for r in rows); rg=Counter(r['regulatory'] for r in rows); joint=Counter((r['physical'],r['regulatory']) for r in rows)
  collisions=witness(rows,'physical','regulatory'); contact=witness(rows,'contact','next_contact'); alt=witness(rows,'physical','alternative')
  adj=Counter((a['physical'],b['physical']) for a,b in zip(rows,rows[1:])); jadj=Counter(((a['physical'],a['regulatory']),(b['physical'],b['regulatory'])) for a,b in zip(rows,rows[1:]));
  summaries[mode]=dict(physical=len(p),regulatory=len(rg),joint=len(joint),physical_adjacency=len(adj),joint_adjacency=len(jadj),collisions=collisions,contact_collisions=contact,coordinate_collisions=alt,coordinate_changed=sum(r['physical']!=r['alternative'] for r in rows),counts=dict(p),reg_counts=dict(rg),joint_counts=[dict(physical=k[0],regulatory=k[1],count=v) for k,v in sorted(joint.items())])
  flat=[]
  for r in rows:
   f={k:v for k,v in r.items() if not isinstance(v,tuple)}
   for k,v in r.items():
    if isinstance(v,tuple): f.update({f'{k}_{i}':str(a) for i,a in enumerate(v)})
   flat.append(f)
  writecsv(DATA/f'{mode}-occurrences.csv',flat)
  writecsv(DATA/f'{mode}-signature-pairs.csv',summaries[mode]['joint_counts'])
  writecsv(DATA/f'{mode}-adjacency.csv',[dict(source=a,target=b,count=c) for (a,b),c in sorted(adj.items())])
  # event intervals from state just after previous event, or initial, through next event
  start=0; events=[]
  for r in rows:
   if r['actuator']!='persist':
    end=r['tick']; d=sub(r['next'],rows[start]['x']); events.append(dict(start=start,end=end+1,event=r['actuator'],signature=sig(d),step_signatures=len(set(z['physical'] for z in rows[start:end+1])),delta=';'.join(map(str,d))));start=end+1
  writecsv(DATA/f'{mode}-event-windows.csv',events)
  summaries[mode]['events']=[{k:v for k,v in ev.items() if k!='delta'} for ev in events]
 # exact fixed-state probes from conversation
 probes=[row(State(Q(1),Q(1),Q(1,2),1,Q(0)),Q(1,64),-1),row(State(Q(1),Q(1),Q(1),1,Q(0)),Q(1,64),-1),row(State(Q(4),Q(2),Q(2),1,Q(0)),Q(1,64),-1)]
 assert probes[1]['next_contact']==1 and probes[2]['next_contact']==0
 assert probes[0]['physical']=='+-+00' and probes[0]['regulatory']=='0+--+-'
 (DATA/'summary.json').write_text(json.dumps(summaries,indent=2))
 (EXPLORERS/'data.js').write_text('const DATA='+json.dumps(dict(modes=modes,summary=summaries,probes=probes),default=encode,separators=(',',':'))+';\n')
 # SVGs: exact counts and diagram with source witness
 def svg(name,w,h,body): (FIG/name).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><rect width="100%" height="100%" fill="#fff"/>{body}</svg>')
 def tx(x,y,t,size=14,fill='#203047',weight='normal'): return f'<text x="{x}" y="{y}" font-family="DejaVu Sans, sans-serif" font-size="{size}" fill="{fill}" font-weight="{weight}">{html.escape(str(t))}</text>'
 body=tx(24,32,'Same occurrence · multiple descriptions',23,weight='bold')+tx(24,60,'Source tick 25 → 26 · active wear · one native edge',14)
 r=modes['active'][25]
 for i,(name,value) in enumerate([('Physical signs',r['physical']),('Process signs',r['process']),('Regulatory signs',r['regulatory']),('Reparameterized signs',r['alternative']),('Contact projection',f"{r['contact']} → {r['next_contact']}")]):
  y=85+i*56;body+=f'<rect x="24" y="{y}" width="652" height="45" rx="5" fill="#edf3f6"/>'+tx(40,y+28,name,15)+tx(300,y+28,value,19,'#087f82','bold')
 svg('one-occurrence.svg',700,385,body)
 for mode,sm in summaries.items():
  ps=sorted(sm['counts']); rs=sorted(sm['reg_counts']); cell=70; w=180+cell*len(rs); h=120+38*len(ps); body=tx(20,30,f'{mode.title()} wear · joint signature counts',22,weight='bold')+tx(20,54,'Rows: physical signs · columns: regulatory signs',13)
  counts={(r['physical'],r['regulatory']):r['count'] for r in sm['joint_counts']}
  for j,s in enumerate(rs):body+=tx(126+j*cell,90,s,12)
  for i,p in enumerate(ps):
   body+=tx(20,120+i*38,p,16)
   for j,s in enumerate(rs):
    n=counts.get((p,s),0);x=120+j*cell;y=98+i*38; body+=f'<rect x="{x}" y="{y}" width="65" height="33" rx="3" fill="{"#087f82" if n else "#edf3f6"}" fill-opacity="{min(.95,.25+n/90) if n else 1}"/>'+tx(x+17,y+21,n,13,'#142b3a')
  svg(f'{mode}-signature-matrix.svg',w,h,body)
 print(json.dumps(summaries,indent=2));print('PASS: 1024 exact occurrences, incidence and affine regulatory identities; source reference tests; fixed-state probes.')
if __name__=='__main__':main()
