from pathlib import Path
from collections import Counter
from dataclasses import replace
from fractions import Fraction as F
import sys, subprocess, csv
ARCHIVES=Path(__file__).resolve().parents[1]
root=ARCHIVES/'data'/'choice'; root.mkdir(parents=True,exist_ok=True)
FIG=ARCHIVES/'figures'/'choice'; FIG.mkdir(parents=True,exist_ok=True)
sys.path.insert(0,str(ARCHIVES))
from v2 import Parameters, State, run, step
p=replace(Parameters(),recession_per_opening=F(1,64))
states=run(State(),p,512)
def sig(a,b):
    return ''.join('+' if y>x else '-' if y<x else '0' for x,y in zip(vars(a).values(),vars(b).values()))
s=[sig(a,b) for a,b in zip(states,states[1:])]
counts=Counter(s); edges=Counter(zip(s,s[1:]))
labels={'+-000':'Initial transient','++-00':'Room recovery','+++00':'Heating','+++-+':'Contact opens','-++00':'Heater cools','--+00':'Room cools','---00':'Cooling','---+0':'Contact closes','+--00':'Heater warms'}
colors={'+++-+':'#e9d5ff','---+0':'#ccfbf1'}
def render(name,lines,engine='dot'):
    path=FIG/f'{name}.dot';path.write_text('\n'.join(lines));subprocess.run([engine,'-Tsvg',str(path),'-o',str(path.with_suffix('.svg'))],check=True)
lines=['digraph G {','graph [bgcolor="white", labelloc=t, label="Observed directional regime adjacency | 512 updates", fontname="Arial", rankdir=LR];','node [shape=box, style="rounded,filled", fillcolor="#f1f5f9", fontname="Arial", color="#64748b"];','edge [fontname="Arial", color="#64748b"];']
for k,v in counts.items():lines.append(f'"{k}" [label="{labels[k]}\\n{k}\\n{v} updates", fillcolor="{colors.get(k,"#f1f5f9")}"];')
for (a,b),n in edges.items():lines.append(f'"{a}" -> "{b}" [label="{n}"];')
render('choice-directional-regimes',lines+['}'])
# Exact nodes, abbreviated values only for display. Full rational states in CSV.
lines=['digraph G {','graph [rankdir=LR, bgcolor="white", labelloc=t, label="Native configuration graph | first 5 updates", fontname="Arial"];','node [shape=box, style="rounded,filled", fillcolor="#f1f5f9", fontname="Arial"];']
for i,a in enumerate(states[:6]):
    val=', '.join(str(v) for v in vars(a).values()); lines.append(f'n{i} [label="s{i}\\n({val})"'+(', fillcolor="#ccfbf1"' if i==0 else '')+'];')
for i in range(5):lines.append(f'n{i} -> n{i+1};')
render('choice-configurations',lines+['}'])
# One-tick physically typed supply variation, contact gates power in every case.
lines=['digraph G {','graph [rankdir=LR, bgcolor="white", labelloc=t, label="Conditional continuation | one update", fontname="Arial"];','node [shape=box, style="rounded,filled", fillcolor="#f1f5f9", fontname="Arial"];','a [label="Current s0\\n(1, 1, 1, 1, 0)", fillcolor="#ccfbf1"];']
for i,P in enumerate([F(7,4),F(2),F(9,4)]):
    z=step(State(),replace(p,power=P));v=', '.join(str(v) for v in vars(z).values());lines.append(f'b{i} [label="({v})"];');lines.append(f'a -> b{i} [label="P = {P}"];')
render('choice-conditional',lines+['}'])
with (root/'choice-states.csv').open('w') as f:
    wr=csv.writer(f);wr.writerow(['tick','h','r','b','q','w','outgoing_signature']);wr.writerows([i,*map(str,vars(a).values()),s[i] if i<len(s) else ''] for i,a in enumerate(states))
with (root/'choice-regime-edges.csv').open('w') as f:
    wr=csv.writer(f);wr.writerow(['source','target','count']);wr.writerows((a,b,n) for (a,b),n in edges.items())
assert sum(counts.values())==512 and sum(edges.values())==511 and len(counts)==9
