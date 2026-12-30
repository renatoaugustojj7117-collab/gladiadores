'use strict';
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const skin={id:'jt_sorriso',name:'SORRISO SANGRENTO',cost:1000,currency:'diamonds',origin:'shop',c:[.88,.04,.31],suit:'#d91b55',pants:'#a91441',accent:'#ffb82e',hair:'#d9c7cf',face:'#f1dadd',style:'sorriso',shape:[1.04,1.10,1.02,1.08]};
function patch(s){
 const sub=(a,b)=>{assert.equal(s.split(a).length,2,'Unexpected base: '+a.slice(0,100));s=s.replace(a,b)};
 if(s.includes('"id":"jt_sorriso"'))return s;
 const match=s.match(/const jtReferenceCollection=(\[[^\n]*\]);/);assert(match);
 const list=JSON.parse(match[1]);list.push(skin);
 sub(match[0],'const jtReferenceCollection='+JSON.stringify(list)+';');
 const head="if(s.style==='eclipse'){poly([[0,0],[1,0],[.92,.8],[.5,1],[.08,.8]],'#15101c');";
 sub(head,"if(s.style==='sorriso'){poly([[0,0],[1,0],[1,.26],[.76,.18],[.56,.30],[.28,.18],[0,.34]],s.hair);poly([[.55,0],[.74,0],[.66,.26],[.53,.19]],'#ed2367');for(const x of [.22,.61]){poly([[x,.40],[x+.17,.37],[x+.17,.44],[x,.47]],'#39202c');rect(x+.06,.46,.09,.035,'#34222b');c.save();c.translate(x+.08,.61);c.rotate(Math.PI/4);rect(-.085,-.022,.17,.044,'#c01450');rect(-.022,-.085,.044,.17,'#c01450');c.restore();}c.beginPath();c.arc(.5,.57,.077,0,Math.PI*2);c.fillStyle='#d31a4c';c.fill();c.beginPath();c.moveTo(.29,.73);c.quadraticCurveTo(.5,.88,.71,.73);c.strokeStyle='#ae1642';c.lineWidth=.055;c.stroke();}else "+head);
 sub("if(torso&&f<4){poly(","if(s.style==='sorriso'&&(torso||arm||leg)&&f<4){for(let u=.06;u<1;u+=.13)rect(u,0,.015,1,'#800b32');if(torso){poly([[.24,0],[.76,0],[.50,.57]],'#f0e5e9');poly([[.22,0],[.40,.04],[.50,.57],[.17,.34]],'#b20e3c');poly([[.78,0],[.60,.04],[.50,.57],[.83,.34]],'#b20e3c');poly([[.34,.10],[.5,.19],[.66,.10],[.66,.26],[.5,.20],[.34,.26]],'#25232d');for(const v of [.59,.72,.85]){c.beginPath();c.arc(.5,v,.036,0,Math.PI*2);c.fillStyle=s.accent;c.fill();}c.beginPath();c.arc(.73,.25,.078,0,Math.PI*2);c.fillStyle='#ffc129';c.fill();c.beginPath();c.arc(.73,.25,.032,0,Math.PI*2);c.fillStyle='#714328';c.fill();}if(arm){rect(0,.83,1,.05,'#e7d8df');rect(0,.88,1,.12,s.face);}if(leg){rect(0,.82,1,.18,'#331323');rect(0,.96,1,.04,'#e52a62');}}if(s.style!=='sorriso'&&torso&&f<4){poly(");
 sub("if(arm&&f<4){rect(.13,0,.11,.75,s.accent);","if(s.style!=='sorriso'&&arm&&f<4){rect(.13,0,.11,.75,s.accent);");
 sub("if(leg&&f<4){rect(.12,0,.12,.80,s.accent);","if(s.style!=='sorriso'&&leg&&f<4){rect(.12,0,.12,.80,s.accent);");
 sub("else if(s.style==='morrow'){for(const [x,y,z,w]","else if(s.style==='morrow'||s.style==='sorriso'){for(const [x,y,z,w]");
 return s;
}
assert.equal(skin.cost,1000);assert.equal(skin.currency,'diamonds');
if(process.argv.includes('--apply')){const f='v35-online/index.html',s=patch(fs.readFileSync(f,'utf8'));assert.equal(patch(s),s);for(const m of s.matchAll(/<script(?:\s[^>]*)?>([\s\S]*?)<\/script>/gi))if(m[1].trim())new vm.Script(m[1]);fs.writeFileSync(f,s);console.log('PASS: Sorriso Sangrento catalog, price and inline JavaScript syntax');}
