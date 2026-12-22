"use strict";
let run,lim,timer=null;
scenarioOptions($('scenario'));
function stop() {if(timer!==null)clearInterval(timer);timer=null;$('play').textContent='Play'}
function draw(){
 const frame=run.frames[+$('frame').value];$('time').textContent=f(frame.t,2);
 $('metrics').innerHTML=metric('Intact bonds',frame.intact+'/'+run.bonds.length)+metric('Graph components',frame.components)+metric('Minimum margin',f(frame.min_margin))+metric('Native-step signature',frame.signature);
 lattice($('lattice'),run,frame,lim);
 plot($('energy'),['kinetic','elastic','fracture','damping'].map((k,i)=>series(run,k,palette[i])),frame.t);
 $('ledger').textContent='External work '+f(frame.work,4)+' · ledger residual '+frame.residual.toExponential(2);
 const events=run.frames.filter(q=>q.t<=frame.t&&q.broken.length);
 $('events').innerHTML=events.length?events.map(q=>'<tr><td>'+f(q.t,2)+'</td><td>'+q.broken.join(', ')+'</td></tr>').join(''):'<tr><td colspan="2">No bond loss yet</td></tr>';
}
function change(){stop();run=D[$('scenario').value];lim=bounds([run]);$('frame').max=run.frames.length-1;$('frame').value=0;draw()}
$('scenario').onchange=change;$('frame').oninput=draw;
function move(n){$('frame').value=Math.max(0,Math.min(+$('frame').max,+$('frame').value+n));draw()}
$('prev').onclick=()=>{stop();move(-1)};$('next').onclick=()=>{stop();move(1)};$('reset').onclick=()=>{stop();$('frame').value=0;draw()};
$('play').onclick=()=>{if(timer!==null){stop();return}if(+$('frame').value>=+$('frame').max)$('frame').value=0;$('play').textContent='Pause';timer=setInterval(()=>{move(1);if(+$('frame').value>=+$('frame').max)stop()},55)};
change();
