from pathlib import Path
import sys
d=Path(sys.argv[1])
p=d/'index.html';s=p.read_text()
def rep(a,b):
 global s
 assert s.count(a)==1,(a[:100],s.count(a))
 s=s.replace(a,b,1)
# Based on user-provided geometric blueprint (not an external asset).
arena="""// Arena de Ferro — layout from the HTML Rioz supplied: symmetric containers,
// initial crates, central platform and side covers. Scale to existing 35 x 47
// playable bounds so the purchase shield, minimap and closing zone stay aligned.
const jtFerroLayout=[
 [-17.5,0,.5,48,6,'boundary'],[17.5,0,.5,48,6,'boundary'],[0,-23.5,35,.5,6,'boundary'],[0,23.5,35,.5,6,'boundary'],
 [-8,10.9,7,2.8,2.8,'red'],[8,10.9,7,2.8,2.8,'blue'],[0,13.8,3.2,2.2,1.5,'crate'],
 [8,-10.9,7,2.8,2.8,'red'],[-8,-10.9,7,2.8,2.8,'blue'],[0,-13.8,3.2,2.2,1.5,'crate'],
 [0,0,6,6,1.2,'platform'],[-11,0,2.4,2.4,2.4,'cover'],[11,0,2.4,2.4,2.4,'cover']
];
function jtArenaFerro(){
 const palette={boundary:[.20,.27,.36],red:[.73,.17,.14],blue:[.04,.41,.64],crate:[.83,.40,.09],platform:[.31,.35,.39],cover:[.70,.48,.20]},edge=[.19,.22,.25],line=[.82,.74,.44];
 deco(0,-.15,0,36,.3,48,[.36,.40,.45]);
 for(let x=-16;x<=16;x+=4)deco(x,.008,0,.026,.016,46,[.27,.30,.34]);
 for(let z=-22;z<=22;z+=4)deco(0,.008,z,34,.016,.027,[.27,.30,.34]);
 for(const [x,z,w,l,h,type] of jtFerroLayout){
  const color=palette[type];block(x,z,w,l,h,color);
  if(type==='red'||type==='blue'){
   const dim=color.map(v=>v*.65);
   for(let u=-w/2+.35;u<w/2;u+=.60)for(const side of [-1,1])deco(x+u,h/2,z+side*(l/2+.022),.065,h-.23,.065,dim);
   for(const side of [-1,1]){for(const dz of [-l/2+.3,0,l/2-.3])deco(x+side*(w/2+.02),h/2,z+dz,.065,h-.22,.075,dim);deco(x,h-.08,z+side*(l/2),w,.14,.13,edge);deco(x+side*(w/2),h-.08,z,.13,.14,l,edge);}
   for(const side of [-1,1])deco(x+w/2+.045,h/2,z+side*.32,.09,h-.25,.07,edge);
   deco(x,h+.012,z,w-.10,.024,l-.10,dim);
  }else if(type==='crate'||type==='cover'){
   for(const side of [-1,1]){deco(x+side*(w/2+.012),h/2,z,.06,h+.01,l+.02,edge);deco(x,h/2,z+side*(l/2+.012),w+.02,h+.01,.06,color.map(v=>v*.73));deco(x,h-.10,z+side*(l/2+.04),w,.12,.07,edge)}
   deco(x,h+.012,z,w-.1,.024,l-.1,color.map(v=>v*.85));
  }else if(type==='platform'){
   for(const side of [-1,1]){deco(x+side*(w/2-.09),h+.016,z,.10,.032,l-.15,line);deco(x,h+.016,z+side*(l/2-.09),w-.15,.032,.10,line);}
   deco(x,h+.012,z,1.4,.024,.18,line);
  }else{if(w<1){for(let j=-20;j<=20;j+=5)deco(x-Math.sign(x)*.26,3,j,.08,6,.20,edge);}else{for(let j=-15;j<=15;j+=5)deco(j,3,z-Math.sign(z)*.26,.20,6,.08,edge)}}
 }
 for(const s of [-1,1]){for(const x of [-15,15])deco(x,.016,s*12,.13,.025,15,line);deco(0,.018,s*19.25,9,.03,.15,s===1?palette.blue:palette.red);for(let x=-4;x<=4;x+=.8)deco(x,.02,s*20,.45,.025,.12,line,.5);}
}
function jtGladiatorMapName(id=jtValeActiveMap){return id==='ferro'?'Arena de Ferro':id==='vale'?'Gasoduto — Rota Dupla':'Coliseu de Aço'}
"""
rep("let valeSelectedV36=true,valeActiveV36=false,valeOriginalV36=null;",arena+"let valeSelectedV36=true,valeActiveV36=false,valeOriginalV36=null,jtValeSelection='ferro',jtValeActiveMap='steel';")
rep("function valeSwitchV36(active){active=!!active;if(active===valeActiveV36)return;if(active){valeOriginalV36={boxes:staticBoxes,solid};staticBoxes=[];solid=[];jtGasoduto(deco,block);}else if(valeOriginalV36){staticBoxes=valeOriginalV36.boxes;solid=valeOriginalV36.solid;valeOriginalV36=null;}valeActiveV36=active;}",
    "function valeSwitchV36(active){const next=active==='ferro'||active==='vale'?active:active===true?jtValeSelection:'steel';if(next===jtValeActiveMap)return;if(valeOriginalV36){staticBoxes=valeOriginalV36.boxes;solid=valeOriginalV36.solid;valeOriginalV36=null;}if(next!=='steel'){valeOriginalV36={boxes:staticBoxes,solid};staticBoxes=[];solid=[];if(next==='ferro')jtArenaFerro();else jtGasoduto(deco,block);}jtValeActiveMap=next;valeActiveV36=next!=='steel';}")
rep("[['steel','Coliseu de Aço'],['vale','Gasoduto — Rota Dupla']]","[['ferro','Arena de Ferro · NOVO'],['steel','Coliseu de Aço'],['vale','Gasoduto — Rota Dupla']]")
rep("select.value=valeSelectedV36?'vale':'steel';select.onchange=()=>{valeSelectedV36=select.value==='vale';paintLobby();};","select.value=valeSelectedV36?jtValeSelection:'steel';select.onchange=()=>{jtValeSelection=select.value==='steel'?'ferro':select.value;valeSelectedV36=select.value!=='steel';paintLobby();};")
rep("valeSwitchV36(valeSelectedV36&&mode.type==='classic');","valeSwitchV36(mode.type==='rank'?'ferro':mode.type==='classic'&&valeSelectedV36?jtValeSelection:false);")
rep("['Coliseu de Aço','Gasoduto — Rota Dupla','Estação Javali','Terminal Marítimo','Cidade Neon']","['Coliseu de Aço','Gasoduto — Rota Dupla','Estação Javali','Terminal Marítimo','Cidade Neon','Arena de Ferro']")
rep("valeActiveV36?'Gasoduto — Rota Dupla':'Coliseu de Aço';jtStatsBegin","jtGladiatorMapName();jtStatsBegin")
rep("(valeSelectedV36?'GASODUTO · ROTA DUPLA':'COLISEU DE AÇO')+' · 1V1 · '+mode.rounds+' VITÓRIAS',(valeSelectedV36?'GLADIADORES · ROTA DUPLA':'GLADIADORES · 1V1')",
    "jtGladiatorMapName(valeSelectedV36?jtValeSelection:'steel').toUpperCase()+' · 1V1 · '+mode.rounds+' VITÓRIAS','GLADIADORES · '+jtGladiatorMapName(valeSelectedV36?jtValeSelection:'steel').toUpperCase()")
rep("'RANQUEADA SOLO · '+mode.rounds+' VITÓRIAS','RANQUEADA · SOLO'","'ARENA DE FERRO · '+mode.rounds+' VITÓRIAS','RANQUEADA · ARENA DE FERRO'")
rep("Coliseu de aço · 1v1 contra bot","Arena de Ferro · 1v1 contra bot")
rep("V36 · CORRIDA + ANATOMIA","V36 · ARENA DE FERRO + CORRIDA")
p.write_text(s)
# Server room-selectable geometry: old clients or Duel get previous Coliseu, new X1
# requests the new map. An old client cannot enter a new geometry room silently.
p=d/'legacy-server.cjs';s=p.read_text()
ref="""const ferroMap=[[-17.5,0,.5,48,6],[17.5,0,.5,48,6],[0,-23.5,35,.5,6],[0,23.5,35,.5,6],[-8,10.9,7,2.8,2.8],[8,10.9,7,2.8,2.8],[0,13.8,3.2,2.2,1.5],[8,-10.9,7,2.8,2.8],[-8,-10.9,7,2.8,2.8],[0,-13.8,3.2,2.2,1.5],[0,0,6,6,1.2],[-11,0,2.4,2.4,2.4],[11,0,2.4,2.4,2.4]].map(([x,z,w,d,h])=>({x,z,w,d,h,y:0}));
const roomMap=r=>r.mapId==='ferro_v1'&&r.mode!=='duel'?ferroMap:map;
"""
rep("const guns=[",ref+"const guns=[")
rep("[...map,...r.walls.flatMap(gelParts)]","[...roomMap(r),...r.walls.flatMap(gelParts)]")
rep("Math.min(...map.map(b=>ray(o,d,b)))","Math.min(...roomMap(r).map(b=>ray(o,d,b)))")
rep("mode:isDuel(r)?'duel':'x1',capacity:","mode:isDuel(r)?'duel':'x1',mapId:r.mapId==='ferro_v1'&&!isDuel(r)?'ferro_v1':'coliseu',capacity:")
rep("mode:b.mode==='duel'?'duel':'x1',players:[p]","mode:b.mode==='duel'?'duel':'x1',mapId:b.mode!=='duel'&&b.mapVersion==='ferro_v1'?'ferro_v1':'coliseu',players:[p]")
rep("if(r.phase!=='waiting'||r.players.length>=capacity(r))throw fail('Sala já ocupada ou partida iniciada.',409);let p=newPlayer(b.name);","if(r.phase!=='waiting'||r.players.length>=capacity(r))throw fail('Sala já ocupada ou partida iniciada.',409);if(r.mapId==='ferro_v1'&&b.mapVersion!=='ferro_v1')throw fail('Atualize o jogo antes de entrar nesta arena.',409);let p=newPlayer(b.name);")
p.write_text(s)
p=d/'online.js';s=p.read_text()
rep("Coliseu de Aço · jogue em uma sala privada por código.","Arena de Ferro (X1) · Coliseu de Aço (2v2) · sala privada por código.")
rep("goal:g,mode:$('jtMode')?.value||'x1'","goal:g,mode:$('jtMode')?.value||'x1',mapVersion:'ferro_v1'")
rep("if(!roundId)jtStatsBegin(duel()?'duel':'x1','Coliseu de Aço');","if(!roundId)jtStatsBegin(duel()?'duel':'x1',s.mapId==='ferro_v1'&&!duel()?'Arena de Ferro':'Coliseu de Aço');")
rep("brRestore();SPAWN_Z=myTeam()?18:-18;resetRound();","brRestore();if(s.mapId==='ferro_v1'&&!duel())valeSwitchV36('ferro');SPAWN_Z=myTeam()?18:-18;resetRound();")
rep("$('gameModeTag').textContent=duelLabel()+' · '+s.code;","$('gameModeTag').textContent=duelLabel()+' · '+(s.mapId==='ferro_v1'?'ARENA DE FERRO · ':'')+s.code;")
p.write_text(s)
