'use strict';
const assert=require('node:assert/strict');
const {spawn}=require('node:child_process');
const fs=require('node:fs'),os=require('node:os'),path=require('node:path');
const {WebSocket}=require('ws');
const PORT=18975,ORIGIN='http://127.0.0.1:'+PORT;
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
const work=fs.mkdtempSync(path.join(os.tmpdir(),'javali-x1-test-'));
for(const f of ['server.cjs','legacy-server.cjs','accounts.cjs','mailbox.cjs','mailbox-schema.sql','online.js','index.html','x1socket.cjs'])fs.copyFileSync(path.join(__dirname,f),path.join(work,f));
const proc=spawn(process.execPath,['server.cjs'],{cwd:work,env:{...process.env,NODE_PATH:path.join(__dirname,'node_modules'),PORT:String(PORT),DATABASE_URL:'',NETLIFY_DATABASE_URL:'',MP_ACCESS_TOKEN:'',ENABLE_PAYMENTS:'false'},stdio:['ignore','pipe','pipe']});
let output='';
proc.stdout.on('data',d=>output+=d);proc.stderr.on('data',d=>output+=d);
async function post(path,b){
  const r=await fetch(ORIGIN+'/api/room/'+path,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(b)});
  assert.equal(r.status,200);return r.json();
}
async function client(){
  const ws=new WebSocket(ORIGIN.replace('http:','ws:')+'/x1socket',{origin:ORIGIN});
  await new Promise((r,j)=>{ws.once('open',r);ws.once('error',j)});
  let id=0;const pending=new Map();
  ws.on('message',raw=>{const m=JSON.parse(raw);const p=pending.get(m.id);if(p){pending.delete(m.id);clearTimeout(p.t);p.r(m)}});
  return {ws,poll(body){return new Promise((r,j)=>{const k=++id,t=setTimeout(()=>j(Error('socket timeout')),2000);pending.set(k,{r,t});ws.send(JSON.stringify({id:k,body}))})}};
}
let a,b;
(async()=>{
  for(let i=0;i<50;i++){try{if((await fetch(ORIGIN+'/health')).ok)break}catch{}await sleep(100);if(i===49)throw Error('startup: '+output)}
  assert.match(await (await fetch(ORIGIN+'/online.js')).text(),/jtWsEnsure/);
  const c=await post('create',{name:'TESTE A',goal:1}),d=await post('join',{name:'TESTE B',code:c.code});
  assert.equal(d.phase,'play');a=await client();b=await client();
  let p0=0,p1=0;
  function body(s,seq,pose,actions=[]){return {code:s.code,token:s.token,round:1,poseSeq:seq,pose,actions}}
  const pose=(x,z,angle,skinId='classic')=>({x,y:0,z,angle,visualYaw:angle,ground:0,crouch:false,pace:1,walk:0,run:true,skinId,arm:2});
  let sa,sb;
  for(let n=0;n<6;n++){[sa,sb]=await Promise.all([a.poll(body(c,++p0,pose(1,-18,0))),b.poll(body(d,++p1,pose(1,18,Math.PI,'s2_mascara')))]);await sleep(60)}
  assert.equal(sa.data.phase,'play');assert.equal(sb.data.poseAck,p1);assert.equal(sa.data.players[1].skinId,'s2_mascara');assert.ok(sa.data.players[1].x>.9);
  console.log('PASS: two WebSocket clients, remote pose, ack and equipped skin');
  // A connection cannot switch tokens. Then a fresh socket resumes the original room.
  const closed=new Promise(resolve=>a.ws.once('close',resolve));
  a.ws.send(JSON.stringify({id:999,body:body({...c,token:'0'.repeat(48)},++p0,null)}));
  assert.equal(await Promise.race([closed,sleep(2000).then(()=>0)]),1008);
  a=await client();
  const resumed=await a.poll(body(c,++p0,pose(1,-18,0)));
  assert.equal(resumed.data.round,1);
  const http=await post('poll',body(d,++p1,pose(1,18,Math.PI)));
  assert.equal(http.poseAck,p1);
  console.log('PASS: reconnect to the same room and HTTP fallback');
  while(resumed.data.serverTime+15000>Date.now()){await sleep(1000); if(Date.now()-resumed.data.serverTime>16000)break}
  for(let n=0;n<32;n++){
    const x=Math.min(6,1+(n+1)*.55), z=Math.max(3,18-Math.max(0,n-9)*.75);
    [sa,sb]=await Promise.all([a.poll(body(c,++p0,pose(x,-z,0))),b.poll(body(d,++p1,pose(x,z,Math.PI)))]);
    await sleep(100)
  }
  assert.ok(Math.abs(sa.data.players[0].x-6)<.15);assert.ok(Math.abs(sb.data.players[1].x-6)<.15);
  const origin=[sa.data.players[0].x,1.1,sa.data.players[0].z];
  const shot={type:'shot',seq:1,round:1,weapon:2,o:origin,d:[0,0,1]};
  const h=await a.poll(body(c,++p0,pose(6,-3,0),[shot]));
  assert.equal(h.data.ack,1);assert.equal(h.data.players[0].ammo[2],11);assert.equal(h.data.matchStats.shots,1);assert.equal(h.data.matchStats.hits,1);assert(h.data.matchStats.damage>0);assert(h.data.players.every(p=>!('matchStats' in p)));assert.ok(h.data.players[1].hp<sb.data.players[1].hp);
  const repeat=await a.poll(body(c,++p0,pose(6,-3,0),[shot]));
  assert.equal(repeat.data.players[0].ammo[2],11);assert.equal(repeat.data.players[1].hp,h.data.players[1].hp);assert.deepEqual(repeat.data.matchStats,h.data.matchStats);
  const opponent=await b.poll(body(d,++p1,pose(6,3,Math.PI)));
  assert.equal(opponent.data.players[1].hp,h.data.players[1].hp);assert.equal(opponent.data.matchStats.shots,0);assert.equal(opponent.data.matchStats.damage,0);
  console.log('PASS: authoritative damage reached opponent; duplicate action did not repeat damage/ammo');
})().catch(e=>{console.error(e,output);process.exitCode=1}).finally(()=>{a?.ws.terminate();b?.ws.terminate();proc.kill();fs.rmSync(work,{recursive:true,force:true})});
