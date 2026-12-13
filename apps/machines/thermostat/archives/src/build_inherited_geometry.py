"""Affine constraints adapted from workstream 2; exact wear-indexed domain."""
from fractions import Fraction as F
from itertools import product
from math import gcd,lcm,ceil,floor
from pathlib import Path
from collections import Counter
import csv,json,sys,hashlib
ARCHIVES=Path(__file__).resolve().parents[1]
ROOT=ARCHIVES/'data'/'inherited'; ROOT.mkdir(parents=True,exist_ok=True)
FIG=ARCHIVES/'figures'/'inherited'; FIG.mkdir(parents=True,exist_ok=True)
sys.path.insert(0,str(ARCHIVES))
from v2 import State,Parameters,step,run
from dataclasses import replace
# affine expressions in h,r,b,w,constant. Inequalities e>=0 or e>0.
def e(*a): return tuple(map(F,a))
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def scale(a,k): return tuple(x*k for x in a)
def sub(a,b): return add(a,scale(b,-1))
X=[e(*(int(i==j) for i in range(5))) for j in range(4)]
def const(k): return e(0,0,0,0,k)
def norm(a):
    d=lcm(*(x.denominator for x in a)); v=[int(x*d) for x in a]; g=gcd(*v) or 1
    return tuple(F(x//g) for x in v)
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
# Keep wear symbolic instead of taking only its least feasible lattice value.
# Integer-normalized elimination is equivalent to the WS2 rational elimination.
def project(rows):
    rows=[(tuple(int(v) for v in norm(a)),s) for a,s in rows]; stages=[]
    def simplify(rows):
        d={}
        for a,s in rows:
            g=gcd(*a) or 1; a=tuple(v//g for v in a)
            if not any(a[:-1]):
                if a[-1]<0 or (a[-1]==0 and s): return None
            else:d[a]=d.get(a,False) or s
        return list(d.items())
    for j in range(3):
        rows=simplify(rows)
        if rows is None:return None
        stages.append(rows)
        pos=[(a,s) for a,s in rows if a[j]>0]; neg=[(a,s) for a,s in rows if a[j]<0]
        rows=[(a,s) for a,s in rows if not a[j]]+[(tuple(-b[j]*u+a[j]*v for u,v in zip(a,b)),s or t) for a,s in pos for b,t in neg]
    rows=simplify(rows)
    if rows is None:return None
    lo=0;hi=None
    for a,s in rows:
        v=F(-64*a[-1],a[3])
        if a[3]>0:lo=max(lo,floor(v)+1 if s else ceil(v))
        else:
            k=ceil(v)-1 if s else floor(v);hi=k if hi is None else min(hi,k)
    if hi is not None and hi<lo:return None
    return lo,hi,stages

def witness(sol,k,q):
    lo,hi,stages=sol;assert lo<=k and (hi is None or k<=hi)
    x=[F(0)]*3+[F(k,64)]
    for j in reversed(range(3)):
        lower=[];upper=[]
        for a,s in stages[j]:
            if not a[j]:continue
            v=-(a[-1]+sum(a[i]*x[i] for i in range(j+1,4)))/a[j]
            (lower if a[j]>0 else upper).append(v)
        L=max(lower,default=None); U=min(upper,default=None)
        x[j]=(U-1 if U is not None else F(0)) if L is None else L+1 if U is None else (L+U)/2
    for rows in stages:
        for a,s in rows:
            v=sum(t*u for t,u in zip(a[:4],x))+a[-1];assert v>0 if s else v>=0
    return st(x,q)

P=Parameters(); EPS=F(1,64); N=512; LEVELS=range(8)
MODES={'frozen':P,'active':replace(P,recession_per_opening=EPS)}
def vals(s):return (s.heater,s.room,s.sensor,s.contact,s.recession)
def compact(s):return [float(s.heater),float(s.room),float(s.sensor),s.contact,float(s.recession)]
def in_range(row,k):return row['lo']<=k and (row['hi'] is None or k<=row['hi'])
def check_levels(sol):
    lo,hi,_=sol; return set([lo,hi if hi is not None else lo+128]+[k for k in LEVELS if lo<=k and (hi is None or k<=hi)])
def ranges():
    out={}
    for mode,p in MODES.items():
        wear=mode=='active';pieces={};nodes=[];edges=[]
        for a in SIGS:
            for q,qn,y,c in cases(a,wear):
                sol=project(BASE+c)
                if sol is None:continue
                lo,hi,_=sol
                for k in check_levels(sol):
                    s=witness(sol,k,q);assert sig(s,step(s,p))==a
                nodes.append(dict(s=a,q=q,qn=qn,lo=lo,hi=hi,wit=fields(witness(sol,lo,q))));pieces.setdefault(a,[]).append((q,qn,y,c))
        for a,pp in pieces.items():
            for b in pieces:
                for q,qn,y,c in pp:
                    for tq,tqn,yy,cc in cases(b,wear,y):
                        if tq!=qn:continue
                        sol=project(BASE+c+cc)
                        if sol is None:continue
                        lo,hi,_=sol;inc=int(wear and q==1 and qn==0)
                        for k in check_levels(sol):
                            s=witness(sol,k,q);t=step(s,p);u=step(t,p);assert (sig(s,t),sig(t,u))==(a,b);assert t.recession==F(k+inc,64)
                        s=witness(sol,lo,q);t=step(s,p);u=step(t,p)
                        edges.append(dict(a=a,b=b,q=q,qn=qn,qnn=tqn,lo=lo,hi=hi,inc=inc,wit=fields(s)+fields(t)+fields(u)))
        write(mode+'-node-intervals.csv',['signature','q','q_next','k_min','k_max_inclusive_blank_unbounded',*'hrbqw'],[[r['s'],r['q'],r['qn'],r['lo'],r['hi'],*r['wit']] for r in nodes])
        write(mode+'-edge-intervals.csv',['source','target','q','q_next','q_next2','k_min','k_max_inclusive_blank_unbounded','layer_increment',*[f'{v}{i}' for i in range(3) for v in 'hrbqw']],[[r['a'],r['b'],r['q'],r['qn'],r['qnn'],r['lo'],r['hi'],r['inc'],*r['wit']] for r in edges])
        out[mode]=(nodes,edges)
        print(mode,'interval pieces',len(nodes),len(edges),'pooled',len(pieces),len({(r['a'],r['b']) for r in edges}),flush=True)
    old=ARCHIVES/'data'/'directional'
    for mode,oldname in [('active','wear-on'),('frozen','wear-off')]:
        nodes,edges=out[mode];use=lambda r:mode=='active' or in_range(r,0)
        if (old/(oldname+'-edges.csv')).exists():
            with (old/(oldname+'-edges.csv')).open() as f:expected={(r['source'],r['target']) for r in csv.DictReader(f)}
            assert expected=={(r['a'],r['b']) for r in edges if use(r)}
            with (old/(oldname+'-signatures.csv')).open() as f:expected={r['signature'] for r in csv.DictReader(f) if r['status']=='feasible'}
            assert expected=={r['s'] for r in nodes if use(r)}
    return out

def material_graph(result):
    data={};summary=[];node_rows=[];edge_rows=[];comparison=[];differences=[]
    for k in LEVELS:
        record={};sets={}
        for mode,(nodes,edges) in result.items():
            ns=sorted({r['s'] for r in nodes if in_range(r,k)})
            es=sorted({(r['a'],r['b'],r['inc']) for r in edges if in_range(r,k)})
            record[mode]={'nodes':ns,'edges':es};node_rows += [[mode,k,n] for n in ns]
            edge_rows += [[mode,k,a,k+inc,b,'cross-layer' if inc else 'within-layer'] for a,b,inc in es]
            summary.append([mode,k,len(ns),len(es),sum(inc for a,b,inc in es),str(1-F(k,64)),str(2-F(k,64))])
            sets[mode]=({s[:4] for s in ns},{(a[:4],b[:4]) for a,b,inc in es})
        fn,fe=sets['frozen'];an,ae=sets['active'];assert fn==an
        comparison.append([k,len(fn),len(fe&ae),len(fe-ae),len(ae-fe)])
        for kind,pairs in [('frozen-only',fe-ae),('active-only',ae-fe)]:differences.extend([k,kind,a,b] for a,b in sorted(pairs))
        data[str(k)]=record
    write('layer-nodes.csv',['mode','k','signature'],node_rows)
    write('layer-edges.csv',['mode','source_k','source','target_k','target','edge_type'],edge_rows)
    write('layer-summary.csv',['mode','k','signatures','edges','cross_layer_edges','lower','upper'],summary)
    write('matched-layer-comparison.csv',['k','common_projected_nodes','common_projected_edges','frozen_only_edges','active_only_edges'],comparison)
    write('matched-layer-differences.csv',['k','classification','source_4sign','target_4sign'],differences)
    return data,summary,comparison

def trajectories(data):
    from v2 import switching
    runs={};sweep=[];events=[];recovery=[];all_states=[];edges=[]
    for k in LEVELS:
        for mode,p in MODES.items():
            ss=run(State(recession=F(k,64)),p,N); signs=[sig(a,b) for a,b in zip(ss,ss[1:])];ev=switching(ss)
            op=[x['tick'] for x in ev if x['contact']==0];cl=[x['tick'] for x in ev if x['contact']==1]
            sweep.append([mode,k,len(op),len(cl),op[0] if op else '',cl[0] if cl else '',str(ss[-1].recession),';'.join(map(str,op)),';'.join(map(str,cl))])
            events.extend([mode,k,x['tick'],x['contact'],str(ss[x['tick']-1].recession),str(ss[x['tick']].recession),str(p.upper-ss[x['tick']-1].recession),str(p.lower-ss[x['tick']-1].recession)] for x in ev)
            if k!=0:continue
            runs[mode]={'states':[compact(s) for s in ss],'signs':signs,'events':ev}
            all_states.extend([mode,i,signs[i] if i<N else '',*fields(s)] for i,s in enumerate(ss))
            for i in range(N-1):
                a,b=ss[i:i+2];ka=int(a.recession*64);kb=int(b.recession*64)
                assert (signs[i],signs[i+1],kb-ka) in data[str(ka)][mode]['edges']
                edges.append([mode,i,ka,signs[i],i+1,kb,signs[i+1]])
            for j,v in enumerate('hrbqw'):
                for d in '+-0':
                    for i in range(1,N):
                        if signs[i-1][j]==d and signs[i][j]!=d:
                            end=next((n for n in range(i+1,N) if signs[n][j]==d),None)
                            recovery.append([mode,v,d,i,end if end is not None else '',(end if end is not None else N)-i,'returned' if end is not None else 'right-censored',str(ss[i].recession),str(ss[end].recession) if end is not None else ''])
    write('native-states.csv',['mode','tick','outgoing_signature',*'hrbqw'],all_states)
    write('native-layer-path.csv',['mode','source_tick','source_k','source','target_tick','target_k','target'],edges)
    write('switching-sweep.csv',['mode','initial_k','openings','closings','first_open_tick','first_close_tick','final_w','open_ticks','close_ticks'],sweep)
    write('switch-events.csv',['mode','initial_k','tick','new_q','w_before','w_after','upper_before','lower_before'],events)
    write('direction-recovery.csv',['mode','coordinate','sign','first_absent_tick','return_tick','absent_updates','status','w_at_departure','w_at_return'],recovery)
    return runs,sweep,recovery

def probes():
    rows=[]
    for k in LEVELS:
        w=F(k,64)
        for q,threshold in [(1,2),(0,1)]:
            z=F(threshold)-w-EPS/2
            a=State(z,z,z,q,w);b=replace(a,recession=w+EPS)
            aa=step(a,P);bb=step(b,P)
            assert vals(aa)[:3]==vals(bb)[:3] and aa.contact!=bb.contact
            rows.append([k,q,str(z),str(w),str(w+EPS),aa.contact,bb.contact,*fields(aa),*fields(bb)])
    write('matched-state-switch-probes.csv',['k','initial_q','matched_h_r_b','w_low','w_high','q_next_low','q_next_high',*[f'{v}_{m}' for m in ('low','high') for v in 'hrbqw']],rows)

def conditional():
    from v2 import switching
    levels=(F(7,4),F(2),F(9,4));H=96;horizons=(1,3,6,48,96)
    native=run(State(),P,N);first=switching(native)[0]['tick'];root_tick=first-3;root=native[root_tick]
    paths=[];endpoint_rows=[];records={};summary=[];matched=[];graphs={}
    for mode,p in MODES.items():
        byhist={};graph_nodes={};graph_edges=set();node_id={}
        def node(t,s):
            key=(t,s)
            if key not in node_id:
                i=len(node_id);node_id[key]=i;graph_nodes[i]=(t,s)
            return node_id[key]
        for powers in product(levels,repeat=3):
            label=';'.join(map(str,powers));ss=[root]
            for t in range(H):
                power=powers[t] if t<3 else P.power
                s=ss[-1];new=step(s,replace(p,power=power));ss.append(new)
                graph_edges.add((node(t,s),node(t+1,new),str(power)))
            byhist[label]=ss
            paths.extend([mode,label,t,node(t,s)] for t,s in enumerate(ss))
            for h in horizons:endpoint_rows.append([mode,label,h,*fields(ss[h]),''.join(str(s.contact) for s in ss[:h+1])])
        records[mode]=byhist
        write('conditional-'+mode+'-nodes.csv',['node','relative_tick',*'hrbqw'],[[i,t,*fields(s)] for i,(t,s) in graph_nodes.items()])
        write('conditional-'+mode+'-edges.csv',['source_node','target_node','supply_power'],sorted(graph_edges))
        graphs[mode]={'nodes':len(graph_nodes),'edges':len(graph_edges)}
    for h in horizons:
        a=records['frozen'];b=records['active'];fa={v[h] for v in a.values()};fb={v[h] for v in b.values()};pa={vals(s)[:4] for s in fa};pb={vals(s)[:4] for s in fb}
        summary.append([h,len(fa),len(fb),len(fa&fb),len(pa),len(pb),len(pa&pb),sum(a[k][h]==b[k][h] for k in a),sum(vals(a[k][h])[:4]==vals(b[k][h])[:4] for k in a),len({tuple(s.contact for s in v[:h+1]) for v in a.values()}),len({tuple(s.contact for s in v[:h+1]) for v in b.values()})])
    for label,a in records['frozen'].items():
        b=records['active'][label]
        def fd(project):return next((i for i,(s,t) in enumerate(zip(a,b)) if project(s)!=project(t)),None)
        matched.append([label,fd(vals),fd(lambda s:vals(s)[:4]),fd(lambda s:s.contact),';'.join(str(x['tick']) for x in switching(a)),';'.join(str(x['tick']) for x in switching(b))])
    write('conditional-paths.csv',['mode','input_history_first_3_ticks','relative_tick','node'],paths)
    write('conditional-endpoints.csv',['mode','input_history_first_3_ticks','horizon',*'hrbqw','contact_history'],endpoint_rows)
    write('conditional-endpoint-summary.csv',['horizon','frozen_full','active_full','common_full','frozen_projected','active_projected','common_projected','matched_histories_equal_full','matched_histories_equal_projected','frozen_contact_words','active_contact_words'],summary)
    write('conditional-matched-histories.csv',['input_history_first_3_ticks','first_full_difference','first_projected_difference','first_contact_difference','frozen_switch_ticks','active_switch_ticks'],matched)
    return {'root_native_tick':root_tick,'root':fields(root),'horizon':H,'histories':27,'graphs':graphs,'endpoint_summary':summary,'matched_first_differences':matched}

def verify_projection(result):
    # Compare contact-conditioned intervals after deleting the wear-increment sign.
    # Equality is stronger than equality of counts at the eight displayed layers.
    def normalized(mode):
        nodes,edges=result[mode]
        return (Counter((r['s'][:4],r['q'],r['qn'],r['lo'],r['hi']) for r in nodes),
                Counter((r['a'][:4],r['b'][:4],r['q'],r['qn'],r['qnn'],r['lo'],r['hi']) for r in edges))
    assert normalized('frozen')==normalized('active')
    # Critical lattice intervals: every node or edge piece has constant inclusion on each block.
    cuts={0}
    for nodes,edges in result.values():
        for r in nodes+edges:
            cuts.add(r['lo'])
            if r['hi'] is not None:cuts.add(r['hi']+1)
    cuts=sorted(cuts);blocks=[]
    for i,k in enumerate(cuts):
        hi=cuts[i+1]-1 if i+1<len(cuts) else None
        for mode,(nodes,edges) in result.items():
            ns={r['s'] for r in nodes if in_range(r,k)}
            es={(r['a'],r['b'],r['inc']) for r in edges if in_range(r,k)}
            blocks.append([mode,k,hi,len(ns),len(es),sum(v[2] for v in es)])
    write('all-lattice-breakpoints.csv',['mode','k_min','k_max_inclusive_blank_unbounded','signatures','edges','cross_layer_edges'],blocks)
    # An explicit compression counterexample: the first edge ends at open contact,
    # while the second edge requires the middle source contact to be closed.
    a,b,c='+++-0','-++00','+++00';_,edges=result['frozen']
    ab=[r for r in edges if r['a']==a and r['b']==b and in_range(r,0)]
    bc=[r for r in edges if r['a']==b and r['b']==c and in_range(r,0)]
    assert ab and bc and {r['qn'] for r in ab}.isdisjoint({r['q'] for r in bc})
    counterexample={'layer':0,'mode':'frozen','signature_path':[a,b,c],'first_edge_witnesses':ab,'second_edge_witnesses':bc,'shared_middle_contact_compatible':False}
    (ROOT/'compression-counterexample.json').write_text(json.dumps(counterexample,indent=2)+'\n')
    return {'equal_contact_conditioned_four_sign_intervals_all_k':True,'breakpoint_blocks':blocks,'compression_counterexample':counterexample}

def main():
    result=ranges();checks=verify_projection(result);data,summary,comparison=material_graph(result);runs,sweep,recovery=trajectories(data);probes();c=conditional()
    (ROOT/'browser-data.json').write_text(json.dumps({'layers':data,'runs':runs,'comparison':comparison,'conditional':c['endpoint_summary']},separators=(',',':')))
    out={'model_sha256':hashlib.sha256((ARCHIVES/'v2.py').read_bytes()).hexdigest(),'interval_pieces':{m:{'nodes':len(n),'edges':len(e)} for m,(n,e) in result.items()},'layers':summary,'matched_layer_comparison':comparison,'switching_sweep':sweep,'conditional':c,'recovery_rows':len(recovery),'checks':checks}
    (ROOT/'summary.json').write_text(json.dumps(out,indent=2)+'\n');print('Done',flush=True)
if __name__=='__main__':main()
