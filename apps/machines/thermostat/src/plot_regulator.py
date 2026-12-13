from pathlib import Path
import csv, subprocess
from fractions import Fraction
R=Path(__file__).resolve().parents[1]
def chart(name,title,series,n,maxy,caption):
 W,H=900,360; left,top,pw,ph=70,65,780,230
 s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{title}"><rect width="900" height="360" fill="white"/><g font-family="Arial,sans-serif" fill="#19313c"><text x="25" y="30" font-size="22" font-weight="bold">{title}</text>']
 for i in range(6):
  y=top+ph-i*ph/5;s.append(f'<path d="M{left} {y}H{left+pw}" stroke="#dce5e7"/><text x="{left-10}" y="{y+4}" text-anchor="end" font-size="12">{maxy*i/5:.2g}</text>')
 for j,(label,c,values) in enumerate(series):
  pts=' '.join(f'{left+i*pw/(n-1):.3f},{top+ph-v*ph/maxy:.3f}' for i,v in enumerate(values));s.append(f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="2"/><path d="M{75+j*210} 48h22" stroke="{c}" stroke-width="3"/><text x="{103+j*210}" y="52" font-size="13">{label}</text>')
 s.append(f'<text x="{left}" y="315" font-size="12">0</text><text x="{left+pw}" y="315" text-anchor="end" font-size="12">{n-1}</text><text x="450" y="343" text-anchor="middle" font-size="13">{caption}</text></g></svg>');(R/'figures'/'regulator'/f'{name}.svg').write_text(''.join(s))
rows=list(csv.DictReader((R/'data'/'regulator'/'impulse.csv').open()));chart('impulse','Propagation of one supply difference',[(k,c,[0]+[float(Fraction(r[k])) for r in rows]) for k,c in [('h','#187c68'),('r','#3068aa'),('b','#a84735')]],len(rows)+1,.5,'Update elapsed · conditional pulse, not native choice')
rows=list(csv.DictReader((R/'data'/'regulator'/'trajectory-wear.csv').open()));chart('history','Native thermal history — active wear',[(k,c,[float(r[k]) for r in rows]) for k,c in [('h','#187c68'),('r','#3068aa'),('b','#a84735')]],len(rows),5,'Source tick · exact reference trajectory, displayed rounded')
dot='''digraph G { graph [rankdir=LR,bgcolor=white,pad=.3,label="Physical process dependencies (schematic)",labelloc=t,fontsize=20]; node [fontname="Helvetica",style=filled,fillcolor="#eef3f7"]; edge [fontname="Helvetica",fontsize=10]; h [shape=circle]; r [shape=circle]; b [shape=circle]; q [shape=circle]; w [shape=circle]; P [shape=box,label="P | supply"]; H [shape=box,label="H | heat transfer"]; B [shape=box,label="B | sensor transfer"]; D [shape=box,label="D | dissipation"]; O [shape=box,label="O | open"]; C [shape=box,label="C | close"]; q -> P [style=dashed,label="gate"]; P -> h; h -> H [dir=both]; H -> r [dir=both]; r -> B [dir=both]; B -> b [dir=both]; r -> D; r -> O [style=dashed]; b -> O [style=dashed]; w -> O [style=dashed]; r -> C [style=dashed]; b -> C [style=dashed]; w -> C [style=dashed]; q -> O [style=dashed]; q -> C [style=dashed]; O -> q; C -> q; O -> w [label="erosion"]; }'''
p=R/'figures'/'regulator'/'process-net.dot';p.write_text(dot);subprocess.run(['dot','-Tsvg',str(p),'-o',str(p.with_suffix('.svg'))],check=True)
