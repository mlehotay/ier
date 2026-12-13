/* Browser probes use Number; exact reference data generated in Python. */
(function(root){
const names=['P','H','B','D','O','C'];
function evaluate(s,eps=1/64){const {h,r,b,q,w}=s;const z=(3*b+r)/4+w;const O=+(q===1&&z>=2),C=+(q===0&&z<=1);const a=[2*q,h-r,(r-b)/4,r/2,O,C];const next={h:h+(a[0]-a[1])/4,r:r+(a[1]-a[2]-a[3])/16,b:b+a[2],q:q-O+C,w:w+eps*O};const con=[0,a[1]/64,47*a[2]/64,-a[3]/64,eps*O,0];return {z,a,next,con,deltaZ:con.reduce((x,y)=>x+y,0),action:O?'open':C?'close':'persist'};}
const A=[[.75,.25,0],[1/16,57/64,1/64],[0,.25,.75]];
function mul(v){return A.map(row=>row.reduce((s,x,i)=>s+x*v[i],0));}
function impulse(n){let v=[.5,0,0];return Array.from({length:n},()=>{const a=v;v=mul(v);return a;});}
function history(bits){let v=[0,0,0];for(const q of bits){v=mul(v);v[0]+=.5*Number(q);}return v;}
const api={names,evaluate,impulse,history};if(typeof module!=='undefined')module.exports=api;else root.Model=api;
})(typeof window!=='undefined'?window:globalThis);
