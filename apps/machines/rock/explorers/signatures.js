"use strict";
let run,lim;
scenarioOptions($('scenario'));
function change(){
 run=D[$('scenario').value];lim=bounds([run]);
 const counts=Object.entries(run.summary.signature_counts).sort((a,b)=>b[1]-a[1]);
 const max=counts[0][1],h=330/counts.length;let out='';
 counts.forEach(([s,n],i)=>{const y=12+i*h;out+='<text x="58" y="'+(y+h*.64)+'" text-anchor="end">'+s+'</text><rect x="70" y="'+y+'" width="'+(n/max*380)+'" height="'+Math.min(24,h*.72)+'" rx="2" fill="#21648b"/><text x="'+(76+n/max*380)+'" y="'+(y+h*.64)+'">'+n+'</text>'});$('counts').innerHTML=out;
 $('adj').innerHTML=Object.entries(run.adjacency).sort((a,b)=>b[1]-a[1]).map(([s,n])=>'<tr><td><code>'+s+'</code></td><td>'+n+'</td></tr>').join('');
 const values=[...new Set(run.frames.map(p=>p.signature))];opts($('signature'),values.map(s=>[s,s]));$('signature').value=counts.find(([s])=>values.includes(s))[0];occurrences();
}
function occurrences(){const items=run.frames.map((p,i)=>[p,i]).filter(([p])=>p.signature===$('signature').value).map(([p,i])=>[String(i),'t='+f(p.t,2)+' · tick '+p.tick]);opts($('a'),items);opts($('b'),items);$('b').value=items.at(-1)[0];draw()}
function draw(){for(const [id,geo,detail] of [['a','geoA','detailA'],['b','geoB','detailB']]){const p=run.frames[+$(id).value];lattice($(geo),run,p,lim);$(detail).textContent='t='+f(p.t,2)+' · kinetic '+f(p.kinetic,5)+' · elastic '+f(p.elastic,5)+' · margin '+f(p.min_margin,5)+' · intact '+p.intact}}
$('scenario').onchange=change;$('signature').onchange=occurrences;$('a').onchange=draw;$('b').onchange=draw;change();
