const assert=require('node:assert/strict');
const origin=process.env.TEST_ORIGIN||'http://127.0.0.1:18974';
async function post(action,body){const r=await fetch(origin+'/api/room/'+action,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)});assert.equal(r.status,200);return r.json()}
(async()=>{for(const [mode,n] of [['x1',2],['duel',4]]){
const a=await post('create',{name:'QA-Emote',mode,goal:1,mapVersion:'ferro_v1'}),members=[a];try{
for(let i=1;i<n;i++)members.push(await post('join',{code:a.code,name:'QA-'+i,mapVersion:'ferro_v1'}));
let seq=0,other=0,s=members[n-1],p=s.players[0];
const pose={x:p.x,y:p.y,z:p.z,angle:p.angle,ground:0,crouch:false,run:false,pace:0,walk:0,arm:2,skinId:'classic'};
for(const emoteId of [1,2,3,4,5,6,99]){
s=await post('poll',{code:a.code,token:a.token,round:1,poseSeq:++seq,pose:{...pose,emoteId,emoteT:100},actions:[]});
const v=await post('poll',{code:a.code,token:members[n-1].token,round:1,poseSeq:++other,pose:null,actions:[]});
assert.equal(v.players[0].emoteId,emoteId===99?0:emoteId);assert(v.players[0].emoteRemaining<=4200);assert.equal(v.players[0].hp,200);assert.deepEqual(v.players[0].ammo,s.players[0].ammo);
}
s=await post('poll',{code:a.code,token:a.token,round:1,poseSeq:++seq,pose:{...pose,emoteId:5,emoteT:4.2,run:true},actions:[]});assert.equal(s.players[0].emoteId,0);
console.log('PASS',mode,'all six IDs replicate, unknown rejected, duration capped, running cancels, health and ammo unchanged');
}finally{for(const m of members)await post('leave',{code:m.code,token:m.token}).catch(()=>{});}
}})().catch(e=>{console.error(e);process.exitCode=1})
