"use strict";
const $=id=>document.getElementById(id);
const D=window.ROCK_DATA;
const names={rest:"Rest",isolated:"Isolated pre-strain",pulse_elastic:"Traction · fracture suppressed",pulse_brittle:"Traction · brittle",kick_full:"Left kick · intact",kick_cut:"Left kick · cut",kick_reverse:"Right kick · intact",kick_reverse_cut:"Right kick · cut"};
const f=(n,k=3)=>n===null?'—':Number(n).toFixed(k);
const palette=['#21648b','#b85429','#73599c','#358160'];
function opts(el,items){el.replaceChildren(...items.map(([v,t])=>new Option(t,v)))}
function scenarioOptions(el){opts(el,Object.keys(D).map(k=>[k,names[k]]));el.value='pulse_brittle'}
function metric(label,value){return '<div class="metric"><small>'+label+'</small><strong>'+value+'</strong></div>'}
function bounds(runs){let minX=Infinity,maxX=-Infinity,minY=Infinity,maxY=-Infinity;for(const run of runs)for(const frame of run.frames)for(const [x,y] of frame.x){minX=Math.min(x,minX);maxX=Math.max(x,maxX);minY=Math.min(y,minY);maxY=Math.max(y,maxY)}return [minX-.25,maxX+.25,minY-.25,maxY+.25]}
function lattice(svg,run,frame,lim){
 const [xmin,xmax,ymin,ymax]=lim;const W=svg.viewBox.baseVal.width,H=svg.viewBox.baseVal.height;
 const scale=Math.min((W-36)/(xmax-xmin),(H-32)/(ymax-ymin));const X=x=>W/2+(x-(xmin+xmax)/2)*scale,Y=y=>H/2-(y-(ymin+ymax)/2)*scale;
 const line=(i,j,stroke,width,dash="")=>'<line x1="'+X(frame.x[i][0])+'" y1="'+Y(frame.x[i][1])+'" x2="'+X(frame.x[j][0])+'" y2="'+Y(frame.x[j][1])+'" stroke="'+stroke+'" stroke-width="'+width+'" '+dash+'/>';
 let out='';
 run.bonds.forEach(([i,j],b)=>{if(!frame.active[b])out+=line(i,j,'#bbb',1,'stroke-dasharray="4 4"')});
 run.bonds.forEach(([i,j],b)=>{if(frame.active[b]){const e=frame.strains[b];out+=line(i,j,e>.004?'#b85429':e<-.004?'#21648b':'#aebbc2',1.5+Math.min(4,Math.abs(e)*32))}});
 for(let i=0;i<frame.x.length;i++){const [x,y]=frame.x[i];out+='<circle cx="'+X(x)+'" cy="'+Y(y)+'" r="4" fill="#263746"><title>Region '+i+'</title></circle>'}
 svg.innerHTML=out;
}
function plot(svg,series,t, ymin=0){
 const W=svg.viewBox.baseVal.width,H=svg.viewBox.baseVal.height,l=48,r=16,top=12,b=30;
 const xmax=Math.max(...series.map(s=>s.points.at(-1).t));let ymax=Math.max(ymin+1e-8,...series.flatMap(s=>s.points.map(p=>p.y)));ymax=ymin+(ymax-ymin)*1.08;
 const X=x=>l+x/xmax*(W-l-r),Y=y=>H-b-(y-ymin)/(ymax-ymin)*(H-top-b);
 let out='';for(let i=0;i<=4;i++){let y=ymin+(ymax-ymin)*i/4;out+='<line x1="'+l+'" x2="'+(W-r)+'" y1="'+Y(y)+'" y2="'+Y(y)+'" stroke="#e1e8ec"/><text x="'+(l-5)+'" y="'+(Y(y)+4)+'" text-anchor="end">'+f(y,3)+'</text>'}
 for(let i=0;i<=5;i++){let x=xmax*i/5;out+='<text x="'+X(x)+'" y="'+(H-8)+'" text-anchor="middle">'+f(x,0)+'</text>'}
 for(const s of series)out+='<polyline fill="none" stroke="'+s.color+'" stroke-width="1.7" points="'+s.points.map(p=>X(p.t)+','+Y(p.y)).join(' ')+'"/>';
 out+='<line x1="'+X(t)+'" x2="'+X(t)+'" y1="'+top+'" y2="'+(H-b)+'" stroke="#243546" stroke-dasharray="4 3"/>';
 svg.innerHTML=out;
}
function series(run,key,color){return {color,points:run.frames.map(p=>({t:p.t,y:p[key]}))}}
