'use strict';
// Archived v2.py, native dynamics, fixed default thermal parameters.
function step(s, epsilon=1/64) {
  const {h,r,b,q,w}=s;
  const H=h+(2*q-h+r)/4;
  const R=r+(h+b/4-7*r/4)/16;
  const B=b+(r-b)/4;
  const Q=B>=2-w?0:B<=1-w?1:q;
  return {h:H,r:R,b:B,q:Q,w:w+(q===1&&Q===0?epsilon:0)};
}
if(typeof module!=='undefined') module.exports={step};
if(typeof document!=='undefined') {
const $=id=>document.getElementById(id);
const specs=[['h','Heater temperature',5,1/16],['r','Room temperature',5,1/16],['b','Sensor temperature',5,1/16],['w','Material recession',.75,1/64]];
let s={h:2,r:1.5,b:1.5,q:1,w:0}, ticks=0, edited=true;
const fmt=x=>x.toFixed(6).replace(/\.?0+$/,'');
for(const [k,name,max,inc] of specs){
  const el=document.createElement('div');el.className='control';el.innerHTML=`<div class="control-top"><label for="${k}-range">${name} (${k})</label><input id="${k}-number" aria-label="${name}, exact input" type="number" min="0" step="any"></div><input id="${k}-range" type="range" min="0" max="${max}" step="${inc}" aria-label="${name}">`; $('controls').append(el);
  for(const suffix of ['range','number']) $(k+'-'+suffix).addEventListener('change',e=>{const v=e.target.valueAsNumber;if(Number.isFinite(v)&&v>=0&&v<=1e6){s[k]=v;ticks=0;edited=true;}render();});
  $(k+'-range').addEventListener('input',e=>{s[k]=e.target.valueAsNumber;ticks=0;edited=true;render();});
}
$('q').addEventListener('change',()=>{s.q=Number($('q').value);ticks=0;edited=true;render();});
$('erosion').addEventListener('change',()=>{ticks=0;edited=true;render();});
$('advance').onclick=()=>{s=step(s,Number($('erosion').value));ticks++;render();};
$('reset').onclick=()=>{s={h:1,r:1,b:1,q:1,w:0};ticks=0;edited=false;render();};
const energy=s=>s.h+4*s.r+s.b/4;
const text=(x,y,t,extra='')=>`<text x="${x}" y="${y}" fill="currentColor" font-size="11" ${extra}>${t}</text>`;
function geometry(){
 const xmax=Math.max(4,Math.ceil(s.r)), ymax=Math.max(3,Math.ceil(s.b));const X=r=>55+530*r/xmax,Y=b=>290-265*b/ymax;
 // Clip rectangular plot polygon against 3b+r+4w <= threshold.
 function region(t,above){let p=[[0,0],[xmax,0],[xmax,ymax],[0,ymax]],out=[];const f=a=>(a[0]+3*a[1]+4*s.w-t)*(above?-1:1);for(let i=0;i<p.length;i++){let a=p[i],b=p[(i+1)%p.length],fa=f(a),fb=f(b);if(fa<=0)out.push(a);if((fa<0&&fb>0)||(fa>0&&fb<0)){let u=fa/(fa-fb);out.push([a[0]+u*(b[0]-a[0]),a[1]+u*(b[1]-a[1])]);}}return out.map(a=>`${X(a[0])},${Y(a[1])}`).join(' ');}
 $('geometry').innerHTML=`<defs><clipPath id="plotclip"><rect x="55" y="25" width="530" height="265"/></clipPath></defs><rect x="55" y="25" width="530" height="265" fill="#88888822"/><polygon points="${region(4,false)}" fill="#0d948855"/><polygon points="${region(8,true)}" fill="#64748b66"/><g clip-path="url(#plotclip)">${[4,8].map(t=>`<line x1="${X(0)}" y1="${Y((t-4*s.w)/3)}" x2="${X(xmax)}" y2="${Y((t-4*s.w-xmax)/3)}" stroke="currentColor" stroke-width="1.5"/>`).join('')}</g><path d="M55 25V290H585" fill="none" stroke="currentColor"/>${Array.from({length:5},(_,i)=>text(X(xmax*i/4),308,fmt(xmax*i/4),'text-anchor="middle"')).join('')}${Array.from({length:4},(_,i)=>text(45,Y(ymax*i/3)+4,fmt(ymax*i/3),'text-anchor="end"')).join('')}${text(320,332,'Room temperature r (K)','text-anchor="middle"')}${text(12,160,'Sensor temperature b (K)','transform="rotate(-90 12 160)" text-anchor="middle"')}<circle cx="${X(s.r)}" cy="${Y(s.b)}" r="5" fill="currentColor" stroke="white"/>`;
}
function band(n){const lo=1-s.w,hi=2-s.w,min=Math.min(0,lo),max=Math.max(5,n.b,hi),X=v=>20+380*(v-min)/(max-min);$('band').innerHTML=`<rect x="20" y="25" width="${X(lo)-20}" height="20" fill="#0d948855"/><rect x="${X(lo)}" y="25" width="${X(hi)-X(lo)}" height="20" fill="#88888855"/><rect x="${X(hi)}" y="25" width="${400-X(hi)}" height="20" fill="#64748b66"/><path d="M${X(n.b)} 10V54" stroke="currentColor" stroke-width="2.5"/>${text(20,69,'Close')}${text(210,69,'Retain','text-anchor="middle"')}${text(400,69,'Open','text-anchor="end"')}`;}
function render(){
 for(const [k,name,max,inc] of specs){const range=$(k+'-range');range.max=Math.max(max,Math.ceil(s[k]));range.value=s[k];$(k+'-number').value=s[k];}
 $('q').value=String(s.q);const n=step(s,Number($('erosion').value));const keys=['h','r','b','q','w'];const names=['Heater','Room','Sensor','Contact','Recession'];
 $('result').innerHTML=keys.map((k,i)=>{let d=n[k]-s[k];return `<tr><td>${names[i]} (${k})</td><td>${fmt(s[k])}</td><td class="${d>0?'up':d<0?'down':''}">${d>0?'+':''}${fmt(d)}</td><td>${fmt(n[k])}</td></tr>`;}).join('');
 $('signature').textContent='Directional signature: ('+keys.map(k=>n[k]>s[k]?'+':n[k]<s[k]?'−':'0').join(', ')+')';
 $('energy').textContent=`Thermal energy change: ${fmt(energy(n)-energy(s))} units; boundary balance: ${fmt((2*s.q-s.r/2)/4)} units.`;
 $('clock').textContent=`${ticks} native steps since ${edited?'selected configuration':'model initial state'} · elapsed model time ${fmt(ticks/4)}`;
 const region=n.b>=2-s.w?'Opening region':n.b<=1-s.w?'Closing region':'Deadband';$('switching').textContent=`${region}: b′ = ${fmt(n.b)} K; lower = ${fmt(1-s.w)}, upper = ${fmt(2-s.w)}. ${s.q===n.q?'Contact retained.':n.q===0?'Contact opens.':'Contact closes.'}`;geometry();band(n);
}
render();
}
