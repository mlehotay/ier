"""Build static figures, offline browser data, and a reproducible summary."""
import sys, json, csv
from pathlib import Path
from collections import Counter
from rock_model import SCENARIOS, simulate, energy
ROOT=Path(__file__).resolve().parents[1]
def build():
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as p
    from matplotlib.collections import LineCollection
    from matplotlib.colors import Normalize
    from matplotlib.cm import ScalarMappable
    (ROOT/'figures').mkdir(exist_ok=True)
    (ROOT/'explorers').mkdir(exist_ok=True)
    runs={}; summaries={}
    for name in SCENARIOS:
        m,ss,rr=simulate(name)
        runs[name]=(m,ss,rr)
        summaries[name]={'nodes':m.n,'bonds':len(m.bonds),'initial_intact':rr[0]['intact'],
          'final_intact':rr[-1]['intact'],'final_components':rr[-1]['components'],
          'break_events':sum(bool(r['broken']) for r in rr),
          'max_left_rms_speed':max(r['left_v'] for r in rr),'max_right_rms_speed':max(r['right_v'] for r in rr),
          'initial_energy':energy(m,ss[0]),'final_energy':energy(m,ss[-1]),
          'max_abs_residual':max(abs(r['residual']) for r in rr),
          'signature_counts':dict(Counter(r['signature'] for r in rr))}
    data={}
    for name,(m,ss,rr) in runs.items():
        # Include every fifth state and all break events; plots use full Python resolution.
        frames=[]
        for i,(s,r) in enumerate(zip(ss,rr)):
            if i%5==0 or r['broken'] or i==len(ss)-1:
                frames.append({**r,'x':s.x,'active':s.intact})
        adjacency=Counter(a['signature']+' → '+b['signature'] for a,b in zip(rr,rr[1:]))
        data[name]={'reference':m.reference,'bonds':[[b.i,b.j,b.limit] for b in m.bonds],
                    'frames':frames,'summary':summaries[name],'adjacency':dict(adjacency)}
    (ROOT/'explorers'/'data.js').write_text('window.ROCK_DATA = '+json.dumps(data,separators=(',',':'),allow_nan=False)+';\n')
    convergence=[]
    for dt in (.04,.02,.01,.005):
        m,ss,rr=simulate('pulse_brittle',dt=dt)
        convergence.append({'dt':dt,'final_intact':rr[-1]['intact'],'components':rr[-1]['components'],
                             'max_abs_residual':max(abs(r['residual']) for r in rr)})
    (ROOT/'figures'/'results.json').write_text(json.dumps({'scenarios':summaries,'brittle_dt_sweep':convergence},indent=2)+'\n')
    p.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'svg.fonttype':'none'})
    blue='#21648b'; orange='#b85429'; gray='#64748b'
    def save(fig,name):
        fig.savefig(ROOT/'figures'/name,bbox_inches='tight',facecolor='white'); p.close(fig)
    def lattice_axis(ax,m,s,r,title,lim=None):
        lines=[]; values=[]
        for b,on,eps in zip(m.bonds,s.intact,r['strains']):
            if on: lines.append([s.x[b.i],s.x[b.j]]); values.append(eps)
            else: ax.plot([s.x[b.i][0],s.x[b.j][0]],[s.x[b.i][1],s.x[b.j][1]],':',c='#c7c7c7',lw=.75)
        norm=Normalize(-.13,.13); lc=LineCollection(lines,cmap='coolwarm',norm=norm,linewidths=2)
        lc.set_array(values); ax.add_collection(lc); ax.scatter(*zip(*s.x),s=13,color='#263746',zorder=3)
        ax.autoscale(); ax.set_aspect('equal'); ax.set_title(title); ax.set_xlabel('x'); ax.set_ylabel('y')
        if lim: ax.set(xlim=lim[0],ylim=lim[1])
    m,ss,rr=runs['pulse_brittle']
    fig,axes=p.subplots(1,3,figsize=(11,3.5),layout='constrained')
    indices=[0,next(i for i,r in enumerate(rr) if r['broken']),409]
    coords=[xy for i in indices for xy in ss[i].x]
    lim=((min(x for x,y in coords)-.2,max(x for x,y in coords)+.2),(min(y for x,y in coords)-.2,max(y for x,y in coords)+.2))
    for ax,i in zip(axes,indices): lattice_axis(ax,m,ss[i],rr[i],f"t={rr[i]['t']:.2f} · {rr[i]['intact']} intact",lim)
    fig.colorbar(ScalarMappable(norm=Normalize(-.13,.13),cmap='coolwarm'),ax=axes,shrink=.75,label='Bond strain')
    fig.suptitle('Brittle lattice: deformation and irreversible bond loss\nDotted lines mark removed bonds, not physical connections')
    save(fig,'lattice-fracture.svg')
    fig,ax=p.subplots(2,1,figsize=(8,6),sharex=True,layout='constrained')
    t=[r['t'] for r in rr]
    for k,c in [('kinetic',blue),('elastic',orange),('work','#222'),('damping','#509070'),('fracture','#8d64aa')]:
        ax[0].plot(t,[r[k] for r in rr],label=k,color=c)
    ax[0].legend(ncol=3); ax[0].set_ylabel('Energy / work (model units)')
    ax[1].plot(t,[r['residual'] for r in rr],color=gray); ax[1].axhline(0,color='#aaa',lw=1)
    ax[1].set(xlabel='Time (model units)',ylabel='Ledger residual')
    for a in ax:a.axvline(7,color='#aaa',ls='--',lw=1)
    fig.suptitle('Brittle run: energy accounting (traction removed at t=7)')
    save(fig,'energy-ledger.svg')
    fig,ax=p.subplots(2,1,figsize=(8,5.5),sharex=True,layout='constrained')
    for name,c in [('pulse_elastic',blue),('pulse_brittle',orange)]:
        _,_,rs=runs[name]; t=[r['t'] for r in rs]; lab='fracture enabled' if name.endswith('brittle') else 'fracture suppressed'
        ax[0].step(t,[r['intact'] for r in rs],where='post',color=c,label=lab)
        ax[1].plot(t,[r['min_margin'] for r in rs],color=c,label=lab)
    ax[0].legend(); ax[0].set_ylabel('Intact bonds'); ax[1].axhline(0,color='#888',ls='--')
    ax[1].set(xlabel='Time (model units)',ylabel='Min intact tensile margin')
    fig.suptitle('Matched loading: endogenous bond removal vs suppressed removal')
    save(fig,'matched-fracture.svg')
    fig,ax=p.subplots(1,2,figsize=(10,3.8),sharey=True,layout='constrained')
    for a,ns,side,title in [(ax[0],('kick_full','kick_cut'),'right_v','Left kick → right response'),(ax[1],('kick_reverse','kick_reverse_cut'),'left_v','Right kick → left response')]:
        for name,c in zip(ns,(blue,orange)):
            _,_,rs=runs[name]; a.plot([r['t'] for r in rs],[r[side] for r in rs],label='cut' if name.endswith('cut') else 'intact',color=c)
        a.set(title=title,xlabel='Time (model units)'); a.legend()
    ax[0].set_ylabel('Far-edge RMS speed'); fig.suptitle('Intervention: remove bonds crossing the central cut before the kick')
    save(fig,'reciprocal-kick.svg')
    fig,ax=p.subplots(figsize=(6.5,3.6),layout='constrained')
    ax.loglog([r['dt'] for r in convergence],[r['max_abs_residual'] for r in convergence],'o-',color=blue)
    ax.set(xlabel='Time step',ylabel='Max |ledger residual|',title='Brittle run: numerical refinement')
    ax.grid(True,alpha=.3); save(fig,'refinement.svg')

if __name__=='__main__': build()
