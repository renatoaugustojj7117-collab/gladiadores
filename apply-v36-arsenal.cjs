'use strict';
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
// Game tuning only. Keep the original three network IDs and the existing AWM ID.
const catalog=[
{name:'MP40',mag:30,rate:.11,body:21,head:52,range:42,spread:.018,reload:1.45,reserve:120,length:.79,cost:200},
{name:'M1887',mag:2,rate:.62,body:67,head:128,range:18,spread:.027,reload:1.1,reserve:20,length:.99,cost:300,short:true},
{name:'DESERT EAGLE',mag:12,rate:.30,body:28,head:74,range:35,spread:.012,reload:1.45,reserve:60,length:.39,cost:0,pistol:true},
{name:'AWM',mag:5,rate:1.35,body:88,head:220,range:105,spread:.003,reload:2.2,reserve:15,length:1.48,cost:450},
{name:'UMP',mag:30,rate:.12,body:23,head:54,range:46,spread:.015,reload:1.55,reserve:120,length:.82,cost:220},
{name:'AK',mag:30,rate:.15,body:29,head:68,range:65,spread:.022,reload:1.85,reserve:90,length:1.05,cost:350},
{name:'SCAR',mag:30,rate:.14,body:26,head:62,range:60,spread:.013,reload:1.7,reserve:90,length:1.04,cost:350},
{name:'M1014',mag:6,rate:.42,body:48,head:92,range:22,spread:.030,reload:1.9,reserve:24,length:1.03,cost:350,short:true}
];
function one(s,a,b){assert.equal(s.split(a).length,2,'Unexpected anchor: '+a.slice(0,130));return s.replace(a,b)}
function all(s,a,b,n){assert.equal(s.split(a).length-1,n,'Unexpected count: '+a);return s.split(a).join(b)}
function client(s){
 let m=s.match(/const weapons=\[[^\n]*?\];let goal=5;/);assert(m);s=one(s,m[0],'const weapons='+JSON.stringify(catalog)+';let goal=5;');
 s=all(s,'roundOwned=[false,false,true]','roundOwned=weapons.map((_,i)=>i===2)',2);
 s=one(s,'reserve=[120,20,60];','reserve=weapons.map(w=>w.reserve);');
 s=one(s,'length=[.79,.99,.39,1.48][id]','length=weapons[id].length');
 s=one(s,'reloadT=weapon===1?1.1:1.45;','reloadT=weapons[weapon].reload;');
 s=one(s,'if(weapon===1&&hit.t>11)','if(w.short&&hit.t>11)');
 s=one(s,'g.id===2?.025:.19','weapons[g.id].pistol?.025:.19');
 s=one(s,'<button id="w3" hidden>5<br>AWM</button>','<button id="w3" hidden>5<br>AWM</button>'+catalog.slice(4).map((w,i)=>'<button id="w'+(i+4)+'" hidden>'+(i+6)+'<br>'+w.name+'</button>').join(''));
 s=one(s,"$('w3').hidden=!brActive;for(let i=0;i<4;i++)","for(let i=3;i<weapons.length;i++)$('w'+i).hidden=!roundOwned[i];for(let i=0;i<weapons.length;i++)");
 s=one(s,"for(let i=0;i<4;i++)$('w'+i).onclick=()=>switchWeapon(i);","for(let i=0;i<weapons.length;i++)$('w'+i).onclick=()=>switchWeapon(i);for(let i=3;i<weapons.length;i++)tap('w'+i,()=>switchWeapon(i));");
 s=one(s,"if(e.code==='Digit5'&&brActive)switchWeapon(3)","if(/^Digit[5-9]$/.test(e.code))switchWeapon(+e.code.slice(-1)-2)");
 s=one(s,'<button id="shopClose">FECHAR</button></div><small>','<button id="shopClose">FECHAR</button></div><div class="buyRow jtExtraBuy">'+catalog.slice(3).map((w,i)=>'<button id="jtBuy'+(i+3)+'">'+w.name+' · '+w.cost+'</button>').join('')+'</div><small>');
 s=one(s,"$('buySG').textContent=roundOwned[1]?'M1887 ✓':'M1887 · 300';}","$('buySG').textContent=roundOwned[1]?'M1887 ✓':'M1887 · 300';$('buySMG').textContent=roundOwned[0]?'MP40 ✓':'MP40 · 200';for(let i=3;i<weapons.length;i++){const b=$('jtBuy'+i);b.disabled=!!roundOwned[i]||roundCash<weapons[i].cost;b.textContent=weapons[i].name+(roundOwned[i]?' ✓':' · '+weapons[i].cost);}}");
 s=one(s,"function buyRoundItem(i){","function jtBuyWeapon(i){if(state!=='play'||!prepActive()||!weapons[i]||roundOwned[i]||roundCash<weapons[i].cost)return;roundCash-=weapons[i].cost;roundOwned[i]=true;weapon=i;reloadT=0;updateHUD();}\nfunction buyRoundItem(i){");
 s=one(s,"$('buyGel').onclick=()=>buyRoundItem(3);","$('buyGel').onclick=()=>buyRoundItem(3);for(let i=3;i<weapons.length;i++)$('jtBuy'+i).onclick=()=>jtBuyWeapon(i);");
 s=one(s,"if(id===0){p(0,-.08,.25","if(id>=4){const trim=id===5?wood:id===6?[.58,.48,.31]:metal;p(0,.08,-.28,.15,.16,.43,trim);p(0,.07,.39,.17,.14,.35,trim);if(id===7){p(0,-.005,.50,.11,.085,.52,metal);p(0,.13,.56,.12,.04,.36,accent)}else{p(0,-.09,.24,.105,.25,.15,dark);p(0,.19,.16,.09,.06,.28,accent);}return;}if(id===0){p(0,-.08,.25");
 m=s.match(/const weaponSilhouettes=(\[[^\n]*?\]);let lastArt=-1;/);assert(m);const shapes=vm.runInNewContext(m[1]);shapes.push(shapes[0],shapes[0],shapes[0],shapes[1]);s=one(s,m[0],'const weaponSilhouettes='+JSON.stringify(shapes)+';let lastArt=-1;');
 s=one(s,'</head>','<style>#weapons{flex-wrap:wrap}#weapons button[hidden]{display:none!important}.jtExtraBuy{flex-wrap:wrap;margin-top:5px}.jtExtraBuy button{font-size:11px;padding:5px 8px}</style></head>');
 return s;
}
function online(s){s=one(s,'roundOwned=[true,true,true,false];','roundOwned=weapons.map(()=>true);');s=one(s,'reloadT=weapon===1?1.1:1.45;','reloadT=weapons[weapon].reload;');return s;}
function server(s){
 const m=s.match(/const guns=\[[^\n]*?\];/);assert(m);s=one(s,m[0],'const guns='+JSON.stringify(catalog.map(w=>({...w,rate:Math.round(w.rate*1000),reload:Math.round(w.reload*1000)})))+';');
 s=one(s,'ammo:[30,2,12],reserve:[120,20,60]','ammo:guns.map(g=>g.mag),reserve:guns.map(g=>g.reserve)');
 s=one(s,'p.arm=clamp(Math.floor(num(b.arm,2)),0,2)','p.arm=clamp(Math.floor(num(b.arm,2)),0,guns.length-1)');
 s=one(s,'p.reloadAt=now+(k===1?1100:1450)','p.reloadAt=now+g.reload');
 s=one(s,'if(k===1&&t>11)','if(g.short&&t>11)');
 return s;
}
const root='v35-online/',rawH=fs.readFileSync(root+'index.html','utf8'),rawO=fs.readFileSync(root+'online.js','utf8'),rawL=fs.readFileSync(root+'legacy-server.cjs','utf8');
const expectedClient='const weapons='+JSON.stringify(catalog)+';let goal=5;';
const expectedServer='const guns='+JSON.stringify(catalog.map(w=>({...w,rate:Math.round(w.rate*1000),reload:Math.round(w.reload*1000)})))+';';
const expanded=[rawH.includes(expectedClient),rawO.includes('roundOwned=weapons.map(()=>true);'),rawL.includes(expectedServer)];
assert(expanded.every(Boolean)||expanded.every(x=>!x),'Mixed arsenal state: refusing partial migration');
const h=expanded[0]?rawH:client(rawH),o=expanded[0]?rawO:online(rawO),l=expanded[0]?rawL:server(rawL);
assert(h.includes(expectedClient)&&l.includes(expectedServer));
assert(o.includes('roundOwned=weapons.map(()=>true);')&&o.includes('reloadT=weapons[weapon].reload;'));
assert(l.includes('ammo:guns.map(g=>g.mag),reserve:guns.map(g=>g.reserve)')&&l.includes('0,guns.length-1)'));
assert(h.includes('function jtBuyWeapon(i)')&&h.includes('length=weapons[id].length'));
for(const m of h.matchAll(/<script(?:\s[^>]*)?>([\s\S]*?)<\/script>/gi))if(m[1].trim())new vm.Script(m[1]);new vm.Script(o);new vm.Script(l);
const serverGuns=JSON.parse(l.match(/const guns=(\[[^\n]*?\]);/)[1]);
assert.equal(serverGuns.length,8);for(let i=0;i<8;i++){assert.equal(serverGuns[i].name,catalog[i].name);assert.equal(serverGuns[i].mag,catalog[i].mag);assert.equal(serverGuns[i].rate,Math.round(catalog[i].rate*1000));assert(h.includes('id="w'+i+'"'));}
assert(!h.includes('length=[.79,.99,.39,1.48][id]'));
fs.writeFileSync(root+'index.html',h);fs.writeFileSync(root+'online.js',o);fs.writeFileSync(root+'legacy-server.cjs',l);
console.log('PASS: eight synchronized weapon slots, shop prices, ammo arrays and script syntax');
