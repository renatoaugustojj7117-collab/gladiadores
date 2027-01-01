from pathlib import Path
import sys
root=Path(sys.argv[1] if len(sys.argv)>1 else '.')
p=root/'legacy-server.cjs';s=p.read_text()
def rep(a,b):
 global s
 assert s.count(a)==1,(a[:90],s.count(a));s=s.replace(a,b)
rep('function reset(r){', """const isDuel=r=>r.mode==='duel',capacity=r=>isDuel(r)?4:2,teamOf=(r,i)=>isDuel(r)?(i<2?0:1):i;
function duelResult(r,timeout=false){if(!isDuel(r)||r.phase!=='play')return;const teams=[0,1].map(t=>r.players.filter((p,i)=>teamOf(r,i)===t&&p.hp>0));if(teams[0].length&&teams[1].length&&!timeout)return;const hp=t=>teams[t].reduce((n,p)=>n+p.hp,0);let winner=teams[0].length===teams[1].length?(hp(0)===hp(1)?null:(hp(0)>hp(1)?0:1)):(teams[0].length>teams[1].length?0:1);if(winner===null){r.winner=null;r.phase='round';r.next=Date.now()+3000;}else end(r,winner);}
function abandonDuel(r){if(isDuel(r)&&!['done','abandoned'].includes(r.phase)){r.phase='abandoned';r.finished=Date.now();r.winner=null;}}
function reset(r){""")
rep("x:0,z:i?18:-18,y:0,angle:i?Math.PI:0","x:isDuel(r)?(i%2?1.4:-1.4):0,z:teamOf(r,i)?18:-18,y:0,angle:teamOf(r,i)?Math.PI:0")
rep("if(r.players.some(p=>p.hp<=0)||age>=105){let [a,b]=r.players;","if(isDuel(r)){duelResult(r,age>=105);return}if(r.players.some(p=>p.hp<=0)||age>=105){let [a,b]=r.players;")
rep("if(r.phase!=='play'||!b||typeof b!=='object')return;","if(r.phase!=='play'||!b||typeof b!=='object'||(isDuel(r)&&p.hp<=0))return;")
rep("let spawn=r.players.indexOf(p)?18:-18;","let spawn=teamOf(r,r.players.indexOf(p))?18:-18;")
rep("let i=r.players.indexOf(p),q=r.players[1-i];","let i=r.players.indexOf(p),q=r.players[1-i];")
rep("let height=q.crouch?1.45:2,body=ray(o,d,{x:q.x,z:q.z,y:q.y,w:.8,d:.65,h:height-.5}),head=ray(o,d,{x:q.x,z:q.z,y:q.y+height-.5,w:.5,d:.5,h:.5}),t=Math.min(body,head),wall=Math.min(...map.map(b=>ray(o,d,b))),hitWall=null;","""let body=Infinity,head=Infinity,t=Infinity;const targets=isDuel(r)?r.players.filter(v=>v!==p&&v.hp>0):[q];
 for(const v of targets){if(!v)continue;const height=v.crouch?1.45:2,b=ray(o,d,{x:v.x,z:v.z,y:v.y,w:.8,d:.65,h:height-.5}),h=ray(o,d,{x:v.x,z:v.z,y:v.y+height-.5,w:.5,d:.5,h:.5}),near=Math.min(b,h);if(near<t){q=v;t=near;body=b;head=h}}
 let wall=Math.min(...map.map(b=>ray(o,d,b))),hitWall=null;""")
rep("if(t<wall&&t<g.range&&q.hp>0){let damage=", "if(t<wall&&t<g.range&&q?.hp>0){if(isDuel(r)&&teamOf(r,r.players.indexOf(q))===teamOf(r,i)){shotReceipt(r,p,a,true,'friendly');return}let damage=")
rep("if(q.hp<=0)end(r,i)","if(q.hp<=0){if(isDuel(r))duelResult(r);else end(r,i)}")
rep("code:r.code,side:index,phase:r.phase", "code:r.code,side:index,mode:isDuel(r)?'duel':'x1',capacity:capacity(r),team:teamOf(r,index),phase:r.phase")
rep("shotReceipts,...p})=>({...p,emoteRemaining", "shotReceipts,...p},i)=>({...p,team:teamOf(r,i),emoteRemaining")
rep("r={code,players:[p],phase:'waiting',score:", "r={code,mode:b.mode==='duel'?'duel':'x1',players:[p],phase:'waiting',score:")
rep("if(r.phase!=='waiting'||r.players.length!==1)throw fail('Sala já ocupada ou partida iniciada.',409);let p=newPlayer(b.name);r.players.push(p);reset(r);", "if(r.phase!=='waiting'||r.players.length>=capacity(r))throw fail('Sala já ocupada ou partida iniciada.',409);let p=newPlayer(b.name);r.players.push(p);if(r.players.length===capacity(r))reset(r);")
rep("if(route==='/api/room/leave'){let [r,p]=findRoom(b);rooms.delete(r.code);return {ok:true}}","if(route==='/api/room/leave'){let [r,p]=findRoom(b);if(isDuel(r))abandonDuel(r);else rooms.delete(r.code);return {ok:true}}")
rep("tick(r);if(r.players.some(p=>now-p.last>(r.phase==='waiting'?600000:120000))||r.finished&&r.phase==='done'&&now-r.finished>120000||now-r.created>3600000)rooms.delete(code)","tick(r);const idle=r.players.some(p=>now-p.last>(r.phase==='waiting'?600000:120000));if(isDuel(r)&&idle&&!['done','abandoned'].includes(r.phase))abandonDuel(r);if((!isDuel(r)&&idle)||r.finished&&['done','abandoned'].includes(r.phase)&&now-r.finished>120000||now-r.created>3600000)rooms.delete(code)")
p.write_text(s)

p=root/'index.html';s=p.read_text()
rep("if(a==='rooms'){openPage('rooms');return}","if(a==='rooms'){openPage('rooms');return}if(a==='duel'){openPage('duel');return}")
rep("<div class=\"tile\"><b>X1 ONLINE</b><span class=\"muted\">Jogue com amigos por código de convite</span>'+btn('CRIAR OU ENTRAR','rooms','goldBtn')+'</div>","<div class=\"tile\"><b>DUELO RELÂMPAGO 2V2 · NOVO</b><span class=\"muted\">4 jogadores reais · duplas por código · sem bots</span>'+btn('CRIAR OU ENTRAR','duel','goldBtn')+'</div><div class=\"tile\"><b>X1 ONLINE</b><span class=\"muted\">Jogue com amigos por código de convite</span>'+btn('CRIAR OU ENTRAR','rooms','goldBtn')+'</div>")
rep("$('jtBlueCount').textContent=a+'/4';$('jtRedCount').textContent=b+'/4';","$('jtBlueCount').textContent=a+'/'+jtSquadBlue.length;$('jtRedCount').textContent=b+'/'+jtSquadRed.length;")
rep("team.forEach((p,i)=>dots[i].classList.toggle('out',p.hp<=0));","Array.from(dots).forEach((dot,i)=>{dot.hidden=i>=team.length;dot.classList.toggle('out',!team[i]||team[i].hp<=0);});")
rep("#jtTeamHUD i.out{background:#414653;opacity:.6}","#jtTeamHUD i[hidden]{display:none!important}#jtTeamHUD i.out{background:#414653;opacity:.6}.jtDuelRoster{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin:10px 0}.jtDuelRoster>div{background:#132538;border:1px solid #3d8aa6;border-radius:6px;padding:9px;min-width:0}.jtDuelRoster>div:last-child{border-color:#ab5a42}.jtDuelRoster b{color:#8edfff}.jtDuelRoster>div:last-child b{color:#ff9d80}.jtDuelRoster p{margin:5px 0;overflow-wrap:anywhere;color:#c7dced}.jtDuelMode{width:100%;margin:6px 0}")
rep("V36 · TERMINAL + CORREIO + X1","V36 · DUELO 2V2 + TERMINAL + CORREIO")
# Only render an eliminated human as spectator. Keep other existing game modes.
rep("if(!(brActive&&(brFlight||aiming&&roundOwned[weapon]&&!brLanding)))character(player,false);","if(!(brActive&&(brFlight||aiming&&roundOwned[weapon]&&!brLanding))&&!(jtSquadActive&&player.hp<=0))character(player,false);")
p.write_text(s)

p=root/'online.js';s=p.read_text()
rep("/* JAVALI TECH V35 — Sala privada 1v1. Integração do motor original. */","/* JAVALI TECH V36 — salas privadas 1v1 e Duelo Relâmpago 2v2. */")
rep("const online=()=>!!session&&roundId>0;","""const online=()=>!!session&&roundId>0;
const duel=()=>session?.mode==='duel',myTeam=()=>session?.team??session?.side??0,duelActors=new Map(),duelTargets=new Map();let lastLobby=null;
function duelLabel(){return duel()?'DUELO RELÂMPAGO 2V2':'X1 ONLINE';}
function duelOther(s){return duel()?s.players.find(v=>v.team!==myTeam()):s.players[1-session.side];}
function duelSetup(s){duelActors.clear();duelTargets.clear();if(!duel())return;jtSquadActive=true;jtSquadKills=0;player.squadAlly=true;player.squadName='VOCÊ';jtSquadBlue=[player];jtSquadRed=[];s.players.forEach((v,i)=>{if(i===session.side)return;const a=actor(v.x,v.z,v.angle);a.y=v.y||0;a.hp=v.hp;a.skinId=v.skinId;a.arm=v.arm;a.squadAlly=v.team===myTeam();a.squadName=v.name;duelActors.set(i,a);(a.squadAlly?jtSquadBlue:jtSquadRed).push(a);});bot=jtSquadRed[0];$('jtSquadMapHud').textContent='DUELO 2V2';}
function duelApplyPeers(s){if(!duel())return;for(const [i,a] of duelActors){const v=s.players[i];if(!v)continue;a.hp=v.hp;a.emoteId=[1,2,3].includes(v.emoteId)?v.emoteId:1;a.emoteT=a.hp>0?clamp((Number(v.emoteRemaining)||0)/1000-ping/2000,0,INTRO_EMOTE_DURATION):0;if(a===bot)continue;
 const old=duelTargets.get(i),dt=old?Math.max(.035,(s.serverTime-old.sampleTime)/1000):0;duelTargets.set(i,{...v,sampleTime:s.serverTime,received:performance.now(),vx:dt&&v.pace>.08?clamp((v.x-old.x)/dt,-8,8):0,vz:dt&&v.pace>.08?clamp((v.z-old.z)/dt,-8,8):0});
 for(const k of ['crouch','run','ground','skinId','arm'])a[k]=v[k];}}
function duelInterpolate(dt){if(!duel())return;for(const [i,t] of duelTargets){const a=duelActors.get(i);if(!a)continue;const k=1-Math.exp(-dt*26),age=Math.max(0,(performance.now()-t.received)/1000),lead=Math.min(.055,Math.max(0,age+ping/2000))*clamp((.35-age)/.2,0,1);for(const axis of ['x','z'])a[axis]+=(t[axis]+t['v'+axis]*lead-a[axis])*k;a.y+=(t.y-a.y)*(1-Math.exp(-dt*34));a.angle+=Math.atan2(Math.sin(t.angle-a.angle),Math.cos(t.angle-a.angle))*k;a.visualYaw=t.visualYaw??t.angle;a.pace+=(t.pace-a.pace)*k;let step=t.walk-a.walk;if(Math.abs(step)>5000)step-=Math.sign(step)*10000;a.walk=(a.walk+step*k+10000)%10000;stepCrouchPose(a,dt);a.emoteT=Math.max(0,a.emoteT-dt);}}
function duelRoster(s){if(!duel())return;const e=$('jtDuelRoster');if(!e)return;e.replaceChildren();for(const team of [0,1]){const box=document.createElement('div'),b=document.createElement('b');b.textContent=(team===myTeam()?'SUA DUPLA':'DUPLA RIVAL');box.append(b);const members=(s.players||[]).filter(v=>v.team===team);for(let j=0;j<2;j++){const q=document.createElement('p');q.textContent=members[j]?.name||'Aguardando jogador...';box.append(q)}e.append(box);}}
""")
rep("q.reason==='wall'?'TIRO NA COBERTURA':'TIRO CONFIRMADO'","q.reason==='wall'?'TIRO NA COBERTURA':q.reason==='friendly'?'ALIADO · SEM DANO':'TIRO CONFIRMADO'")
rep("p.innerHTML=`<p>Coliseu de Aço · 1v1 online · crie ou entre pelo código.</p><label>SEU NICK", "p.innerHTML=`<p>Coliseu de Aço · jogue em uma sala privada por código.</p><label>MODO<select class=\"jtDuelMode\" id=\"jtMode\"><option value=\"x1\">X1 ONLINE · 2 pessoas</option><option value=\"duel\" ${page==='duel'?'selected':''}>DUELO RELÂMPAGO 2V2 · 4 pessoas</option></select></label><label>SEU NICK")
rep("$('panelTitle').textContent='SALA ONLINE';p.innerHTML=`<div class=\"tile\"><b>COMPARTILHE O CÓDIGO</b>", "$('panelTitle').textContent=duel()?'DUELO RELÂMPAGO 2V2':'SALA ONLINE';p.innerHTML=`<div class=\"tile\"><b>COMPARTILHE O CÓDIGO</b>")
rep("Aguardando seu amigo entrar… Mantenha esta tela aberta.</p><button id=\"jtLeave\">", "Aguardando jogadores… Mantenha esta tela aberta.</p>${duel()?'<div id=\"jtDuelRoster\" class=\"jtDuelRoster\"></div><p>Os 2 primeiros formam uma dupla. Os próximos 2 formam a outra.</p>':''}<button id=\"jtLeave\">")
rep("$('jtLeave').onclick=()=>leave('Você saiu da sala.')}", "$('jtLeave').onclick=()=>leave('Você saiu da sala.');if(lastLobby)duelRoster(lastLobby)}")
rep("{name:nick,code,goal:g});session={code:s.code,token:s.token,side:s.side};", "{name:nick,code,goal:g,mode:$('jtMode')?.value||'x1'});session={code:s.code,token:s.token,side:s.side,mode:s.mode||'x1',team:s.team??s.side};lastLobby=s;")
rep("remoteTarget=null;sentPoses.clear();seenEvents.clear();correction", "remoteTarget=null;duelActors.clear();duelTargets.clear();lastLobby=null;sentPoses.clear();seenEvents.clear();correction")
rep("SPAWN_Z=session.side?18:-18;resetRound();const mine=s.players[session.side],other=s.players[1-session.side];player.x=mine.x;player.z=mine.z;player.angle=yaw=mine.angle;bot.x=other.x;", "SPAWN_Z=myTeam()?18:-18;resetRound();const mine=s.players[session.side],other=duelOther(s);player.x=mine.x;player.z=mine.z;player.angle=yaw=mine.angle;duelSetup(s);bot.x=other.x;")
rep("$('gameModeTag').textContent='X1 ONLINE · '+s.code;", "$('gameModeTag').textContent=duelLabel()+' · '+s.code;")
rep("shot.style.cssText='position:absolute;top:76px;", "shot.style.cssText='position:absolute;top:76px;")
rep("if(s.phase==='waiting'){status('Sala '+s.code+' ativa · aguardando seu amigo.');return;}if(!s.players[1-session.side])return;", "if(s.phase==='abandoned'){leave('A sala foi encerrada porque um jogador saiu.');return;}if(s.phase==='waiting'){lastLobby=s;status(duel()?'Sala '+s.code+' · '+s.players.length+'/4 jogadores conectados':'Sala '+s.code+' ativa · aguardando seu amigo.');duelRoster(s);return;}if(!duelOther(s))return;")
rep("let me=s.players[session.side],other=s.players[1-session.side];", "let me=s.players[session.side],other=duelOther(s);")
rep("score=[s.score[session.side],s.score[1-session.side]];", "score=[s.score[myTeam()],s.score[1-myTeam()]];")
rep("safeElapsed=s.age;", "safeElapsed=duel()?Math.max(0,s.age-15):s.age;")
rep("player.hp=me.hp;bot.hp=other.hp;", "player.hp=me.hp;bot.hp=other.hp;duelApplyPeers(s);")
rep("owner:w.side===session.side?'player':'bot'", "owner:(duel()?s.players[w.side]?.team===myTeam():w.side===session.side)?'player':'bot'")
rep("if(e.side!==session.side){bot.flashUntil=elapsed+.09;bot.shotMuzzle=e.o;bot.shotDirection=e.d;traces.push({a:e.o,b:add(e.o,mul(e.d,e.length)),t:.15,c:[1,.5,.2]})", "if(e.side!==session.side){const shooter=duel()?duelActors.get(e.side):bot;if(shooter){shooter.flashUntil=elapsed+.09;shooter.shotMuzzle=e.o;shooter.shotDirection=e.d;}traces.push({a:e.o,b:add(e.o,mul(e.d,e.length)),t:.15,c:[1,.5,.2]})")
rep("notice=s.winner===session.side?'VITÓRIA!':'DERROTA';", "notice=s.winner===null?'EMPATE · NOVO ROUND':s.winner===myTeam()?'VITÓRIA!':'DERROTA';")
rep("const won=s.winner===session.side;leave((won?'BOOYAH!':'FIM DE PARTIDA')+' · '+score.join(' × ')+' · X1 ONLINE');", "const won=s.winner===myTeam(),label=duelLabel();leave((won?'BOOYAH!':'FIM DE PARTIDA')+' · '+score.join(' × ')+' · '+label);")
rep("}else{state='play';notice=shieldLeft>0?'PREPARE-SE':''}updateHUD()}", "}else{state='play';notice=shieldLeft>0?'PREPARE-SE':duel()&&player.hp<=0?'ELIMINADO · ACOMPANHANDO EQUIPE':''}updateHUD()}")
# Insert after existing interpolation block, keep V35.4 anchored substring intact.
rep("stepCrouchPose(bot,dt)}let x=", "stepCrouchPose(bot,dt)}duelInterpolate(dt);if(duel()&&player.hp<=0){fireHeld=false;runTouch=false;aiming=false;jtEmoteClose();if(elapsed-lastHud>.05){lastHud=elapsed;jtShotHud();updateHUD()}return;}let x=")
rep("if(state!=='play'||prepActive()||reloadT>0||ammo[weapon]", "if(state!=='play'||player.hp<=0||prepActive()||reloadT>0||ammo[weapon]")
rep("if(state==='play'&&!prepActive()&&!player.emoteT&&gelCount>0", "if(state==='play'&&player.hp>0&&!prepActive()&&!player.emoteT&&gelCount>0")
rep("if(state==='play'&&!prepActive()&&medCount>0&&player.hp<200", "if(state==='play'&&player.hp>0&&!prepActive()&&medCount>0&&player.hp<200")
rep("if(page==='friends'||page==='rooms'){panel();return}", "if(page==='friends'||page==='rooms'||page==='duel'){panel();return}")
rep("(page==='friends'||page==='rooms'))", "(page==='friends'||page==='rooms'||page==='duel'))")
p.write_text(s)
# Polish free equipment preparation and server-confirmed elimination counter.
p=root/'legacy-server.cjs';s=p.read_text()
rep("r.event.head=head<body;shotReceipt", "r.event.head=head<body;if(isDuel(r)&&q.hp<=0)r.event.eliminated=true;shotReceipt")
p.write_text(s)
p=root/'index.html';s=p.read_text()
rep("function paintRoundShop(){const active=state==='play'&&prepActive();", "function paintRoundShop(){const free=document.body.classList.contains('jt-duel-online'),active=state==='play'&&prepActive();const tag=$('roundShieldStatus').firstChild,txt=free?'EQUIPAR · ':'COMPRA · ';if(tag.nodeValue!==txt)tag.nodeValue=txt;const title=$('roundShop').querySelector('.jtShopHead strong'),heading=free?'EQUIPAMENTO GRATUITO':'FASE DE COMPRA';if(title.textContent!==heading)title.textContent=heading;")
rep("put($('shopGelCount'),gelPurchased);","put($('shopGelCount'),free?gelCount:gelPurchased);put($('roundShop').querySelector('.jtShopBottom small'),free?'Equipamento gratuito · sem gastar Dimas':'Créditos apenas do round');")
rep(".jtDuelMode{width:100%;margin:6px 0}",".jtDuelMode{width:100%;margin:6px 0}.jt-duel-online #roundShop .jtShopCredits,.jt-duel-online #buyGel{display:none!important}")
p.write_text(s)
p=root/'online.js';s=p.read_text()
rep("jtSquadActive=true;jtSquadKills=0;player.squadAlly=true;","jtSquadActive=true;if(!roundId)jtSquadKills=0;player.squadAlly=true;")
rep("document.body.classList.add('in-match');$('hud').style.display='';","document.body.classList.add('in-match');document.body.classList.toggle('jt-duel-online',duel());$('hud').style.display='';")
rep("gelCount=3;shopClosed=true;roundCash=0;","gelCount=3;shopClosed=!duel();roundCash=0;")
rep("hasGame=false;matchEnded=false;state='menu';mode={type:'classic',rounds:5};","hasGame=false;matchEnded=false;document.body.classList.remove('jt-duel-online');state='menu';mode={type:'classic',rounds:5};")
rep("else if(e.damage){damageT=.65;", "else if(e.damage){if(duel()&&e.eliminated)jtSquadKills++;damageT=.65;")
p.write_text(s)
