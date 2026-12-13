from fractions import Fraction as Q
from pathlib import Path
import csv,json,subprocess
from thermostat_regulator_v3 import State,step,fluxes,guard_coordinate,regulator,sign,self_test
ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/'data'/'regulator'; DATA.mkdir(parents=True,exist_ok=True)
FIG=ROOT/'figures'/'regulator'; FIG.mkdir(parents=True,exist_ok=True)
EXPLORERS=ROOT/'explorers'/'regulator'
N=['P','H','B','D','O','C']
def mm(a,b): return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
def mv(a,b): return [sum(x*y for x,y in zip(row,b)) for row in a]
L=[[0,0,0,2,0],[1,-1,0,0,0],[0,Q(1,4),-Q(1,4),0,0],[0,Q(1,2),0,0,0],[0,Q(1,4),Q(3,4),0,1],[0,-Q(1,4),-Q(3,4),0,-1]]
A=[[Q(3,4),Q(1,4),0],[Q(1,16),Q(57,64),Q(1,64)],[0,Q(1,4),Q(3,4)]]
def mat(e): return [[Q(1,4),-Q(1,4),0,0,0,0],[0,Q(1,16),-Q(1,16),-Q(1,16),0,0],[0,0,1,0,0,0],[0,0,0,0,-1,1],[0,0,0,0,e,0]]
def vec(s): return [s.h,s.r,s.b,s.q,s.w]
def g(s): return [*fluxes(s),guard_coordinate(s)-2,1-guard_coordinate(s)]
def writecsv(name,rows):
 with (DATA/name).open('w',newline='') as f:
  wr=csv.DictWriter(f,fieldnames=list(rows[0]));wr.writeheader();wr.writerows(rows)
def graph(name,dot):
 p=FIG/f'{name}.dot';p.write_text(dot);subprocess.run(['dot','-Tsvg',str(p),'-o',str(p.with_suffix('.svg'))],check=True)
 def_noop=0

def main():
 self_test(); summary={}; js={}; impulses=[]; v=[Q(1,2),Q(0),Q(0)]
 for i in range(12):
  impulses.append(dict(update=i+1,h=str(v[0]),r=str(v[1]),b=str(v[2]),guard=str(v[1]/4+3*v[2]/4)));v=mv(A,v)
 writecsv('impulse.csv',impulses)
 for mode,e in [('frozen',Q(0)),('wear',Q(1,64))]:
  M=mat(e);K=mm(L,M);s=State();rows=[];events=[]; signatures=[]
  for i in range(512):
   t=step(s,e);a=[*fluxes(s),int(regulator(s)=='open'),int(regulator(s)=='close')];dx=[b-a for a,b in zip(vec(s),vec(t))];dg=[b-a for a,b in zip(g(s),g(t))];assert mv(M,a)==dx;assert mv(K,a)==dg
   sig=''.join(map(sign,dx));signatures.append(sig);con=[K[4][j]*a[j] for j in range(6)]; assert sum(con)==guard_coordinate(t)-guard_coordinate(s)
   row=dict(tick=i,h=float(s.h),r=float(s.r),b=float(s.b),q=s.q,w=float(s.w),z=float(guard_coordinate(s)),action=regulator(s),signature=sig,delta_z=float(sum(con)),**{f'con_{n}':float(c) for n,c in zip(N,con)})
   rows.append(row)
   if row['action']!='persist':events.append(dict(update=i+1,**{k:v for k,v in row.items() if k!='tick'}))
   s=t
  writecsv(f'trajectory-{mode}.csv',rows);writecsv(f'events-{mode}.csv',events)
  writecsv(f'influence-{mode}.csv',[dict(target=n,**dict(zip(N,map(str,row)))) for n,row in zip(N,K)])
  summary[mode]=dict(edges=sum(v!=0 for row in K for v in row),signatures=sorted(set(signatures)),adjacencies=len(set(zip(signatures,signatures[1:]))),events=[(r['update'],r['action']) for r in events],first_open=events[0],final_wear=str(s.w))
  js[mode]=dict(K=[[float(v) for v in row] for row in K],labels=[[str(v) for v in row] for row in K],trajectory=rows,events=events)
  edges='\n'.join(f'{N[j]} -> {N[i]} [label="{v}", color="{ "#187c68" if v>0 else "#a84735"}", style={"solid" if v>0 else "dashed"}];' for i,row in enumerate(K) for j,v in enumerate(row) if v)
  graph('influence-'+mode,'digraph G { graph [bgcolor="white",pad=.25,label="'+mode+' wear | signed process-condition influences",labelloc=t,fontsize=18]; node [shape=box,style="rounded,filled",fillcolor="#eef3f7",fontname="Helvetica"]; edge [fontname="Helvetica",fontsize=10]; P [label="P | supply"]; H [label="H | heater-room"]; B [label="B | room-sensor"]; D [label="D | dissipation"]; O [label="O | opening margin"]; C [label="C | closing margin"]; '+edges+'}')
 (DATA/'summary.json').write_text(json.dumps(summary,indent=2));(EXPLORERS/'trajectory-data.js').write_text('window.RESEARCH_DATA = '+json.dumps(js,separators=(',',':'))+';\n')
 print(json.dumps(summary,indent=2))
if __name__=='__main__':main()
