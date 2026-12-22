// Data integrity check using no npm dependencies.
const assert=require('node:assert/strict');
global.window={}; require('../explorers/data.js');
const D=window.ROCK_DATA;
assert.equal(Object.keys(D).length,8);
for(const [name,r] of Object.entries(D)){
 assert.equal(r.reference.length,20);assert.equal(r.bonds.length,43);
 assert.equal(r.frames[0].tick,0);assert.equal(r.frames.at(-1).tick,1000);
 let last=-1;
 for(const p of r.frames){
  assert.ok(p.tick>last);last=p.tick;
  assert.equal(p.x.length,20);assert.equal(p.active.length,43);assert.equal(p.strains.length,43);
  assert.equal(p.intact,p.active.filter(Boolean).length);
 }
 assert.equal(Object.values(r.summary.signature_counts).reduce((a,b)=>a+b,0),1001);
 assert.equal(Object.values(r.adjacency).reduce((a,b)=>a+b,0),1000);
}
assert.equal(D.pulse_brittle.frames.at(-1).intact,28);
assert.equal(D.pulse_brittle.frames.reduce((n,p)=>n+p.broken.length,0),15);
assert.equal(D.kick_cut.summary.max_right_rms_speed,0);
assert.equal(D.kick_reverse_cut.summary.max_left_rms_speed,0);
console.log('Offline data checks passed.');
