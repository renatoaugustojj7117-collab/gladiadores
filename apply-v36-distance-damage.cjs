'use strict';
// V36 distance damage: apply to the extracted production ZIP, never to the old public/index.html.
// Run after extraction: node apply-v36-distance-damage.cjs --apply
// Then run npm run check and npm run test:x1 inside v35-online before rebuilding the ZIP.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
function distanceDamageV36(base,distance,range,weapon){if(!Number.isFinite(base)||base<=0)return 0;if(!Number.isFinite(distance)||!Number.isFinite(range)||range<=0||distance<0||distance>=range)return 0;const start=Math.min(range*.8,weapon===1?11:Math.max(10,range*.35));const t=Math.max(0,Math.min(1,(distance-start)/(range-start)));return Math.max(1,Math.floor(base*(1-t*(weapon===1?.65:.35))));}
const rules=[
 ['index.html',"if(weapon===1&&hit.t>11)damage=Math.floor(damage*.65);",'damage=('+distanceDamageV36.toString()+')(damage,hit.t,w.range,weapon);'],
 ['legacy-server.cjs',"if(k===1&&t>11)damage=Math.floor(damage*.65);",'damage=('+distanceDamageV36.toString()+')(damage,t,g.range,k);']
];
function patch(source,old,next){if(source.includes(next)){assert(!source.includes(old),'Mixed old/new code');return source;}assert.equal(source.split(old).length,2,'Unexpected base: '+old);return source.replace(old,next);}
for(const [weapon,range] of [[0,65],[1,35],[2,45]]){let last=100;for(let d=0;d<range;d+=.25){const value=distanceDamageV36(100,d,range,weapon);assert(Number.isInteger(value)&&value>=1&&value<=last);last=value;}assert.equal(distanceDamageV36(100,0,range,weapon),100);assert.equal(distanceDamageV36(100,range,range,weapon),0);assert(distanceDamageV36(100,range*.9,range,weapon)<100);}
assert.equal(distanceDamageV36(100,NaN,50,0),0);
for(const [,old,next] of rules){assert.equal(patch(patch(old,old,next),old,next),next);assert.throws(()=>patch('wrong base',old,next));}
console.log('V36 distance damage unit checks passed');
if(process.argv.includes('--apply')){const updates=rules.map(([file,old,next])=>{const target=path.join(__dirname,'v35-online',file);return [target,patch(fs.readFileSync(target,'utf8'),old,next)];});for(const [target,updated] of updates){fs.writeFileSync(target,updated);console.log('Patched '+target);}}
