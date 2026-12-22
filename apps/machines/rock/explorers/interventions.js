"use strict";
let runs,lim,key;
function change(){const left=$('direction').value==='left';runs=left?[D.kick_full,D.kick_cut]:[D.kick_reverse,D.kick_reverse_cut];key=left?'right_v':'left_v';lim=bounds(runs);$('frame').max=runs[0].frames.length-1;$('frame').value=0;draw()}
function draw(){const i=+$('frame').value,rs=runs.map(r=>r.frames[i]);$('time').textContent=f(rs[0].t,2);
 $('metrics').innerHTML=metric('Intact far-edge speed',f(rs[0][key],4))+metric('Cut far-edge speed',f(rs[1][key],4))+metric('Intact peak (all steps)',f(runs[0].summary[key==='right_v'?'max_right_rms_speed':'max_left_rms_speed'],4))+metric('Cut peak (all steps)',f(runs[1].summary[key==='right_v'?'max_right_rms_speed':'max_left_rms_speed'],4));
 lattice($('full'),runs[0],rs[0],lim);lattice($('cut'),runs[1],rs[1],lim);
 plot($('response'),runs.map((r,i)=>series(r,key,palette[i])),rs[0].t)}
$('direction').onchange=change;$('frame').oninput=draw;change();
