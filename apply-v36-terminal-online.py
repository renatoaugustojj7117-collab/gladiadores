from pathlib import Path
import sys
d=Path(sys.argv[1])
def edit(file,fn):
 p=d/file;s=p.read_text()
 def rep(a,b):
  nonlocal s
  assert s.count(a)==1,(file,a[:120],s.count(a))
  s=s.replace(a,b,1)
 fn(rep);p.write_text(s)
def html(rep):
 rep("const next=active==='ferro'||active==='vale'?active:active===true?jtValeSelection:'steel';","const next=active==='ferro'||active==='vale'||active==='terminal'?active:active===true?jtValeSelection:'steel';")
 rep("if(next==='ferro')jtArenaFerro();else jtGasoduto(deco,block);}jtValeActiveMap=next;valeActiveV36=next!=='steel';","if(next==='ferro')jtArenaFerro();else if(next==='terminal')jtTerminalArena();else jtGasoduto(deco,block);}jtValeActiveMap=next;valeActiveV36=next!=='steel'&&next!=='terminal';")
 rep("8 jogadores reais · Arena de Ferro · sala privada · 4 por equipe","8 jogadores reais · 2 arenas · sala privada · 4 por equipe")
 rep("</head>",'''<style id="jtOnlineArenaStyles">#jtRoomArenaChoice[hidden]{display:none!important}#jtRoomArenaChoice{font-size:11px;color:#bcd7e5;font-weight:bold;text-align:left;display:block}#jtRoomArenaChoice select{margin:4px 0 0!important}#jtRoomMapName{display:block;padding:5px 7px;background:#21465b;color:#a5f5dc;border:1px solid #598998;border-radius:4px;font:bold 11px Arial;white-space:normal}#jtRoomArenaHint{color:#9db7c5;font:10px Arial;line-height:1.3}@media(max-height:475px) and (orientation:landscape){#jtRoomArenaChoice,#jtRoomMapName{font-size:10px}#jtRoomArenaChoice select{margin:2px 0 0!important}#jtRoomArenaHint{font-size:9px}}</style></head>''')
edit('index.html',html)
def server(rep):
 rep("const roomMap=r=>r.mapId==='ferro_v1'&&r.mode!=='duel'?ferroMap:map;",'''// Terminal Marítimo: same 17 gameplay boxes as jtTerminalArena() in index.html.
const terminalMap=[];
for(const s of [-1,1])terminalMap.push({x:s*17.5,z:0,w:.5,d:48,h:1.5,y:0},{x:0,z:s*23.5,w:35,d:.5,h:2.6,y:0});
for(const s of [-1,1])for(const [x,z,w,d,h] of [[s*10.9,s*5,3.2,8.2,5.45],[-s*6.2,s*10.4,5.8,2.8,2.75],[s*12.5,-s*12,2.9,4.7,2.75],[-s*11.7,s*1.2,2.6,2.1,1.15],[s*5.4,s*5.8,1.8,2.4,1.25],[s*3,-s*11.1,1.7,1.7,.82]])terminalMap.push({x,z,w,d,h,y:0});
terminalMap.push({x:0,z:0,w:4.8,d:4.2,h:3.6,y:0});
const cs4Maps=['ferro_v1','terminal_v1'];
const roomMapId=r=>r.mode==='cs4'&&r.mapId==='terminal_v1'?'terminal_v1':r.mapId==='ferro_v1'&&r.mode!=='duel'?'ferro_v1':'coliseu';
const roomMap=r=>roomMapId(r)==='terminal_v1'?terminalMap:roomMapId(r)==='ferro_v1'?ferroMap:map;
const supportsMap=(b,id)=>b.mapVersion===id||Array.isArray(b.mapVersions)&&b.mapVersions.includes(id);''')
 rep("mapId:r.mapId==='ferro_v1'&&r.mode!=='duel'?'ferro_v1':'coliseu',","mapId:roomMapId(r),")
 rep("if(b.mode==='cs4'&&(b.teamVersion!=='cs4_v1'||b.mapVersion!=='ferro_v1'))throw fail('Atualize o jogo para criar Contra Squad online.',409);","if(b.mode==='cs4'&&(b.teamVersion!=='cs4_v1'||!cs4Maps.includes(b.mapVersion)))throw fail('Atualize o jogo para criar Contra Squad online.',409);if(b.mode!=='cs4'&&b.mapVersion==='terminal_v1')throw fail('Terminal Marítimo é exclusivo do Contra Squad 4v4 online.',409);")
 rep("mapId:b.mode!=='duel'&&b.mapVersion==='ferro_v1'?'ferro_v1':'coliseu',","mapId:b.mode==='cs4'?b.mapVersion:b.mode!=='duel'&&b.mapVersion==='ferro_v1'?'ferro_v1':'coliseu',")
 rep("if(r.mapId==='ferro_v1'&&b.mapVersion!=='ferro_v1')throw fail('Atualize o jogo antes de entrar nesta arena.',409);","if(roomMapId(r)!=='coliseu'&&!supportsMap(b,roomMapId(r)))throw fail('Atualize o jogo antes de entrar nesta arena.',409);")
edit('legacy-server.cjs',server)
def online(rep):
 rep("function duelLabel(){","const jtRoomMaps=['ferro_v1','terminal_v1'];\nfunction jtRoomMapName(id){return id==='terminal_v1'?'Terminal Marítimo':id==='ferro_v1'?'Arena de Ferro':'Coliseu de Aço'}\nfunction jtRoomMapChoice(){const e=$('jtRoomArenaChoice');if(e)e.hidden=$('jtMode')?.value!=='cs4'}\nfunction duelLabel(){")
 rep("$('jtSquadMapHud').textContent=cs4()?'ARENA DE FERRO':'DUELO 2V2';","jtSquadMapActive=s.mapId==='terminal_v1'?'terminal':'station';$('jtSquadMapHud').textContent=cs4()?jtRoomMapName(s.mapId).toUpperCase():'DUELO 2V2';")
 rep("<p>Arena de Ferro (X1 e 4v4) · Coliseu de Aço (2v2)</p>","<p>X1 · Arena de Ferro | 2v2 · Coliseu de Aço | 4v4 · 2 arenas</p>")
 rep('<b>CRIAR SALA PRIVADA</b><select id="jtGoal">','<b>CRIAR SALA PRIVADA</b><label id="jtRoomArenaChoice" hidden>ARENA 4V4<select id="jtRoomArena" aria-label="Arena de Contra Squad online"><option value="ferro_v1">Arena de Ferro</option><option value="terminal_v1">Terminal Marítimo · NOVO</option></select></label><select id="jtGoal">')
 rep("$('jtCreate').onclick=()=>connect('create');$('jtJoin').onclick=()=>connect('join');","$('jtMode').onchange=jtRoomMapChoice;jtRoomMapChoice();$('jtCreate').onclick=()=>connect('create');$('jtJoin').onclick=()=>connect('join');")
 rep('<b>ESTADO DA SALA</b><p id="jtRoomStatus"','<b>ESTADO DA SALA</b><strong id="jtRoomMapName"></strong><p id="jtRoomStatus"')
 rep("$('jtRoomCode').value=session.code;","$('jtRoomCode').value=session.code;$('jtRoomMapName').textContent='MAPA · '+jtRoomMapName(session.mapId);")
 rep("const requestedMode=$('jtMode')?.value||'x1';let s=await api('room/'+kind,{name:nick,code,goal:g,mode:requestedMode,mapVersion:'ferro_v1',teamVersion:'cs4_v1'});","const requestedMode=$('jtMode')?.value||'x1',requestedMap=kind==='create'&&requestedMode==='cs4'&&jtRoomMaps.includes($('jtRoomArena')?.value)?$('jtRoomArena').value:'ferro_v1';let s=await api('room/'+kind,{name:nick,code,goal:g,mode:requestedMode,mapVersion:requestedMap,mapVersions:jtRoomMaps,teamVersion:'cs4_v1'});")
 rep("if(kind==='create'&&requestedMode==='cs4'&&s.mode!=='cs4')","if(kind==='create'&&requestedMode==='cs4'&&(s.mode!=='cs4'||s.mapId!==requestedMap))")
 rep("if(s.mode==='cs4'&&(s.capacity!==8||s.mapId!=='ferro_v1'))","if(s.mode==='cs4'&&(s.capacity!==8||!jtRoomMaps.includes(s.mapId)))")
 rep("mode:s.mode||'x1',team:s.team??s.side};","mode:s.mode||'x1',team:s.team??s.side,mapId:s.mapId||'coliseu'};")
 rep("if(!roundId)jtStatsBegin(onlineMode(),s.mapId==='ferro_v1'?'Arena de Ferro':'Coliseu de Aço');","if(!roundId)jtStatsBegin(onlineMode(),jtRoomMapName(s.mapId));")
 rep("brRestore();if(s.mapId==='ferro_v1')valeSwitchV36('ferro');","brRestore();if(s.mapId==='terminal_v1')valeSwitchV36('terminal');else if(s.mapId==='ferro_v1')valeSwitchV36('ferro');")
 rep("duelLabel()+' · '+(s.mapId==='ferro_v1'?'ARENA DE FERRO · ':'')+s.code","duelLabel()+' · '+jtRoomMapName(s.mapId).toUpperCase()+' · '+s.code")
 rep("if(!session||s.rev&&s.rev<=lastRev)return;if(s.rev)lastRev=s.rev;","if(!session||s.rev&&s.rev<=lastRev)return;if((s.mapId||'coliseu')!==session.mapId){leave('Mapa da sala incompatível. Atualize o jogo.');return;}if(s.rev)lastRev=s.rev;")
 rep("$('jtMode').value=v.mode;$('jtCode').value=v.code;","$('jtMode').value=v.mode;jtRoomMapChoice();$('jtCode').value=v.code;")
edit('online.js',online)
