'use strict';
const assert=require('node:assert/strict'),{WebSocket}=require('ws');
const origin=process.env.TEST_ORIGIN||'http://127.0.0.1:18974',sleep=ms=>new Promise(r=>setTimeout(r,ms));
const caps={duelMapVersion:'duel_maps_v1',mapVersions:['ferro_v1','terminal_v1'],teamVersion:'cs4_v1'};
async function post(a,b,status=200){const r=await fetch(origin+'/api/room/'+a,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(b)}),j=await r.json();assert.equal(r.status,status,JSON.stringify(j));return j;}
async function socket(){const w=new WebSocket(origin.replace('http','ws')+'/x1socket',{origin});await new Promise((r,j)=>{w.once('open',r);w.once('error',j)});let id=0;const pend=new Map();w.on('message',raw=>{const m=JSON.parse(raw),p=pend.get(m.id);if(!p)return;pend.delete(m.id);clearTimeout(p.timer);m.error?p.reject(Error(m.error)):p.resolve(m.data)});return{w,poll(body){return new Promise((resolve,reject)=>{const n=++id,timer=setTimeout(()=>reject(Error('timeout')),5000);pend.set(n,{resolve,reject,timer});w.send(JSON.stringify({id:n,body}));})}}}
async function compatibility(){
 const old=await post('create',{mode:'duel',mapVersion:'ferro_v1',name:'QA legacy'});assert.equal(old.mapId,'coliseu');let j=await post('join',{code:old.code,name:'legacy peer'});assert.equal(j.mapId,'coliseu');await post('leave',{code:old.code,token:old.token});
 const standard=await post('create',{...caps,mode:'duel',mapVersion:'coliseu',name:'QA standard'});assert.equal(standard.mapId,'coliseu');j=await post('join',{code:standard.code,name:'legacy peer'});assert.equal(j.side,1);await post('leave',{code:standard.code,token:standard.token});
 await post('create',{...caps,mode:'duel',mapVersion:'terminal_v1',name:'QA invalid'},409);
 await post('create',{...caps,mode:'duel',mapVersion:'invalid',name:'QA invalid'},409);
 await post('create',{...caps,mode:'duel',name:'QA no arena'},409);
 const x=await post('create',{mode:'x1',mapVersion:'ferro_v1',name:'QA X1'});assert.equal(x.mapId,'ferro_v1');await post('leave',{code:x.code,token:x.token});
 const cs=await post('create',{...caps,mode:'cs4',mapVersion:'terminal_v1',name:'QA four'});assert.equal(cs.mapId,'terminal_v1');await post('leave',{code:cs.code,token:cs.token});
 console.log('PASS default Coliseu compatible with old hosts and guests; invalid new arenas rejected; X1 and CS4 unchanged');
}
async function run(goal){
const clients=[],members=[],poses=Array(4).fill(0),acts=Array(4).fill(0),sp=[[-1.4,-18],[1.4,-18],[-1.4,18],[1.4,18]];let round=1,all;
const body=(i,p,actions=[])=>({code:members[i].code,token:members[i].token,round,poseSeq:++poses[i],pose:p,actions,mapVersion:'coliseu'});
const pose=(x,z,i,extra={})=>({x,y:0,z,angle:i<2?0:Math.PI,ground:0,crouch:false,run:false,pace:0,walk:0,skinId:'classic',arm:3,...extra});
const poll=(i,p,a=[],http=false)=>http?post('poll',body(i,p,a)):clients[i].poll(body(i,p,a));
const fire=(i,x,z,d,weapon=3)=>({type:'shot',seq:++acts[i],round,weapon,o:[x,1.76,z],d,stamp:Math.round(performance.now())});
try{
 const h=await post('create',{...caps,mode:'duel',mapVersion:'ferro_v1',name:'QA0',goal});members.push(h);assert.equal(h.mapId,'ferro_v1');assert.equal(h.capacity,4);
 // Older clients already advertise ferro_v1 in CS4; the dedicated 2v2 capability must reject them BEFORE reserving a slot.
 await post('join',{code:h.code,name:'Old',mapVersion:'ferro_v1',mapVersions:['ferro_v1','terminal_v1'],teamVersion:'cs4_v1'},409);
 await post('join',{code:h.code,name:'Missing map',duelMapVersion:'duel_maps_v1',mapVersion:'coliseu'},409);
 for(let i=1;i<4;i++){const m=await post('join',{...caps,code:h.code,name:'QA'+i,mapVersion:'coliseu'});members.push(m);assert.equal(m.mapId,'ferro_v1');assert.equal(m.side,i);assert.equal(m.team,i<2?0:1);assert.equal(m.phase,i===3?'play':'waiting');}
 await post('join',{...caps,code:h.code,name:'fifth'},409);
 for(let i=0;i<4;i++)clients.push(await socket());
 all=await Promise.all(sp.map(([x,z],i)=>poll(i,pose(x,z,i))));
 assert(all.every(s=>s.mapId==='ferro_v1'&&s.players.length===4&&s.players.every(p=>!('token'in p)&&!('matchStats'in p)&&!('shotReceipts'in p))));
 assert.deepEqual(all[0].players.map(p=>[p.x,p.z]),sp);
 let a=await poll(0,pose(...sp[0],0),[fire(0,...sp[0],[1,0,0],2)]);assert.equal(a.shotReceipts.at(-1).reason,'protected');assert.equal(a.players[0].ammo[2],12);
 clients[3].w.terminate();assert.equal((await poll(3,pose(...sp[3],3),[],true)).side,3);clients[3]=await socket();assert.equal((await poll(3,pose(...sp[3],3))).mapId,'ferro_v1');
 let now=Date.now(),ticks=0,lat=[];
 while(all[0].age<15.1){const t=Date.now();all=await Promise.all(sp.map(([x,z],i)=>poll(i,pose(x,z,i))));lat.push(Date.now()-t);ticks++;await sleep(Math.max(0,100-(Date.now()-t)));}
 a=await poll(0,pose(...sp[0],0),[fire(0,...sp[0],[1,0,0],2)]);assert.equal(a.shotReceipts.at(-1).reason,'friendly');assert.equal(a.players[1].hp,200);
 console.log('PASS four WS clients, immutable Ferro despite conflicting poll mapVersion, prep, no fifth, HTTP reconnect, friendly:',ticks,'ticks average batch',Math.round(lat.reduce((x,y)=>x+y,0)/lat.length),'ms');
 // Existing virtual map collision: central spawn cover stops player 1; flanks are passable on both teams.
 for(let n=0;n<52;n++){const vals=sp.map(([x,z],i)=>i===1?pose(x,Math.min(0,z+(n+1)*.55),i,{pace:1,run:true}):pose(Math.min(15,x+(n+1)*.55),Math.sign(z)*Math.max(4,18-Math.max(0,n-31)*.68),i,{pace:1,run:true}));all=await Promise.all(vals.map((p,i)=>poll(i,p)));await sleep(100);}
 let snap=all[0];assert(snap.players[1].z<-14.9&&snap.players[1].z>-16.2,JSON.stringify(snap.players[1]));assert(snap.players[0].x>14.5&&snap.players[0].z>-5.1);assert(snap.players.slice(2).every(p=>p.x>14.5&&p.z<5.1));
 const cover=fire(1,snap.players[1].x,snap.players[1].z,[0,0,1],2);cover.o[1]=1.1;let v=await poll(1,pose(snap.players[1].x,snap.players[1].z,1),[cover]);assert.equal(v.shotReceipts.at(-1).reason,'wall');
 let position=pose(snap.players[0].x,snap.players[0].z,0);
 for(let k=0;k<2;k++){
  let target=snap.players.slice(2).find(p=>p.hp>0);assert(target);let dx=target.x-position.x,dz=target.z-position.z;const d=Math.hypot(dx,dz);const f=fire(0,position.x,position.z,[dx/d,0,dz/d]);snap=await poll(0,position,[f]);assert.equal(snap.shotReceipts.at(-1).reason,'hit');assert.equal(snap.players.slice(2).filter(p=>p.hp<=0).length,k+1);
  const dup=await poll(0,position,[f]);assert.equal(dup.players[0].ammo[3],4-k);assert.equal(dup.shotReceipts.filter(r=>r.seq===f.seq).length,1);snap=dup;assert.equal(snap.score[0],k===1?1:0);if(k===0){assert.equal(snap.phase,'play');await sleep(1050);}
 }
 assert.equal(snap.matchStats.kills,2);assert.equal(snap.matchStats.hits,2);assert.equal((await poll(1,null)).matchStats.kills,0);
 if(goal===1){assert.equal(snap.phase,'done');await post('leave',{code:h.code,token:h.token});assert.equal((await poll(3,null)).phase,'done');}
 else{assert.equal(snap.phase,'round');await sleep(3200);round=2;const res=await Promise.all(clients.map((_,i)=>poll(i,null)));assert(res.every(s=>s.mapId==='ferro_v1'&&s.phase==='play'&&s.round===2&&s.score[0]===1&&s.players.every(p=>p.hp===200)&&s.shotReceipts.length===0));assert.equal(res[0].matchStats.kills,2);await post('leave',{code:h.code,token:h.token});assert.equal((await poll(3,null)).phase,'abandoned');}
 console.log('PASS Ferro collision, both flanks, private stats, ACK dedup, round/final outcome, room map preserved');
}finally{for(const c of clients)c.w.terminate();for(const m of members)await post('leave',{code:m.code,token:m.token}).catch(()=>{});}
}
(async()=>{await compatibility();await run(3);await run(1)})().catch(e=>{console.error(e);process.exitCode=1});
