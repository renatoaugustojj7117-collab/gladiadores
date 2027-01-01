'use strict';
const fs=require('node:fs'),p=process.argv[2]||'index.html';
let h=fs.readFileSync(p,'utf8');
function rep(a,b){if(h.split(a).length!==2)throw Error('Anchor missing/duplicate: '+a.slice(0,100));h=h.replace(a,b)}
rep('let jtSquadActive=false,jtSquadBlue=[],jtSquadRed=[],jtSquadKills=0,jtSquadTerrain=null;',`let jtSquadActive=false,jtSquadBlue=[],jtSquadRed=[],jtSquadKills=0,jtSquadTerrain=null;
const jtSquadMaps={station:'Estação Javali',terminal:'Terminal Marítimo',rotate:'Rotação automática'};
let jtSquadMapChoice='terminal',jtSquadMapActive='station',jtSquadLastMap='';
try{const q=gameStorage.getItem('jt_squad_map_v36');if(q&&Object.hasOwn(jtSquadMaps,q))jtSquadMapChoice=q;jtSquadLastMap=gameStorage.getItem('jt_squad_last_map_v36')||''}catch{}
function jtSquadMapName(k=jtSquadMapChoice){return jtSquadMaps[k]||jtSquadMaps.station;}
function jtSquadMapPick(k){if(!Object.hasOwn(jtSquadMaps,k))return;jtSquadMapChoice=k;try{gameStorage.setItem('jt_squad_map_v36',k)}catch{}}
function jtSquadChooseMap(){const k=jtSquadMapChoice==='rotate'?(jtSquadLastMap==='terminal'?'station':'terminal'):jtSquadMapChoice;jtSquadMapActive=k;jtSquadLastMap=k;try{gameStorage.setItem('jt_squad_last_map_v36',k)}catch{}return k;}
function jtTerminalArena(){
 staticBoxes=[];solid=[];
 const water=[.08,.32,.43],concrete=[.53,.55,.53],asphalt=[.31,.36,.39],navy=[.10,.24,.36],steel=[.28,.35,.38],cream=[.82,.76,.60],rust=[.69,.29,.17],teal=[.09,.49,.47],yellow=[.95,.72,.13],dark=[.10,.14,.16],blue=[.15,.49,.82],orange=[.85,.32,.13],white=[.76,.83,.82];
 // Water and distant ship silhouettes are scenery only; the pier retains the classic arena extent.
 deco(0,-.49,0,72,.15,86,water,0,.22);
 for(const side of [-1,1]){
  deco(side*27,-.39,0,15,.025,72,[.10,.39,.49],0,.22);
  for(let i=0;i<8;i++){deco(side*(20+(i%3)*3.3),-.35,-32+i*9,3.1,.02,.15,[.31,.64,.67],0,.32);}
  deco(side*27,.35,side*20,7,1.6,19,navy);deco(side*27,1.3,side*20,6.2,.35,16,dark);
  for(let i=0;i<3;i++)deco(side*27,2.2,side*(16+i*4),5.1,1.45,3.5,i%2?rust:teal);
  deco(side*27,4.4,side*28,3.8,4.1,3.5,cream);deco(side*27,6.6,side*28,4,.2,3.7,navy);
  deco(side*27,5.33,side*26.3,3.3,.8,.12,navy);
 }
 deco(0,-.15,0,36,.30,48,concrete);deco(0,.004,0,8,.008,46,asphalt);
 for(let x=-16;x<=16;x+=4)deco(x,.012,0,.035,.024,46,dark);
 for(let z=-22;z<=22;z+=4)deco(0,.013,z,34,.026,.04,dark);
 // Low seawalls keep the water visible, and steel rail tops mark the playable limits.
 for(const s of [-1,1]){
  block(s*17.5,0,.5,48,1.5,concrete);block(0,s*23.5,35,.5,2.6,steel);
  deco(s*17.5,1.56,0,.64,.12,48,yellow);
  for(let z=-21;z<=21;z+=6){deco(s*17.5,2.05,z,.14,1.05,.14,steel);deco(s*17.5,2.55,z,.55,.14,.14,steel)}
  deco(s*17.5,2.55,0,.12,.14,48,steel);
  // Dock gantry, tall beams clear of play. Original maritime silhouette.
  for(const x of [-16.5,16.5]){
   deco(x,3.75,s*12.8,.42,7.5,.68,steel);deco(x,7.4,s*12.8,1.3,.6,1.1,yellow);
   deco(x,1.7,s*12.8,.47,3.2,.73,steel);
  }
  deco(0,7.55,s*12.8,34,.48,1.1,yellow);deco(0,7.9,s*12.8,34,.16,.92,dark);
  for(const x of [-12,-6,0,6,12])deco(x,7.04,s*12.8,1,.12,.42,white,0,.7);
  for(const x of [-14.8,14.8])deco(x,.019,0,.12,.038,43,yellow,0,.12);
  const team=s===-1?blue:orange;
  deco(0,.024,s*20.4,27,.048,.32,team,0,.22);
  for(const x of [-9,-3,0,3,9]){
   deco(x,.025,s*18,2.5,.05,.10,team,0,.22);
   deco(x,.025,s*16.8,.11,.05,2.5,team,0,.22);
  }
 }
 function cargo(x,z,w,d,c,stack=false){
  const ht=stack?5.45:2.75;block(x,z,w,d,ht,c);
  const shade=c.map(v=>v*.66);
  for(let level=0;level<(stack?2:1);level++){
   const y=level*2.73;
   for(const dx of [-1,1]){
    deco(x+dx*(w/2+.01),y+.21,z,.105,.14,d+.04,shade);
    deco(x+dx*(w/2+.01),y+2.55,z,.105,.14,d+.04,shade);
    for(const zz of [-d*.34,0,d*.34])deco(x+dx*(w/2+.012),y+1.38,z+zz,.085,2.3,.09,shade);
   }
   for(const dz of [-1,1]){
    deco(x,y+1.4,z+dz*(d/2+.02),w+.07,.10,.10,shade);
    for(const dx of [-.24,.24])deco(x+dx*w,y+1.38,z+dz*(d/2+.034),.09,2.4,.095,steel);
    deco(x,y+1.83,z+dz*(d/2+.045),w*.47,.37,.09,cream);
   }
  }
  deco(x,ht+.035,z,w+.1,.07,d+.1,shade);
 }
 // Rotationally symmetric cargo yards: broad outer routes, offset inner cover, central customs island.
 for(const s of [-1,1]){
  cargo(s*10.9,s*5.0,3.2,8.2,s<0?rust:teal,true);
  cargo(-s*6.2,s*10.4,5.8,2.8,s<0?teal:rust,false);
  cargo(s*12.5,-s*12.0,2.9,4.7,navy,false);
  block(-s*11.7,s*1.2,2.6,2.1,1.15,cream);deco(-s*11.7,1.20,s*1.2,2.65,.10,2.16,yellow);
  block(s*5.4,s*5.8,1.8,2.4,1.25,steel);deco(s*5.4,1.30,s*5.8,1.9,.10,2.48,yellow);
  block(s*3.0,-s*11.1,1.7,1.7,.82,rust);deco(s*3, .86,-s*11.1,1.76,.08,1.76,cream);
  // Safety chevrons along each cargo bay.
  for(let k=0;k<5;k++)deco(s*(7.6+k*.52),.027,-s*3.6,.16,.054,1.10,yellow,s*.52,.08);
 }
 block(0,0,4.8,4.2,3.6,cream);deco(0,3.72,0,5.2,.24,4.6,steel);
 for(const s of [-1,1]){
  deco(0,2.2,s*2.115,3.65,1.1,.10,navy);deco(0,1.16,s*2.13,1.42,2.2,.12,dark);
  deco(s*2.42,2.2,0,.10,1.05,2.7,navy);deco(s*2.43,1.18,0,.10,.12,3.0,yellow);
  deco(0,3.42,s*2.13,2.5,.22,.13,teal,0,.2);
 }
 jtSquadTerrain=solid.slice();
}
`)
rep('function jtSquadStart(){jtSquadActive=true;jtSquadKills=0;jtSquadArena();}', "function jtSquadStart(){jtSquadActive=true;jtSquadKills=0;const map=jtSquadChooseMap();if(map==='terminal')jtTerminalArena();else jtSquadArena();$('jtSquadMapHud').textContent=jtSquadMapName(map).toUpperCase();}");
rep("bot=jtSquadRed[0];notice='ESTAÇÃO JAVALI · 4V4';","bot=jtSquadRed[0];notice=jtSquadMapName(jtSquadMapActive).toUpperCase()+' · 4V4';")
rep("cs:['CONTRA SQUAD 4V4','ESTAÇÃO JAVALI · EQUIPES COM BOTS · 4 VITÓRIAS','CONTRA SQUAD · 4V4']","cs:['CONTRA SQUAD 4V4',jtSquadMapName().toUpperCase()+' · BOTS · 4 VITÓRIAS','CONTRA SQUAD · 4V4']")
rep("Estação Javali · 7 bots · eliminação em equipe · 4 vitórias","Terminal Marítimo NOVO · Estação Javali · 7 bots · 4 vitórias")
rep("parent.prepend(box);}\nfunction beginMatch()",`parent.prepend(box);jtSquadMapMenu(parent);}
function jtSquadMapMenu(parent){
 const box=document.createElement('div');box.className='tile jtSquadSelect';const title=document.createElement('b');title.textContent='MAPAS — CONTRA SQUAD 4V4';const sel=document.createElement('select');sel.id='jtSquadMapSelect';sel.setAttribute('aria-label','Mapa de Contra Squad 4v4');
 for(const [k,v] of Object.entries(jtSquadMaps)){const o=document.createElement('option');o.value=k;o.textContent=v+(k==='terminal'?' · NOVO':'');sel.append(o)}
 sel.value=jtSquadMapChoice;const desc=document.createElement('div');desc.className='jtSquadMapDesc';const svg=document.createElementNS('http://www.w3.org/2000/svg','svg');svg.setAttribute('viewBox','0 0 104 72');svg.setAttribute('aria-hidden','true');
 const rect=(x,y,w,h,c)=>{const e=document.createElementNS(svg.namespaceURI,'rect');Object.entries({x,y,width:w,height:h,rx:1,fill:c}).forEach(([k,v])=>e.setAttribute(k,v));svg.append(e)};
 function preview(){svg.replaceChildren();rect(0,0,104,72,'#144757');rect(12,3,80,66,'#596776');rect(16,7,72,58,'#354552');rect(20,7,64,6,'#188dcb');rect(20,59,64,6,'#e97c41');
  const terminal=jtSquadMapChoice!=='station';
  if(terminal){rect(44,29,16,14,'#d7c298');rect(22,18,9,20,'#d16b49');rect(73,34,9,20,'#3aabad');rect(61,16,16,7,'#45a6a2');rect(27,49,16,7,'#b76846');rect(20,46,7,10,'#295f85');rect(77,16,7,10,'#295f85');rect(36,23,6,8,'#e0ae49');rect(62,41,6,8,'#e0ae49');}
  else{for(const x of [25,70])for(const z of [20,41])rect(x,z,9,12,z<30?'#3387c1':'#c8744b');rect(45,31,14,7,'#c9b58d');}
  desc.textContent=jtSquadMapChoice==='rotate'?'Alterna entre Terminal e Estação a cada nova partida.':terminal?'NOVO · Píer industrial, guindastes, contêineres empilhados, rotas laterais e alfândega no centro.':'Estação industrial clássica, trilhos, carga e passagem central.';}
 sel.onchange=()=>{jtSquadMapPick(sel.value);preview();paintLobby();};preview();const wrap=document.createElement('div');wrap.className='jtSquadMapPreview';wrap.append(svg,desc);box.append(title,sel,wrap);parent.prepend(box);
}
function beginMatch()`)
rep('id="jtTeamHUD" hidden><b>', 'id="jtTeamHUD" hidden><span id="jtSquadMapHud">ESTAÇÃO JAVALI</span><b>')
rep('#jtTeamHUD b:first-child{color:#72ddff}', '#jtTeamHUD b:nth-child(2){color:#72ddff}#jtSquadMapHud{color:#ffd577;max-width:100px;overflow:hidden;text-overflow:ellipsis;font-size:9px;margin-right:4px}.jtSquadSelect{border-color:#5ba9ba!important;background:linear-gradient(120deg,#183b49,#132332)!important}.jtSquadMapPreview{display:flex;align-items:center;gap:10px;margin-top:7px}.jtSquadMapPreview svg{width:104px;height:72px;flex:none;border:1px solid #89b5ca70;border-radius:5px}.jtSquadMapDesc{font-size:12px;color:#c8e0eb;line-height:1.35}.jtSquadSelect select{margin-top:7px;width:100%}@media(max-height:460px){#jtSquadMapHud{display:none}.jtSquadMapPreview svg{width:84px;height:58px}}')
rep('V36 · MATERIAIS + TREINO + 4V4','V36 · TERMINAL + CORREIO + X1')
fs.writeFileSync(p,h);
