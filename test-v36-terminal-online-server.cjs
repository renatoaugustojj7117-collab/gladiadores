'use strict';
const assert=require('node:assert/strict'),{WebSocket}=require('ws');
const origin=process.env.TEST_ORIGIN||'http://127.0.0.1:18974',sleep=ms=>new Promise(r=>setTimeout(r,ms));
const versions={teamVersion:'cs4_v1',mapVersion:'terminal_v1'},joinVersions={teamVersion:'cs4_v1',mapVersion:'ferro_v1',mapVersions:['ferro_v1','terminal_v1']};
async function post(a,b,status=200){const r=await fetch(origin+'/api/room/'+a,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(b)}),j=await r.json();assert.equal(r.status,status,JSON.stringify(j));return j;}
async function socket(){const w=new WebSocket(origin.replace('http','ws')+'/x1socket',{origin});await new Promise((r,j)=>{w.once('open',r);w.once('error',j)});let id=0;const pending=new Map();w.on('message',raw=>{const m=JSON.parse(raw),p=pending.get(m.id);if(!p)return;pending.delete(m.id);clearTimeout(p.timer);m.error?p.reject(Error(m.error)):p.resolve(m.data)});return{w,poll(body){return new Promise((resolve,reject)=>{const n=++id,timer=setTimeout(()=>reject(Error('timeout')),5000);pending.set(n,{resolve,reject,timer});w.send(JSON.stringify({id:n,body}));})}}}
async function run(goal){const clients=[],members=[],seq=Array(8).fill(0),act=Array(8).fill(0);let round=1,snap;
const bodies=(i,pose,actions=[])=>({code:members[i].code,token:members[i].token,round,poseSeq:++seq[i],pose,actions});
const pose=(x,z,i,extra={})=>({x,y:0,z,angle:i<4?0:Math.PI,ground:0,crouch:false,run:false,pace:0,walk:0,skinId:'classic',arm:3,...extra});
const poll=(i,p,a=[],http=false)=>http?post('poll',bodies(i,p,a)):clients[i].poll(bodies(i,p,a));
const fire=(i,x,z,d,weapon=3)=>({type:'shot',seq:++act[i],round,weapon,o:[x,1.76,z],d,stamp:Math.round(performance.now())});
try{
 await post('create',{mode:'cs4',name:'QA old'},409);
 const start=await post('create',{...versions,mode:'cs4',name:'QA0',goal});members.push(start);assert.equal(start.capacity,8);assert.equal(start.mode,'cs4');assert.equal(start.mapId,'terminal_v1');
 await post('join',{code:start.code,name:'QA old',mapVersion:'ferro_v1'},409);await post('join',{code:start.code,name:'QA old team',mapVersion:'ferro_v1',teamVersion:'cs4_v1'},409);await post('create',{mode:'x1',mapVersion:'terminal_v1',name:'QA incompatible'},409);await post('create',{mode:'cs4',mapVersion:'unknown',teamVersion:'cs4_v1',name:'QA invalid'},409);
 for(let i=1;i<8;i++){const r=await post('join',{...joinVersions,code:start.code,name:'QA'+i});members.push(r);assert.equal(r.side,i);assert.equal(r.team,i<4?0:1);assert.equal(r.phase,i===7?'play':'waiting');assert.equal(r.capacity,8);assert.equal(r.mapId,'terminal_v1');}
 await post('join',{...joinVersions,code:start.code,name:'Ninth'},409);
 await post('poll',{code:start.code,token:'f'.repeat(48)},404);
 for(let i=0;i<8;i++)clients.push(await socket());
 const sp=[-2.1,-.7,.7,2.1,-2.1,-.7,.7,2.1].map((x,i)=>[x,i<4?-18:18]);
 let all=await Promise.all(sp.map(([x,z],i)=>poll(i,pose(x,z,i))));
 assert(all.every(s=>s.players.length===8&&s.players.every(p=>!('token' in p)&&!('matchStats' in p)&&!('shotReceipts' in p))));
 assert.equal(new Set(all[0].players.map(p=>p.x+','+p.z)).size,8);
 assert.deepEqual(all[0].players.map(p=>p.team),[0,0,0,0,1,1,1,1]);
 assert.equal(all[0].score.join(','),'0,0');
 let early=await poll(0,pose(-2.1,-18,0),[fire(0,-2.1,-18,[1,0,0],2)]);
 assert.equal(early.shotReceipts.at(-1).reason,'protected');assert.equal(early.players[0].ammo[2],12);
 clients[7].w.terminate();assert.equal((await poll(7,pose(2.1,18,7),[],true)).side,7);clients[7]=await socket();assert.equal((await poll(7,pose(2.1,18,7))).side,7);
 let v=await poll(1,pose(-.7,-18,1,{emoteId:6,emoteT:4.2}));assert.equal(v.players[1].emoteId,6);
 v=await poll(7,pose(2.1,18,7));assert.equal(v.players[1].emoteId,6);
 console.log('PASS eight independent WS clients, 4+4, new protocol, 9th blocked, eight unique spawns, private stats, prep, reconnection, emote');
 let now=Date.now();let rounds=0,latencies=[],bytes=[];
 // Real eight-way traffic throughout the remaining preparation, 100ms target cadence.
 while((all[0].age||0)<15.3){const t=Date.now();all=await Promise.all(sp.map(([x,z],i)=>poll(i,pose(x,z,i))));latencies.push(Date.now()-t);bytes.push(Buffer.byteLength(JSON.stringify(all[0])));rounds++;await sleep(Math.max(0,100-(Date.now()-t)));}
 console.log('PASS 8-client concurrent room traffic',rounds,'ticks mean batch ms',Math.round(latencies.reduce((a,b)=>a+b,0)/latencies.length),'snapshot max bytes',Math.max(...bytes));
 v=await poll(0,pose(-2.1,-18,0),[fire(0,-2.1,-18,[1,0,0],2)]);assert.equal(v.shotReceipts.at(-1).reason,'friendly');assert.equal(v.players[1].hp,200);
 // Traverse the virtual arena flanks under the normal server movement/collision rules.
 for(let n=0;n<60;n++){let vals=sp.map(([x,z],i)=>i===0||i>=4?pose(Math.min(15,x+(n+1)*.6),Math.sign(z)*Math.max(4,18-Math.max(0,n-31)*.60),i,{pace:1,run:true}):i===1?pose(x,Math.min(0,z+(n+1)*.6),i,{pace:1,run:true}):pose(x,z,i));all=await Promise.all(vals.map((p,i)=>poll(i,p)));await sleep(100);}
 snap=all[0];assert(snap.players[1].z<=-2.34&&snap.players[1].z>-3.5,JSON.stringify(snap.players[1]));let wall=await poll(1,pose(snap.players[1].x,snap.players[1].z,1),[fire(1,snap.players[1].x,snap.players[1].z,[0,0,1],2)]);assert.equal(wall.shotReceipts.at(-1).reason,'wall');console.log('PASS terminal center collider blocked movement and virtual cover confirmed by server');assert(Math.abs(snap.players[0].x-15)<.25&&Math.abs(snap.players[0].z+4)<.25);assert(snap.players.slice(4).every(p=>Math.abs(p.x-15)<.25&&Math.abs(p.z-4)<.25));
 const myPos=pose(15,-4,0);
 for(let k=0;k<4;k++){const target=snap.players.slice(4).find(p=>p.hp>0);assert(target);const f=fire(0,15,-4,[0,0,1]);snap=await poll(0,myPos,[f]);assert.equal(snap.shotReceipts.at(-1).reason,'hit');assert.equal(snap.players.slice(4).filter(p=>p.hp<=0).length,k+1);const dup=await poll(0,myPos,[f]);assert.equal(dup.players[0].ammo[3],4-k);assert.equal(dup.shotReceipts.filter(r=>r.seq===f.seq).length,1);snap=dup;assert.equal(snap.score[0],k===3?1:0);if(k<3){assert.equal(snap.phase,'play');const dead=snap.players.findIndex((p,i)=>i>=4&&p.hp<=0);let d=await poll(dead,pose(15,3,dead),[fire(dead,15,4,[0,0,-1])]);assert.equal(d.shotReceipts.at(-1).reason,'protected');assert.equal(d.players[0].hp,snap.players[0].hp);await sleep(1050)}}
 assert.equal(snap.matchStats.kills,4);assert.equal(snap.matchStats.hits,4);assert.equal(snap.matchStats.headshots,4);
 const teammate=await poll(1,pose(-.7,-18,1));assert.equal(teammate.matchStats.kills,0);
 assert.deepEqual(snap.score,[1,0]);
 if(goal===1){assert.equal(snap.phase,'done');await post('leave',{code:start.code,token:start.token});const res=await poll(7,null);assert.equal(res.phase,'done');assert.equal(res.winner,0);console.log('PASS all 4 enemies eliminated, final result survives leave, no friendly damage, receipt dedup and private totals');}
 else{assert.equal(snap.phase,'round');await sleep(3200);round=2;const res=await Promise.all(clients.map((_,i)=>poll(i,null)));assert(res.every(s=>s.mapId==='terminal_v1'&&s.phase==='play'&&s.round===2&&s.score[0]===1&&s.players.every(p=>p.hp===200)&&s.shotReceipts.length===0));assert.equal(res[0].matchStats.kills,4);assert.equal(res[1].matchStats.kills,0);await post('leave',{code:start.code,token:start.token});assert.equal((await poll(7,null)).phase,'abandoned');console.log('PASS only fourth elimination wins round; second round resets all eight, cumulative stats, explicit leave ends room');}
}finally{for(const c of clients)c.w.terminate();for(const m of members)await post('leave',{code:m.code,token:m.token}).catch(()=>{});}
}
(async()=>{await run(3);await run(1)})().catch(e=>{console.error(e);process.exitCode=1})
