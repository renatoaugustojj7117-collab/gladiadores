from pathlib import Path
import sys
root=Path(sys.argv[1])
def patch(file,pairs):
 p=root/file;s=p.read_text()
 for a,b in pairs:
  n=s.count(a)
  assert n==1,(file,a[:100],n)
  s=s.replace(a,b)
 p.write_text(s)

patch('legacy-server.cjs',[
 ("const isDuel=r=>r.mode==='duel',capacity=r=>isDuel(r)?4:2,teamOf=(r,i)=>isDuel(r)?(i<2?0:1):i;", "const isCs4=r=>r.mode==='cs4',isDuel=r=>r.mode==='duel'||isCs4(r),capacity=r=>isCs4(r)?8:isDuel(r)?4:2,teamOf=(r,i)=>isDuel(r)?(i<capacity(r)/2?0:1):i;\nconst spawnX=(r,i)=>isCs4(r)?[-2.1,-.7,.7,2.1][i%4]:isDuel(r)?(i%2?1.4:-1.4):0;"),
 ("x:isDuel(r)?(i%2?1.4:-1.4):0,z:teamOf(r,i)?18:-18", "x:spawnX(r,i),z:teamOf(r,i)?18:-18"),
 ("let f=clamp(age/75,0,1),sx=","let f=clamp((age-(isCs4(r)?15:0))/75,0,1),sx="),
 ("mode:isDuel(r)?'duel':'x1',mapId:r.mapId==='ferro_v1'&&!isDuel(r)?'ferro_v1':'coliseu'", "mode:r.mode,mapId:r.mapId==='ferro_v1'&&r.mode!=='duel'?'ferro_v1':'coliseu'"),
 ("if(rooms.size>=500)throw fail('Servidor lotado.',503);let code;", "if(rooms.size>=500)throw fail('Servidor lotado.',503);if(b.mode==='cs4'&&(b.teamVersion!=='cs4_v1'||b.mapVersion!=='ferro_v1'))throw fail('Atualize o jogo para criar Contra Squad online.',409);let code;"),
 ("mode:b.mode==='duel'?'duel':'x1',mapId:", "mode:b.mode==='cs4'?'cs4':b.mode==='duel'?'duel':'x1',mapId:"),
 ("if(r.mapId==='ferro_v1'&&b.mapVersion!=='ferro_v1')", "if(isCs4(r)&&b.teamVersion!=='cs4_v1')throw fail('Atualize o jogo antes de entrar no Contra Squad online.',409);if(r.mapId==='ferro_v1'&&b.mapVersion!=='ferro_v1')"),
 # Bound active room cost without touching existing limits: eight-person snapshots only carry recent events.
 ("if(r.events.length>24)r.events.shift();", "if(r.events.length>24)r.events.shift();"),
])
patch('index.html',[
 ("if(!['classic','rank','cs','x1','duel'].includes(type))", "if(!['classic','rank','cs','x1','duel','cs4'].includes(type))"),
 ("team:type==='cs'||type==='duel'?1:0", "team:type==='cs'||type==='duel'||type==='cs4'?1:0"),
 ("duel:'Duelo Relâmpago 2v2'};", "duel:'Duelo Relâmpago 2v2',cs4:'Contra Squad 4v4 Online'};"),
 ("const online=v.type==='x1'||v.type==='duel';", "const online=v.type==='x1'||v.type==='duel'||v.type==='cs4';"),
 ("const online=type==='x1'||type==='duel';", "const online=type==='x1'||type==='duel'||type==='cs4';"),
 ("function jtSquadRender(){for(const a of [...jtSquadBlue.slice(1),...jtSquadRed]){if(a.hp<=0)continue;character(a,true);const c=a.squadAlly?", """function jtSquadRender(){const right=norm(cross([0,1,0],dir)),up=cross(dir,right),ty=Math.tan((aiming?.75:1.12)/2),tx=ty*cv.width/Math.max(1,cv.height),px=Math.hypot(1,tx),py=Math.hypot(1,ty);for(const a of [...jtSquadBlue.slice(1),...jtSquadRed]){if(a.hp<=0)continue;const dx=a.x-cam[0],dy=a.y+1.12-cam[1],dz=a.z-cam[2],depth=dx*dir[0]+dy*dir[1]+dz*dir[2],rad=a.emoteT>0?2.7:1.75;if(depth+rad<.04||Math.abs(dx*right[0]+dy*right[1]+dz*right[2])>Math.max(0,depth)*tx+rad*px||Math.abs(dx*up[0]+dy*up[1]+dz*up[2])>Math.max(0,depth)*ty+rad*py)continue;character(a,true);if(a.emoteT>0)drawIntroEmote(a);const c=a.squadAlly?"""),
 ("$('jtBlueCount').textContent=a+'/'+jtSquadBlue.length;$('jtRedCount').textContent=b+'/'+jtSquadRed.length;$('aliveCount').textContent=a+b;$('killCount').textContent=jtSquadKills;", "jtHudText('jtBlueCount',a+'/'+jtSquadBlue.length);jtHudText('jtRedCount',b+'/'+jtSquadRed.length);jtHudText('aliveCount',a+b);jtHudText('killCount',jtSquadKills);"),

 ("<div class=\"tile\"><b>CONTRA SQUAD 4V4</b><span class=\"muted\">Cidade Neon NOVO", "<div class=\"tile\"><b>CONTRA SQUAD 4V4 ONLINE · NOVO</b><span class=\"muted\">8 jogadores reais · Arena de Ferro · sala privada · 4 por equipe</span>'+btn('CRIAR OU ENTRAR','cs4','goldBtn')+'</div><div class=\"tile\"><b>CONTRA SQUAD 4V4</b><span class=\"muted\">Cidade Neon NOVO"),
 ("if(a==='duel'){openPage('duel');return}", "if(a==='duel'){openPage('duel');return}if(a==='cs4'){openPage('cs4');return}"),
 ("#jtEmoteWheel[hidden]", ".jtCs4Roster p{margin:3px 0;font-size:12px} .jtCs4Roster b{display:block;margin-bottom:5px}\n#jtEmoteWheel[hidden]"),
 ("V36 · 6 EMOTES + ARENA DE FERRO","V36 · NOVO CONTRA SQUAD ONLINE"),
])
patch('online.js',[
 ("salas privadas 1v1 e Duelo Relâmpago 2v2.", "salas privadas X1, Duelo Relâmpago 2v2 e Contra Squad 4v4."),
 ("const duel=()=>session?.mode==='duel',myTeam=", "const cs4=()=>session?.mode==='cs4',duel=()=>session?.mode==='duel'||cs4(),roomCapacity=()=>cs4()?8:duel()?4:2,onlineMode=()=>cs4()?'cs4':duel()?'duel':'x1',myTeam="),
 ("return duel()?'DUELO RELÂMPAGO 2V2':'X1 ONLINE';", "return cs4()?'CONTRA SQUAD 4V4 ONLINE':duel()?'DUELO RELÂMPAGO 2V2':'X1 ONLINE';"),
 ("$('jtSquadMapHud').textContent='DUELO 2V2';", "$('jtSquadMapHud').textContent=cs4()?'ARENA DE FERRO':'DUELO 2V2';"),
 ("(team===myTeam()?'SUA DUPLA':'DUPLA RIVAL')", "(team===myTeam()?(cs4()?'SUA EQUIPE':'SUA DUPLA'):(cs4()?'EQUIPE RIVAL':'DUPLA RIVAL'))"),
 ("for(let j=0;j<2;j++){const q=document.createElement('p');", "for(let j=0;j<roomCapacity()/2;j++){const q=document.createElement('p');"),
 ("if(!e)return;e.replaceChildren();for(const team of [0,1])", "if(!e)return;const rosterKey=JSON.stringify(s.players.map(p=>[p.team,p.name]));if(e.dataset.roster===rosterKey)return;e.dataset.roster=rosterKey;e.replaceChildren();for(const team of [0,1])"),
 ("Arena de Ferro (X1) · Coliseu de Aço (2v2) · sala privada por código.", "Arena de Ferro (X1 e 4v4) · Coliseu de Aço (2v2) · sala privada por código."),
 ("<option value=\"duel\" ${page==='duel'?'selected':''}>DUELO RELÂMPAGO 2V2 · 4 pessoas</option></select>", "<option value=\"duel\" ${page==='duel'?'selected':''}>DUELO RELÂMPAGO 2V2 · 4 pessoas</option><option value=\"cs4\" ${page==='cs4'?'selected':''}>CONTRA SQUAD 4V4 ONLINE · 8 pessoas</option></select>"),
 ("$('panelTitle').textContent=duel()?'DUELO RELÂMPAGO 2V2':'SALA ONLINE';", "$('panelTitle').textContent=duel()?duelLabel():'SALA ONLINE';"),
 ("${duel()?'<div id=\"jtDuelRoster\" class=\"jtDuelRoster\"></div><p>Os 2 primeiros formam uma dupla. Os próximos 2 formam a outra.</p>':''}", "${duel()?'<div id=\"jtDuelRoster\" class=\"jtDuelRoster '+(cs4()?'jtCs4Roster':'')+'\"></div><p>Os '+(roomCapacity()/2)+' primeiros formam uma equipe. Os próximos '+(roomCapacity()/2)+' formam a outra.</p>':''}"),
 ("let s=await api('room/'+kind,{name:nick,code,goal:g,mode:$('jtMode')?.value||'x1',mapVersion:'ferro_v1'});session=", "const requestedMode=$('jtMode')?.value||'x1';let s=await api('room/'+kind,{name:nick,code,goal:g,mode:requestedMode,mapVersion:'ferro_v1',teamVersion:'cs4_v1'});if(kind==='create'&&requestedMode==='cs4'&&s.mode!=='cs4'){await api('room/leave',{code:s.code,token:s.token}).catch(()=>{});throw Error('Atualize o jogo para criar uma sala 4v4.')}if(s.mode==='cs4'&&(s.capacity!==8||s.mapId!=='ferro_v1')){await api('room/leave',{code:s.code,token:s.token}).catch(()=>{});throw Error('Versão da sala incompatível.')}session="),
 ("jtStatsBegin(duel()?'duel':'x1',s.mapId==='ferro_v1'&&!duel()?'Arena de Ferro':'Coliseu de Aço')", "jtStatsBegin(onlineMode(),s.mapId==='ferro_v1'?'Arena de Ferro':'Coliseu de Aço')"),
 ("if(s.mapId==='ferro_v1'&&!duel())valeSwitchV36('ferro');", "if(s.mapId==='ferro_v1')valeSwitchV36('ferro');"),
 ("s.players.length+'/4 jogadores conectados'", "s.players.length+'/'+roomCapacity()+' jogadores conectados'"),
 ("jtStatsOnlineSnapshot(s.matchStats);jtStatsPing(rtt);", "jtStatsOnlineSnapshot(s.matchStats);if(duel()&&Number.isFinite(s.matchStats?.kills))jtSquadKills=s.matchStats.kills;jtStatsPing(rtt);"),
 ("if(duel()&&e.eliminated)jtSquadKills++;", "if(duel()&&e.eliminated&&!Number.isFinite(s.matchStats?.kills))jtSquadKills++;"),
 ("jtMissionMatch(won,duel()?'duel':'x1',true)", "jtMissionMatch(won,onlineMode(),true)"),
 ("if(page==='friends'||page==='rooms'||page==='duel')", "if(page==='friends'||page==='rooms'||page==='duel'||page==='cs4')"),
 ("(page==='friends'||page==='rooms'||page==='duel')", "(page==='friends'||page==='rooms'||page==='duel'||page==='cs4')"),
])
# Startup still applies all existing validated patches; only cap team room routine polling at 100ms.
patch('server.cjs',[('["online","timer=setInterval(poll,75)","timer=setInterval(poll,50)"]','["online","timer=setInterval(poll,75)","timer=setInterval(poll,cs4()?100:50)"]')])
