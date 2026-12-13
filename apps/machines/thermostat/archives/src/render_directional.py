from pathlib import Path
import csv,json,zipfile,xml.etree.ElementTree as ET
ARCHIVES=Path(__file__).resolve().parents[1]
p=ARCHIVES/'data'/'directional'
FIG=ARCHIVES/'figures'/'directional'
s=json.loads((p/'summary.json').read_text())
for mode in ['wear-off','wear-on']:
    edges=list(csv.DictReader((p/f'{mode}-edges.csv').open())); nodes=[r['signature'] for r in csv.DictReader((p/f'{mode}-signatures.csv').open()) if r['status']=='feasible']
    with (p/f'{mode}-conditional-mobility.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['source_signature','coordinate','current_sign','possible_next_signs','outgoing_regime_count'])
        for a in nodes:
            targets=[r['target'] for r in edges if r['source']==a]
            for j,v in enumerate('hrbqw'):w.writerow([a,v,a[j],''.join(d for d in '+-0' if any(t[j]==d for t in targets)),len(targets)])
    ET.parse(FIG/f'{mode}-adjacency.svg')
    # export graph source (matrix is the legible SVG view)
    observed=list(csv.DictReader((p/f'{mode}-native.csv').open())); obs={(a['signature'],b['signature']) for a,b in zip(observed,observed[1:]) if b['signature']}
    lines=['digraph G {','  graph [overlap=false];','  node [shape=box,fontsize=10];']
    lines += [f'  "{a}";' for a in nodes]
    lines += [f'  "{r["source"]}" -> "{r["target"]}" [color="'+('#087e80' if (r['source'],r['target']) in obs else '#9eb4c7')+'"];' for r in edges]
    (FIG/f'{mode}-adjacency.dot').write_text('\n'.join(lines+['}'])+'\n')
