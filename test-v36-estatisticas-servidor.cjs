'use strict';
const assert=require('node:assert/strict'),{spawn}=require('node:child_process'),fs=require('node:fs'),os=require('node:os'),path=require('node:path'),{WebSocket}=require('ws');
const multi=process.env.DUEL_MULTI==='1',PORT=multi?18980:18979,ORIGIN='http://127.0.0.1:'+PORT,sleep=ms=>new Promise(r=>setTimeout(r,ms)),work=fs.mkdtempSync(path.join(os.tmpdir(),'javali-duel-'));
for(const f of ['server.cjs','legacy-server.cjs','accounts.cjs','mailbox.cjs','mailbox-schema.sql','online.js','index.html','x1socket.cjs'])fs.copyFileSync(path.join(__dirname,f),path.join(work,f));
const proc=spawn(process.execPath,['server.cjs'],{cwd:work,env:{...process.env,NODE_PATH:path.join(__dirname,'node_modules'),PORT:String(PORT),DATABASE_URL:'',NETLIFY_DATABASE_URL:'',MP_ACCESS_TOKEN:'',ENABLE_PAYMENTS:'false'},stdio:['ignore','pipe','pipe']});let output='';proc.stdout.on('data',x=>output+=x);proc.stderr.on('data',x=>output+=x);
async function post(p,b,status=200){const r=await fetch(ORIGIN+'/api/room/'+p,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(b)}),v=await r.json();assert.equal(r.status,status,JSON.stringify(v));return v}
async function socket(){const ws=new WebSocket(ORIGIN.replace('http:','ws:')+'/x1socket',{origin:ORIGIN});await new Promise((r,j)=>{ws.once('open',r);ws.once('error',j)});let id=0,pending=new Map();ws.on('message',raw=>{const m=JSON.parse(raw),p=pending.get(m.id);if(p){pending.delete(m.id);clearTimeout(p.timer);m.error?p.reject(Error(m.error)):p.resolve(m.data)}});return {ws,poll(body){return new Promise((resolve,reject)=>{const id0=++id,timer=setTimeout(()=>reject(Error('socket timeout')),3000);pending.set(id0,{resolve,reject,timer});ws.send(JSON.stringify({id:id0,body}))})}}}
const clients=[],seq=[0,0,0,0],actions=[0,0,0,0];let members=[];
function body(i,x,z,act=[],angle=i<2?0:Math.PI){const s=members[i];return {code:s.code,token:s.token,round:1,poseSeq:++seq[i],pose:{x,y:0,z,angle,visualYaw:angle,ground:0,crouch:false,pace:1,walk:seq[i],run:true,skinId:'classic',arm:3},actions:act}}
async function poll(i,x,z,act=[],http=false){const b=body(i,x,z,act);return http?post('poll',b):clients[i].poll(b)}
function shot(i,o,d,weapon=3){return {type:'shot',seq:++actions[i],round:1,weapon,o,d,stamp:Math.round(performance.now())}}
(async()=>{for(let i=0;i<60;i++){try{if((await fetch(ORIGIN+'/health')).ok)break}catch{}if(i===59)throw Error(output);await sleep(100)}
 const a=await post('create',{name:'A',goal:multi?3:1,mode:'duel'});members=[a];assert.equal(a.capacity,4);assert.equal(a.phase,'waiting');
 for(let i=1;i<4;i++){const m=await post('join',{name:String.fromCharCode(65+i),code:a.code});members.push(m);assert.equal(m.phase,i===3?'play':'waiting');assert.equal(m.side,i);assert.equal(m.team,i<2?0:1);}
 assert.equal(members[3].players.length,4);assert.deepEqual(members[3].players.map(p=>p.team),[0,0,1,1]);
 await post('join',{name:'EXTRA',code:a.code},409);
 await post('poll',{code:a.code,token:'1'.repeat(48)},404);
 for(let i=0;i<4;i++)clients.push(await socket());
 const sp=[[-1.4,-18],[1.4,-18],[-1.4,18],[1.4,18]];
 let all=await Promise.all(sp.map(([x,z],i)=>poll(i,x,z)));
 assert.equal(new Set(all[0].players.map(p=>p.x+','+p.z)).size,4);
 assert(all.every(v=>v.phase==='play'&&v.players.length===4&&v.players.every(p=>!('token' in p)&&!('shotReceipts' in p)&&!('matchStats' in p))));
 console.log('PASS 4 real clients: waiting 1/4 to 4/4, teams, unique spawns, token checks, no fifth player');
 // Reconnect one player to the existing room over HTTP and back to WS.
 clients[3].ws.terminate();const fallback=await poll(3,1.4,18,[],true);assert.equal(fallback.side,3);clients[3]=await socket();assert.equal((await poll(3,1.4,18)).side,3);
 await sleep(15300);
 const friendly=shot(0,[-1.4,1.1,-18],[1,0,0],2),r=await poll(0,-1.4,-18,[friendly]);assert.equal(r.shotReceipts.at(-1).reason,'friendly');assert.equal(r.players[1].hp,200);assert.equal(r.players[0].ammo[2],11);assert.deepEqual(r.matchStats,{shots:1,hits:0,headshots:0,damage:0,kills:0,rejected:0});
 assert.equal((await poll(1,1.4,-18)).shotReceipts.length,0);
 // Both teams move via the real server, not injected positions.
 for(let n=0;n<36;n++){const x=Math.min(6,-1.4+(n+1)*.65),z=Math.max(3,18-Math.max(0,n-12)*.67);all=await Promise.all([poll(0,x,-z),poll(1,1.4,-18),poll(2,x,z),poll(3,1.4,18)]);await sleep(100)}
 let s=all[0];assert(Math.abs(s.players[0].x-6)<.2&&Math.abs(s.players[2].x-6)<.2);
 const hit=shot(0,[s.players[0].x,1.76,s.players[0].z],[0,0,1]);s=await poll(0,6,-3,[hit]);assert.equal(s.shotReceipts.at(-1).reason,'hit');assert.equal(s.players[2].hp,0);assert.equal(s.event.eliminated,true);assert.equal(s.players[3].hp,200);assert.equal(s.phase,'play');assert.deepEqual(s.score,[0,0]);assert.deepEqual(s.matchStats,{shots:2,hits:1,headshots:1,damage:200,kills:1,rejected:0});
 const duplicate=await poll(0,6,-3,[hit]);assert.equal(duplicate.players[0].ammo[3],4);assert.equal(duplicate.shotReceipts.filter(x=>x.seq===hit.seq).length,1);assert.deepEqual(duplicate.matchStats,s.matchStats);
 const dead=await poll(2,7,3,[shot(2,[6,1.76,3],[0,0,-1])]);assert.equal(dead.players[2].hp,0);assert.equal(dead.shotReceipts.at(-1).reason,'protected');assert.equal(dead.players[0].hp,200);assert.equal(dead.matchStats.rejected,1);assert.equal(dead.matchStats.shots,0);
 console.log('PASS: no friendly damage, synchronized movement, one elimination does not end round, dead player cannot attack, receipt private, duplicate ignored');
 for(let n=0;n<35;n++){const x=Math.min(6,1.4+(n+1)*.65),z=Math.max(3,18-Math.max(0,n-10)*.67);all=await Promise.all([poll(0,6,-3),poll(3,x,z)]);await sleep(100)}
 s=all[0];const last=shot(0,[s.players[0].x,1.76,s.players[0].z],[0,0,1]);s=await poll(0,6,-3,[last]);assert.equal(s.players[3].hp,0);assert.equal(s.phase,multi?'round':'done');assert.deepEqual(s.score,[1,0]);assert.equal(s.winner,0);assert.deepEqual(s.matchStats,{shots:3,hits:2,headshots:2,damage:400,kills:2,rejected:0});
 if(multi){await sleep(3200);const r=await Promise.all([0,1,2,3].map(i=>post('poll',{code:members[i].code,token:members[i].token,round:2,poseSeq:++seq[i],pose:null,actions:[]})));assert(r.every(v=>v.phase==='play'&&v.round===2&&v.score[0]===1&&v.players.every(p=>p.hp===200)&&v.shotReceipts.length===0));assert.deepEqual(r[0].matchStats,{shots:3,hits:2,headshots:2,damage:400,kills:2,rejected:0});assert(r[1].matchStats.shots===0&&r[1].players.every(p=>!('matchStats' in p)));console.log('PASS: private cumulative stats persist across real server rounds; overkill capped, denied and duplicates excluded');await post('leave',{code:a.code,token:a.token});}
 else{await post('leave',{code:a.code,token:a.token});const results=await Promise.all([1,2,3].map(i=>poll(i,1,18,[],true)));assert(results.every(v=>v.phase==='done'&&v.winner===0));console.log('PASS: second enemy elimination awards team win; results survive first player leaving');}
 const w=await post('create',{name:'Wait',mode:'duel'}),j=await post('join',{name:'Guest',code:w.code});await post('leave',{code:w.code,token:w.token});const ended=await post('poll',{code:j.code,token:j.token});assert.equal(ended.phase,'abandoned');
 console.log('PASS: abandoned invitation returns terminal state for guests; no hanging waiting room');
})().catch(e=>{console.error(e,output);process.exitCode=1}).finally(()=>{clients.forEach(x=>x.ws.terminate());proc.kill();fs.rmSync(work,{recursive:true,force:true})});
