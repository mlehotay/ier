#!/usr/bin/env python3
"""Render standalone browser companion and static SVGs from exact WS3 results."""
from pathlib import Path
import json,csv,html
ARCHIVES=Path(__file__).resolve().parents[1]
ROOT=ARCHIVES/'data'/'inherited'
FIG=ARCHIVES/'figures'/'inherited';FIG.mkdir(parents=True,exist_ok=True)
def read(name):
    with (ROOT/name).open() as f:return list(csv.DictReader(f))
D=json.loads((ROOT/'browser-data.json').read_text());S=json.loads((ROOT/'summary.json').read_text())
INK='#182b3a'; TEAL='#087e80'; ORANGE='#b45e1c'; BLUE='#647f99'; PALE='#e8eef2'; GREY='#627587'
def esc(x):return html.escape(str(x))
def text(x,y,t,size=13,fill=INK,anchor='start',bold=False):return f'<text x="{x}" y="{y}" font-family="Arial,sans-serif" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{700 if bold else 400}">{esc(t)}</text>'
def line(x1,y1,x2,y2,color=GREY,width=1,extra=''):return f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{color}" stroke-width="{width}" fill="none" {extra}/>'
def rect(x,y,w,h,color,stroke='none',rx=0):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{color}" stroke="{stroke}"/>'
def svg(name,w,h,body):
    (FIG/name).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img"><title>{esc(name[:-4].replace("-"," "))}</title><rect width="100%" height="100%" fill="white"/>{"".join(body)}</svg>\n')
# Native full-state histories: material layer and contact event timing.
w,h=920,420; x0,x1=72,890; y0=80; step=30
b=[text(22,30,'Native continuation and inherited material state',21,bold=True),text(22,51,'Same initial configuration · 512 updates · dt = 1/4 model-time unit',12,GREY)]
X=lambda t:x0+(x1-x0)*t/512
for k in range(8):
    y=y0+step*(7-k);b+=[line(x0,y,x1,y,PALE),text(x0-12,y+4,k,11,GREY,'end')]
b+=[text(22,74,'k = 64w',12,GREY),text(22,328,'Switch events',12,INK,bold=True)]
for mode,color in [('frozen',BLUE),('active',ORANGE)]:
    states=D['runs'][mode]['states']; ks=[round(s[4]*64) for s in states];pts=[f'M{X(0)} {y0+step*(7-ks[0])}']
    for i in range(1,len(ks)):
        if ks[i]!=ks[i-1]:pts.append(f'H{X(i)} V{y0+step*(7-ks[i])}')
    pts.append(f'H{X(512)}');b.append(f'<path d="{" ".join(pts)}" stroke="{color}" stroke-width="3" fill="none"/>')
    yy=350 if mode=='frozen' else 378
    b+=[text(x0-10,yy+4,mode,11,color,'end',True),line(x0,yy,x1,yy,PALE)]
    for event in D['runs'][mode]['events']:
        x=X(event['tick']);c=color if event['contact']==0 else TEAL
        b+=[line(x,yy-8,x,yy+8,c,2),f'<circle cx="{x}" cy="{yy}" r="3" fill="{c}"><title>tick {event["tick"]}, q={event["contact"]}</title></circle>']
for t in range(0,513,64):b+=[text(X(t),407,t,11,GREY,'middle')]
b+=[text(890,30,'Orange: active wear   Blue: frozen',12,ORANGE,'end'),text(890,51,'Event marks: opening = mode color; closing = teal',11,GREY,'end')]
svg('native-wear-history.svg',w,h,b)
# All-lattice breakpoints. Tail represented by a finite display interval.
blocks=[r for r in S['checks']['breakpoint_blocks'] if r[0]=='active']
w,h=900,430;x0,x1=65,870;y0,y1=70,335; X=lambda k:x0+(x1-x0)*k/136;Y=lambda n:y1-(y1-y0)*n/350
b=[text(20,28,'Exact directional availability over the recession lattice',20,bold=True),text(20,49,'Nominal configurations, not the native reachable set. Tail k ≥ 128 is constant.',12,GREY)]
for n in range(0,351,50):b+=[line(x0,Y(n),x1,Y(n),PALE),text(x0-8,Y(n)+4,n,11,GREY,'end')]
for k in [0,8,32,64,96,128]:b+=[line(X(k),y0,X(k),y1,PALE),text(X(k),y1+18,k,11,GREY,'middle')]
for col,color,label in [(3,BLUE,'Signatures'),(4,TEAL,'Adjacency pairs'),(5,ORANGE,'Cross-layer pairs (active only)')]:
    p=[]
    for i,row in enumerate(blocks):
        k=row[1];end=136 if row[2] is None else row[2]+1;n=row[col]
        p.append(('M' if i==0 else 'V')+ (f'{X(k)} {Y(n)}' if i==0 else str(Y(n))));p.append(f'H{X(end)}')
    b.append(f'<path d="{" ".join(p)}" fill="none" stroke="{color}" stroke-width="3"/>')
for i,(label,color) in enumerate([('Signatures',BLUE),('Adjacency pairs',TEAL),('Cross-layer pairs',ORANGE)]):b+=[rect(95+i*225,382,18,5,color),text(119+i*225,389,label,12,GREY)]
b+=[text(870,371,'k (w = k/64)',12,GREY,'end'),text(X(64)+6,92,'w = 1',12,ORANGE),text(X(128)-5,112,'w = 2',12,ORANGE,'end')]
svg('all-lattice-availability.svg',w,h,b)
# Layer graph summary over k=0..7, with outgoing layer-8 continuation noted.
w,h=850,400;b=[text(24,30,'Wear-indexed directional graph · first eight source layers',20,bold=True),text(24,50,'Each box aggregates 73 feasible outgoing signatures; counts are adjacency pairs, not node outdegrees.',12,GREY),'<defs><marker id="arr" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8Z" fill="#b45e1c"/></marker></defs>']
for i in range(8):
    x=55+(i%4)*198;y=78+(i//4)*155
    b += [rect(x,y,145,90,'#f4f8fa',BLUE,8),text(x+72.5,y+20,f'k = {i}',14,INK,'middle',True),text(x+72.5,y+40,'73 signatures',12,INK,'middle'),text(x+72.5,y+59,'230 within-layer',11,TEAL,'middle'),text(x+72.5,y+75,'109 to next layer',11,ORANGE,'middle')]
    if i%4!=3:b += [line(x+145,y+45,x+194,y+45,ORANGE,2,'marker-end="url(#arr)"')]
    elif i==3:b += [f'<path d="M{ x+145 } {y+45} H{w-12} V{y+120} H25 V{y+200} H52" fill="none" stroke="{ORANGE}" stroke-width="2" marker-end="url(#arr)"/>']
    else:b += [line(x+145,y+45,w-10,y+45,ORANGE,2,'marker-end="url(#arr)"'),text(w-12,y+66,'k=8',10,ORANGE,'end')]
b += [text(24,370,'Frozen-wear control: 339 within-layer pairs at each displayed k; no cross-layer transition.',12,BLUE),text(24,389,'Layer 8 and beyond are not omitted from the interval CSVs; the display ends at k=7.',11,GREY)]
svg('wear-layer-graph.svg',w,h,b)
# Compact exact compression counterexample.
b=[text(22,29,'An apparent path that cannot occur',20,bold=True),text(22,49,'Frozen w = 0 · outgoing directional signatures',12,GREY)]
for x,label,sub in [(25,'+++-0','opening: q=1→0'),(300,'-++00','q=0 OR q=1'),(575,'+++00','heating')]:
    b += [rect(x,80,200,74,'#f4f8fa',BLUE,8),text(x+100,107,label,18,INK,'middle',True),text(x+100,131,sub,12,GREY,'middle')]
b += [line(225,117,300,117,TEAL,2),line(500,117,575,117,TEAL,2),text(263,102,'q=0',12,TEAL,'middle'),text(537,102,'q=1',12,TEAL,'middle'),text(400,190,'The first edge delivers q=0; the second requires q=1.',14,ORANGE,'middle',True),text(400,212,'Both edge witnesses exist, but no shared middle configuration can join them.',12,GREY,'middle')]
svg('compression-counterexample.svg',800,240,b)
# Browser receives only interval bounds and compact native displays; full fractions stay in CSVs.
intervals={}
for mode in ('frozen','active'):
    nodes=read(mode+'-node-intervals.csv');edges=read(mode+'-edge-intervals.csv')
    parse=lambda r:[int(r['k_min']),int(r['k_max_inclusive_blank_unbounded']) if r['k_max_inclusive_blank_unbounded'] else None]
    intervals[mode]={'nodes':[[r['signature'],*parse(r)] for r in nodes],'edges':[[r['source'],r['target'],int(r['layer_increment']),*parse(r)] for r in edges]}
data=json.dumps({'intervals':intervals,'runs':D['runs'],'conditional':D['conditional']},separators=(',',':'))
html_path=ARCHIVES/'explorers'/'choice-history.html';html_path.parent.mkdir(exist_ok=True)
html_path.write_text((ARCHIVES/'templates'/'history.html').read_text().replace('/*__EXACT_RESULTS__*/',data))
print('Rendered SVGs and',html_path)
