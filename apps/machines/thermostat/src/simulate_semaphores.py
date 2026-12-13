#!/usr/bin/env python3
"""Exploratory coupled thermostat recurrence; standard library only."""
import argparse, csv
from pathlib import Path

def run(kappa=0.8, wear='frozen', updates=512):
    x = [(1.,1.,1.,1,0.), (1.8,1.8,1.8,1,0.)]
    history = [x]
    for _ in range(updates):
        J = kappa*(x[0][1]-x[1][1])
        nxt = []
        for i,(h,r,b,q,w) in enumerate(x):
            z = (3*b+r)/4+w
            O = int(q==1 and z>=2); C = int(q==0 and z<=1)
            nxt.append((h+(2*q-h+r)/4, r+(4*h+b-7*r)/64+(-J if i==0 else J)/16,
                        b+(r-b)/4, q-O+C, w+(O/64 if wear=='active' else 0)))
        energy = lambda s: sum(h+4*r+b/4 for h,r,b,q,w in s)
        expected = sum(2*q-r/2 for h,r,b,q,w in x)/4
        assert abs(energy(nxt)-energy(x)-expected)<1e-10
        assert all(min(v[:3])>=0 and v[3] in (0,1) for v in nxt)
        x=nxt; history.append(x)
    return history

def export(history, stem, kappa, wear, tick):
    stem=Path(stem);stem.parent.mkdir(parents=True,exist_ok=True)
    with stem.with_suffix('.csv').open('w',newline='') as f:
        writer=csv.writer(f);writer.writerow(['tick','regulator','h','r','b','q','w','z','J'])
        for t,x in enumerate(history):
            J=kappa*(x[0][1]-x[1][1])
            for i,(h,r,b,q,w) in enumerate(x,1):writer.writerow([t,i,h,r,b,q,w,(3*b+r)/4+w,J])
    n=len(history)-1; X=lambda t:65+690*t/n; Y=lambda b:270-b*90
    s=['<svg xmlns="http://www.w3.org/2000/svg" width="800" height="455" viewBox="0 0 800 455"><rect width="800" height="455" fill="white"/><g font-family="Arial,sans-serif" fill="#172534">']
    def text(x,y,t,size=13):s.append(f'<text x="{x}" y="{y}" font-size="{size}">{t}</text>')
    text(22,24,f'Sensor and contact history — κ={kappa:g}, {wear} wear',18)
    for v in range(4):
        s.append(f'<path d="M65 {Y(v)} H755" stroke="#dbe2ea" stroke-dasharray="4 3"/>');text(42,Y(v)+4,v)
    for i,col in enumerate(['#0d9488','#6366f1']):
        d=' '.join(f'{"M" if t==0 else "L"}{X(t):.3f} {Y(x[i][2]):.3f}' for t,x in enumerate(history));s.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="1.8"/>')
        y=314+i*32;text(22,y+15,f'R{i+1}');s.append(f'<rect x="65" y="{y}" width="690" height="22" fill="#e2e8f0"/>')
        for t,x in enumerate(history[:-1]):
            if x[i][3]:s.append(f'<rect x="{X(t):.3f}" y="{y}" width="{690/n+.1:.3f}" height="22" fill="{col}"/>')
        s.append(f'<rect x="{65+i*180}" y="287" width="13" height="13" fill="{col}"/>');text(83+i*180,298,f'Regulator {i+1}')
    for t in [0,n//4,n//2,3*n//4,n]:text(X(t)-8,390,t)
    s.append(f'<path d="M{X(tick)} 35 V370" stroke="#475569" stroke-dasharray="4 4"/>')
    text(65,412,'Update · colored contact intervals = closed; grey = open');text(65,434,f'Inspection tick {tick} · J = {kappa*(history[tick][0][1]-history[tick][1][1]):.5f}')
    s.append('</g></svg>');stem.with_suffix('.svg').write_text(''.join(s))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--kappa',type=float,default=.8);p.add_argument('--wear',choices=['frozen','active'],default='frozen');p.add_argument('--tick',type=int,default=100);p.add_argument('--output',default='simulation-run');a=p.parse_args()
    if not 0<=a.kappa<=3 or not 0<=a.tick<=512:p.error('require 0 ≤ kappa ≤ 3 and 0 ≤ tick ≤ 512')
    export(run(a.kappa,a.wear),a.output,a.kappa,a.wear,a.tick)
