'use strict';
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),path=require('node:path');
const root=process.argv[2]||'v35-online',p=n=>path.join(root,n);
let o=fs.readFileSync(p('online.js'),'utf8'),l=fs.readFileSync(p('legacy-server.cjs'),'utf8'),sv=fs.readFileSync(p('server.cjs'),'utf8');
function one(s,a,b){assert.equal(s.split(a).length,2,'anchor '+a.slice(0,145));return s.replace(a,b)}
// Server-authoritative receipts; no account changes. Catch-up only for two
// closely queued fictional game shots, bounded by server clock and cadence.
l=one(l,'emoteUntil:0,lastFire:0,ammo:','emoteUntil:0,lastFire:0,shotReceipts:[],ammo:');
const start=l.indexOf('function action(r,p,a){'),end=l.indexOf('function snapshot(r,p){',start);assert(start>=0&&end>start);
const action=`function shotReceipt(r,p,a,ok,reason,damage=0,head=false){
 const rec={seq:a.seq,round:a.round,ok,reason,damage,head,at:Date.now()};if(!Array.isArray(p.shotReceipts))p.shotReceipts=[];p.shotReceipts.push(rec);if(p.shotReceipts.length>40)p.shotReceipts.shift();return rec;
}
function shotBatchTimes(actions,p,now){
 // Give at most 145ms credit only to newly received adjacent shots of the
 // same equipped game weapon. Never derive server time from a client clock.
 const times=new Map(),fresh=actions.filter(a=>a&&a.type==='shot'&&Number.isSafeInteger(a.seq)&&a.seq>p.lastSeq&&Number.isSafeInteger(a.stamp)&&a.stamp>=0&&a.stamp<1e12);
 if(fresh.length<2)return times;
 const last=fresh[fresh.length-1],prev=fresh[fresh.length-2],g=guns[Math.floor(num(last.weapon,-1))];
 const gap=last.stamp-prev.stamp;
 if(!g||last.weapon!==prev.weapon||last.seq!==prev.seq+1||last.round!==prev.round||gap<g.rate*.75||gap>145)return times;
 // No older batch is replayed and no extra time is credited.
 times.set(prev.seq,now-gap);times.set(last.seq,now);return times;
}
function action(r,p,a,fireAt){
 if(!a||!Number.isSafeInteger(a.seq)||a.seq<=p.lastSeq)return;
 p.lastSeq=a.seq;const shot=a.type==='shot',deny=reason=>{if(shot)shotReceipt(r,p,a,false,reason)};
 if(a.round!==r.round||r.phase!=='play'){deny('round');return}
 const now=Date.now();if(now-r.start<15000||p.hp<=0){deny('protected');return}
 let i=r.players.indexOf(p),q=r.players[1-i];if(['heal','gel','reload','shot'].includes(a.type)){p.emoteId=0;p.emoteUntil=0;}
 if(a.type==='heal'&&p.meds>0&&p.hp<200){p.meds--;p.hp=Math.min(200,p.hp+65)}
 if(a.type==='gel'&&p.gels>0){let x=p.x+Math.sin(p.angle)*3.8,z=p.z+Math.cos(p.angle)*3.8,w={id:random().slice(0,12),x,z,y:0,rot:p.angle,hp:260,expires:now+30000,side:i};if(Math.abs(x)<13.8&&Math.abs(z)<20&&gelParts(w).every(b=>clearAt(p,b.x,b.z,b.y,r))){r.walls.push(w);p.gels--}}
 let k=Math.floor(num(a.weapon,-1)),g=guns[k];if(!g){deny('weapon');return}
 if(p.reloadAt&&now>=p.reloadAt){let j=p.reloadGun,n=Math.min(guns[j].mag-p.ammo[j],p.reserve[j]);p.ammo[j]+=n;p.reserve[j]-=n;p.reloadAt=0}
 if(a.type==='reload'&&!p.reloadAt){p.reloadGun=k;p.reloadAt=now+g.reload;return}
 if(!shot)return;
 if(p.reloadAt){deny('reload');return}
 const effective=clamp(num(fireAt,now),now-145,now);
 if(effective-p.lastFire<g.rate*.75){deny('cadence');return}
 if(p.ammo[k]<=0){deny('ammo');return}
 let o=a.o,d=a.d;if(!Array.isArray(o)||!Array.isArray(d)||o.length!==3||d.length!==3||![...o,...d].every(Number.isFinite)||Math.hypot(o[0]-p.x,o[1]-p.y-1,o[2]-p.z)>2.5){deny('origin');return}
 let len=Math.hypot(...d);if(len<.9||len>1.1){deny('direction');return}d=d.map(x=>x/len);p.lastFire=effective;p.ammo[k]--;
 let height=q.crouch?1.45:2,body=ray(o,d,{x:q.x,z:q.z,y:q.y,w:.8,d:.65,h:height-.5}),head=ray(o,d,{x:q.x,z:q.z,y:q.y+height-.5,w:.5,d:.5,h:.5}),t=Math.min(body,head),wall=Math.min(...map.map(b=>ray(o,d,b))),hitWall=null;
 for(const w of r.walls){let t2=Math.min(...gelParts(w).map(b=>ray(o,d,b)));if(t2<wall){wall=t2;hitWall=w}}
 let range=Math.min(t,wall,g.range);r.event={id:random().slice(0,12),side:i,o,d,length:range,damage:0,head:false};r.events.push(r.event);if(r.events.length>24)r.events.shift();
 if(hitWall&&wall<=t&&wall<g.range){hitWall.hp-=g.body;shotReceipt(r,p,a,true,'wall');return}
 if(t<wall&&t<g.range&&q.hp>0){let damage=head<body?g.head:g.body;if(g.short&&t>11)damage=Math.floor(damage*.65);q.hp=Math.max(0,q.hp-damage);r.event.damage=damage;r.event.head=head<body;shotReceipt(r,p,a,true,'hit',damage,head<body);if(q.hp<=0)end(r,i)}
 else shotReceipt(r,p,a,true,wall<g.range?'wall':'miss');
}
`;
l=l.slice(0,start)+action+l.slice(end);
l=one(l,'reloadAt,reloadGun,emoteUntil,...p})','reloadAt,reloadGun,emoteUntil,shotReceipts,...p})');
l=one(l,'ack:p.lastSeq}}','ack:p.lastSeq,shotReceipts:p.shotReceipts||[]}}');
l=one(l,"for(let a of (Array.isArray(b.actions)?b.actions.slice(0,40):[]))action(r,p,a);return snapshot(r,p)","const actions=Array.isArray(b.actions)?b.actions.slice(0,40):[],batchNow=Date.now(),times=shotBatchTimes(actions,p,batchNow);for(let a of actions)action(r,p,a,times.get(a?.seq));return snapshot(r,p)");
// Client: bounded WebSocket connection attempts, preserve room during a real
// temporary outage; never build up shots during disconnection; display ACK.
o=one(o,'let jtWs=null,jtWsRetry=0,jtWsId=0,jtWsPending=new Map();','let jtWs=null,jtWsRetry=0,jtWsId=0,jtWsPending=new Map(),jtWsOpeningTimer=null,jtReceiptSeq=0,jtReceiptAt=0,jtReceiptText="",jtReceiptColor="#c4dff1";');
o=one(o,'const ws=jtWs;jtWs=null;jtWsRetry=retry?performance.now()+1800:0;','const ws=jtWs;jtWs=null;clearTimeout(jtWsOpeningTimer);jtWsOpeningTimer=null;jtWsRetry=retry?performance.now()+1800:0;');
o=one(o,'jtWs=ws;\n  ws.addEventListener(\'message\'','jtWs=ws;\n  jtWsOpeningTimer=setTimeout(()=>{if(jtWs===ws&&ws.readyState!==WebSocket.OPEN)jtWsClose()},4200);\n  ws.addEventListener(\'open\',()=>{if(jtWs===ws){clearTimeout(jtWsOpeningTimer);jtWsOpeningTimer=null}});\n  ws.addEventListener(\'message\'');
const helper=`function jtConnected(){return performance.now()-lastOK<1250&&pending.length<24;}
function jtReceiptReset(){jtReceiptSeq=0;jtReceiptAt=0;jtReceiptText='';jtReceiptColor='#c4dff1';}
function jtReadReceipts(s){if(!Array.isArray(s.shotReceipts))return;for(const q of s.shotReceipts){if(!q||q.round!==roundId||!Number.isSafeInteger(q.seq)||q.seq<=jtReceiptSeq)continue;jtReceiptSeq=q.seq;jtReceiptAt=performance.now();if(q.ok){jtReceiptText=q.reason==='hit'?(q.head?'HEADSHOT ': 'ACERTO +')+q.damage:q.reason==='wall'?'TIRO NA COBERTURA':'TIRO CONFIRMADO';jtReceiptColor=q.damage?'#8ff6ad':'#d7eaff';}else{const names={reload:'RECARREGANDO',cadence:'CADÊNCIA',ammo:'SEM MUNIÇÃO',origin:'POSIÇÃO DESATUALIZADA',direction:'DIREÇÃO',protected:'PROTEÇÃO',round:'ROUND ENCERRADO',weapon:'ARMA INVÁLIDA'};jtReceiptText='TIRO NÃO REGISTRADO · '+(names[q.reason]||'SERVIDOR');jtReceiptColor='#ffc08a';}}}
function jtShotHud(){const el=$('jtShotStatus');if(!el)return;const shots=pending.filter(a=>a.type==='shot'),stale=performance.now()-lastOK>1250;let label='',col='#b9d7eb';if(stale){label='CONEXÃO INSTÁVEL · AGUARDE';col='#ffae85'}else if(shots.length){label='CONFIRMANDO '+shots.length+' TIRO'+(shots.length===1?'':'S');col='#ffe28a'}else if(performance.now()-jtReceiptAt<1500&&jtReceiptText){label=jtReceiptText;col=jtReceiptColor;}el.hidden=!label;if(el.textContent!==label)el.textContent=label;if(el.style.color!==col)el.style.color=col;}
`;
o=one(o,'const online=()=>!!session&&roundId>0;',helper+'\nconst online=()=>!!session&&roundId>0;');
o=one(o,"function startRound(s){lastEvent='';pending=[];","function startRound(s){jtReceiptReset();lastEvent='';pending=[];");
o=one(o,"el.textContent='PING —';}","el.textContent='PING —';let shot=$('jtShotStatus');if(!shot){shot=document.createElement('div');shot.id='jtShotStatus';shot.hidden=true;shot.style.cssText='position:absolute;top:76px;left:50%;transform:translateX(-50%);z-index:10;background:#101923dd;padding:5px 8px;border-radius:5px;font:bold 10px Arial;pointer-events:none;max-width:72vw;text-align:center';$('hud').append(shot);}jtShotHud();}");
o=one(o,"session=null;jtWsClose(false);clearInterval(timer);","session=null;inFlight=0;jtWsClose(false);clearInterval(timer);");
o=one(o,'$("jtPing")?.remove();SPAWN_Z=-18;','$("jtPing")?.remove();$("jtShotStatus")?.remove();jtReceiptReset();SPAWN_Z=-18;');
o=one(o,"session={code:s.code,token:s.token,side:s.side};","session={code:s.code,token:s.token,side:s.side};inFlight=0;ping=0;jtReceiptReset();");
o=one(o,"pending=pending.filter(a=>a.seq>s.ack);ammo=me.ammo.slice();","pending=pending.filter(a=>a.seq>s.ack);jtReadReceipts(s);jtShotHud();ammo=me.ammo.slice();");
o=one(o,"performance.now()-lastOK>25000","performance.now()-lastOK>85000");
o=one(o,"action('shot',{weapon,o,d});","action('shot',{weapon,o,d,stamp:Math.round(performance.now())});jtShotHud();");
o=one(o,"if(state!=='play'||prepActive()||jtEmoteIsOpen()||player.emoteT>0||fireCD>0||reloadT>0||player.hp<=0)return;","if(state!=='play'||prepActive()||jtEmoteIsOpen()||player.emoteT>0||fireCD>0||reloadT>0||player.hp<=0||!jtConnected())return;");
o=one(o,"if(state!=='play'||prepActive()||reloadT>0||ammo[weapon]>=weapons[weapon].mag||reserve[weapon]<=0)return;","if(state!=='play'||prepActive()||reloadT>0||ammo[weapon]>=weapons[weapon].mag||reserve[weapon]<=0||!jtConnected())return;");
o=one(o,"if(state==='play'&&!prepActive()&&!player.emoteT&&gelCount>0)","if(state==='play'&&!prepActive()&&!player.emoteT&&gelCount>0&&jtConnected())");
o=one(o,"if(state==='play'&&!prepActive()&&medCount>0&&player.hp<200)","if(state==='play'&&!prepActive()&&medCount>0&&player.hp<200&&jtConnected())");
// Runtime patches intentionally preserved; change only their generated text.
sv=one(sv,"finally{inFlight--;if(dispatched&&session===active&&online()&&hasFreshAction())","finally{if(session===active)inFlight=Math.max(0,inFlight-1);if(dispatched&&session===active&&online()&&hasFreshAction())");
sv=one(sv,"if(jtNet)jtConnectionHud(jtNet);updateHUD()","if(jtNet)jtConnectionHud(jtNet);jtShotHud();updateHUD()");
sv=one(sv,"(age>1200?'':Math.round(ping)+' ms | ')+q[0]","(age>1200?'':Math.round(ping)+' ms | ')+q[0]+(jtWs&&jtWs.readyState===WebSocket.OPEN?' · WS':' · HTTP')");
new vm.Script(o);new vm.Script(l);new vm.Script(sv);fs.writeFileSync(p('online.js'),o);fs.writeFileSync(p('legacy-server.cjs'),l);fs.writeFileSync(p('server.cjs'),sv);console.log('PASS X1 bounded reconnect, server shot receipts, pacing and queue syntax');
