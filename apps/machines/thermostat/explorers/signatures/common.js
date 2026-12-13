'use strict';
const $=id=>document.getElementById(id), fmt=x=>Number(x).toPrecision(7), sgn=x=>x>0?'+':x<0?'-':'0', signature=v=>v.map(sgn).join(''), names=['Heater h','Room r','Sensor b','Contact q','Wear w'], conditions=['Power P','Heater transfer H','Sensor transfer B','Loss D','Opening margin','Closing margin'];
const sub=(a,b)=>a.map((x,i)=>x-b[i]);
const tile=(name,value)=>`<div class="tile"><span>${name}</span><strong class="sig">${value}</strong></div>`;
function table(headers,rows){return '<table><thead><tr>'+headers.map(h=>`<th>${h}</th>`).join('')+'</tr></thead><tbody>'+rows.map(r=>'<tr>'+r.map(x=>`<td>${x}</td>`).join('')+'</tr>').join('')+'</tbody></table>'}
const mode=()=>$('mode').value, rows=()=>DATA.modes[mode()], summary=()=>DATA.summary[mode()];
const bounded=(v,a,b)=>Math.max(a,Math.min(b,Math.trunc(Number(v)||0)));
