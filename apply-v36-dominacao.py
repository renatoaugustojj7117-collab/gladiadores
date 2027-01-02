from pathlib import Path
import sys
p=Path(sys.argv[1]);s=p.read_text()
def rep(a,b):
 global s
 assert s.count(a)==1,(a[:100],s.count(a))
 s=s.replace(a,b)
rep("let jtSquadActive=false,jtSquadBlue=[],jtSquadRed=[],jtSquadKills=0,jtSquadTerrain=null;", """let jtSquadActive=false,jtSquadBlue=[],jtSquadRed=[],jtSquadKills=0,jtSquadTerrain=null;
let jtDomActive=false,jtDomZones=[],jtDomClock=0,jtDomResult='',jtDomNoticeUntil=0;
const JT_DOM_GOAL=100,JT_DOM_DURATION=150,JT_DOM_RESPAWN=4,JT_DOM_CAPTURE=2;
const jtDomNames=['A','B','C'],jtDomColors=[[.18,.78,1],[1,.30,.22],[1,.79,.20]];
function jtDomColor(z){return z.contested?jtDomColors[2]:z.owner<0?[.80,.83,.88]:jtDomColors[z.owner]}
function jtDomStart(){jtDomActive=true;jtDomResult='';jtDomNoticeUntil=0;jtDomZones=[-10,0,10].map((x,i)=>({x,z:0,r:i===1?4:3.4,owner:-1,capturing:-1,progress:0,contested:false,counts:[0,0]}));jtDomClock=0;}
function jtDomInside(a,z){return a.hp>0&&Math.hypot(a.x-z.x,a.z-z.z)<=z.r;}
function jtDomReset(){
 time=JT_DOM_DURATION;goal=JT_DOM_GOAL;score=[0,0];roundCash=500;notice='DOMINAÇÃO · CAPTURE A, B OU C';
 for(const [team,actors] of [jtSquadBlue,jtSquadRed].entries())for(const [i,a] of actors.entries()){a.domSpawn=[a.x,a.z];a.domIndex=i;a.domRespawn=0;a.domSlot=a.x < -4?0:a.x>4?2:1;}
}
function jtDomRespawns(dt){
 for(const a of [...jtSquadBlue,...jtSquadRed]){
  if(a.hp>0){a.domRespawn=0;continue}
  if(!a.domRespawn)a.domRespawn=JT_DOM_RESPAWN;
  a.domRespawn=Math.max(.00001,a.domRespawn-dt);
  if(a.domRespawn>.00002)continue;
  const [sx,sz]=a.domSpawn;let spot=null;
  for(const x of [sx,sx-2,sx+2,0,-9,9,-4,4]){
   if(Math.abs(x)>=16||obstacles().some(b=>b.y<1.65&&overlap(x,sz,b,.45)))continue;
   if([...jtSquadBlue,...jtSquadRed].some(p=>p!==a&&p.hp>0&&Math.hypot(p.x-x,p.z-sz)<.9))continue;
   spot=x;break;
  }
  if(spot===null)continue;
  Object.assign(a,actor(spot,sz,a.squadAlly?0:Math.PI),{domRespawn:0,shotCD:1,pathCD:0,path:[],target:null,motionV:[0,0],visualYaw:undefined});
  if(a===player){yaw=0;pitch=-.055;crouching=false;aiming=false;fireHeld=false;runTouch=false;sprinting=false;reloadT=0;fireCD=0;ammo=weapons.map(w=>w.mag);reserve=weapons.map(w=>w.reserve);medCount=2;gelCount=gelPurchased;notice='VOCÊ VOLTOU · CAPTURE AS ZONAS';jtDomNoticeUntil=elapsed+1.5;}
 }
}
function jtDomStep(dt){
 if(!jtDomActive||prepActive()||state!=='play')return;
 if(player.hp<=0)notice='RETORNO EM '+Math.ceil(player.domRespawn||JT_DOM_RESPAWN)+'s';else if(jtDomNoticeUntil&&elapsed>=jtDomNoticeUntil){jtDomNoticeUntil=0;if(notice==='VOCÊ VOLTOU · CAPTURE AS ZONAS')notice='';}
 for(const z of jtDomZones){
  const b=jtSquadBlue.filter(a=>jtDomInside(a,z)).length,r=jtSquadRed.filter(a=>jtDomInside(a,z)).length,team=b&&!r?0:r&&!b?1:-1;
  z.counts=[b,r];z.contested=!!(b&&r);
  if(team<0||team===z.owner){z.capturing=-1;z.progress=0;}
  else{if(z.capturing!==team){z.capturing=team;z.progress=0}z.progress+=dt;if(z.progress>=JT_DOM_CAPTURE){z.owner=team;z.capturing=-1;z.progress=0}}
 }
 jtDomClock+=dt;
 while(jtDomClock>=1){jtDomClock-=1;for(const z of jtDomZones)if(z.owner>=0&&!z.contested&&(z.capturing<0||z.capturing===z.owner))score[z.owner]=Math.min(JT_DOM_GOAL,score[z.owner]+1);}
 if(score.some(n=>n>=JT_DOM_GOAL)||time<=0){
  jtDomResult=score[0]===score[1]?'EMPATE':score[0]>score[1]?'VITÓRIA DA EQUIPE AZUL':'VITÓRIA DA EQUIPE VERMELHA';
  notice=jtDomResult+' · '+score.join(' × ');state='round';roundDelay=3;fireHeld=false;runTouch=false;sprinting=false;jtEmoteClose();
 }
}
function jtDomBotDestination(a){
 const zone=jtDomZones[a.domSlot],i=a.domIndex;
 // Different open positions on each point: no bots aim for the central obstacle.
 const x=zone.x+(i===3?1.5:0),z=(a.squadAlly?-1:1)*(zone.x===0?2.7:1.1);
 return {x,z};
}
function jtDomRender(){
 for(const z of jtDomZones){
  const c=jtDomColor(z),n=16,step=Math.PI*2/n;
  for(let i=0;i<n;i++){const q=(i+.5)*step;box(z.x+Math.sin(q)*z.r,.055,z.z+Math.cos(q)*z.r,2*z.r*Math.tan(step/2),.075,.12,c,q,1);}
  for(const dx of [-1,1])box(z.x+dx*z.r,.55,z.z,.12,1.05,.12,c,0,1);
 }
}
function jtDomHud(){
 const panel=$('jtDomHUD');panel.hidden=!jtDomActive||state==='menu';if(!jtDomActive)return;
 jtHudText('round','DOMINAÇÃO · PRIMEIRO A 100');
 for(const [i,z] of jtDomZones.entries()){
  const el=$('jtDom'+i),status=z.contested?'DISPUTA':z.capturing>=0?Math.floor(z.progress/JT_DOM_CAPTURE*100)+'%':z.owner<0?'LIVRE':z.owner===0?'AZUL':'VERM.';
  const side=z.contested?'contested':z.capturing>=0?String(z.capturing):String(z.owner);
  if(el.dataset.side!==side)el.dataset.side=side;
  jtHudText('jtDom'+i,jtDomNames[i]+' · '+status);
 }
 if(state==='play'){
  if(!prepActive()&&player.hp>0){const z=jtDomZones.find(z=>jtDomInside(player,z));jtHudText('safeStatus',z?(z.contested?'ZONA '+jtDomNames[jtDomZones.indexOf(z)]+' EM DISPUTA':'NA ZONA '+jtDomNames[jtDomZones.indexOf(z)]):'CAPTURE A, B OU C · SEM SAFE');}else jtHudText('safeStatus','CAPTURE A, B OU C · SEM SAFE');
 }
}
function jtDomMap(X,Z){for(const [i,z] of jtDomZones.entries()){const c=jtDomColor(z);mx.save();mx.strokeStyle='rgb('+c.map(v=>Math.round(v*255)).join(',')+')';mx.lineWidth=2;mx.beginPath();mx.ellipse(X(z.x),Z(z.z),z.r*3.15,z.r*2.85,0,0,Math.PI*2);mx.stroke();mx.fillStyle='#fff';mx.font='bold 10px Arial';mx.textAlign='center';mx.fillText(jtDomNames[i],X(z.x),Z(z.z)+3);mx.restore();}}
""")
rep("function jtSquadStop(){jtSquadActive=false;", "function jtSquadStop(){jtDomActive=false;jtDomZones=[];$('jtDomHUD').hidden=true;jtSquadActive=false;")
rep("if(jtSquadActive)jtSquadReset();if(jtTrainActive)","if(jtSquadActive)jtSquadReset();if(jtDomActive)jtDomReset();if(jtTrainActive)")
rep("function jtSquadResult(){const", "function jtSquadResult(){if(jtDomActive)return false;const")
rep("function jtSquadSafe(dt,preparing){if(preparing", "function jtSquadSafe(dt,preparing){if(jtDomActive){if(!preparing)jtDomRespawns(dt);return;}if(preparing")
rep("if(player.hp<=0&&state==='play')$('notice').textContent='ELIMINADO · ACOMPANHANDO EQUIPE';", "if(!jtDomActive&&player.hp<=0&&state==='play')$('notice').textContent='ELIMINADO · ACOMPANHANDO EQUIPE';")
rep("function jtSquadTime(){if(time", "function jtSquadTime(dt){if(jtDomActive){jtDomStep(dt);return;}if(time")
assert s.count('jtSquadTime();')==2
s=s.replace('jtSquadTime();','jtSquadTime(dt);')
rep("if(state==='round'){roundDelay-=dt;if(roundDelay<=0){if(score.some", "if(state==='round'){roundDelay-=dt;if(roundDelay<=0){if(jtDomActive){const msg=jtDomResult+' · '+score.join(' × ')+' · DOMINAÇÃO CONTRA BOTS (SEM XP)';matchEnded=true;hasGame=false;showMenu(msg);$('start').textContent='COMEÇAR';return;}if(score.some")
rep("if(a.hp<=0)continue;const others=jtSquadAlive(a.squadAlly?jtSquadRed:jtSquadBlue);if(!others.length)break;", "if(a.hp<=0)continue;const others=jtSquadAlive(a.squadAlly?jtSquadRed:jtSquadBlue);if(!others.length&&!jtDomActive)break;")
rep("let target=others.slice().sort((p,q)=>dist(p)-dist(q))[0];a.target=target;", "let target=others.slice().sort((p,q)=>dist(p)-dist(q))[0]||(jtDomActive?{...jtDomBotDestination(a),y:0,hp:0}:null);a.target=target.hp>0?target:null;")
rep("if(!visible||needs){\n   if(a.pathCD", """if(jtDomActive){
   const dest=jtDomBotDestination(a);tx=dest.x;tz=dest.z;
   if(Math.hypot(tx-a.x,tz-a.z)>.8){
    if(clearLine([a.x,.7,a.z],[tx,.7,tz]))a.path=[];
    else{
    if(a.pathCD<=0){a.path=jtSquadPath(a,dest);a.pathCD=.95+Math.random()*.35;}
    while(a.path.length&&Math.hypot(a.path[0][0]-a.x,a.path[0][1]-a.z)<.65)a.path.shift();
    if(a.path.length)[tx,tz]=a.path[0];
    }
   }else{a.path=[];tx=a.x;tz=a.z;}
  }else if(!visible||needs){
   if(a.pathCD""")
rep("if(a.shotCD<=0&&visible&&d<30){","if(a.shotCD<=0&&target.hp>0&&visible&&d<30){")
rep("if(!jtTrainActive)drawSafe()", "if(jtDomActive)jtDomRender();else if(!jtTrainActive)drawSafe()")
rep("if(!jtTrainActive&&(state!=='menu'||hasGame))", "if(!jtDomActive&&!jtTrainActive&&(state!=='menu'||hasGame))")
rep("else if(jtSquadActive)jtSquadMap(X,Z);", "else if(jtSquadActive){if(jtDomActive)jtDomMap(X,Z);jtSquadMap(X,Z);}")
rep("function paintSafe(){const e=$('safeStatus'),b=", "function paintSafe(){const e=$('safeStatus');if(jtDomActive){e.hidden=state!=='play';e.classList.remove('outside');return;}const b=")
rep("jtSquadHud();jtTrainHud();}", "jtSquadHud();jtTrainHud();jtDomHud();}")
rep("if(jtTrainActive||brActive){jtStatsRun=null;jtLastStatsResult=null;", "if(jtDomActive||jtTrainActive||brActive){jtStatsRun=null;jtLastStatsResult=null;")
rep("if(mode.type==='cs')jtSquadStart();if(mode.type==='train')", "if(mode.type==='cs')jtSquadStart();if(mode.type==='dom'){jtSquadActive=true;jtSquadKills=0;jtSquadMapActive='station';jtSquadArena();jtDomStart();$('jtSquadMapHud').textContent='ESTAÇÃO JAVALI';}if(mode.type==='train')")
rep("cs:{rounds:4},train:{rounds:1}","cs:{rounds:4},dom:{rounds:100},train:{rounds:1}")
rep("cs:['CONTRA SQUAD 4V4',", "dom:['DOMINAÇÃO 4V4','ESTAÇÃO JAVALI · CONTRA BOTS · 100 PONTOS','DOMINAÇÃO · 4V4 CONTRA BOTS'],cs:['CONTRA SQUAD 4V4',")
rep("+'</div><div class=\"tile\"><b>CAMPO DE TREINAMENTO</b><span class=\"muted\">8 armas", "+'</div><div class=\"tile jtDomTile\"><b>DOMINAÇÃO 4V4 · NOVO</b><span class=\"muted\">Capture A, B e C sem rivais por 2s · Estação Javali · 7 bots · retorno em 4s · 100 pts ou 2:30 · sem XP/Dimas</span>'+btn('SELECIONAR','mode:dom','goldBtn')+'</div><div class=\"tile\"><b>CAMPO DE TREINAMENTO</b><span class=\"muted\">8 armas")
rep('<div id="jtTeamHUD" hidden>', '<div id="jtDomHUD" hidden><b id="jtDom0">A · LIVRE</b><b id="jtDom1">B · LIVRE</b><b id="jtDom2">C · LIVRE</b></div><div id="jtTeamHUD" hidden>')
rep('</style><style>\n#jtTeamHUD[hidden]', '''</style><style>
#jtDomHUD[hidden]{display:none!important}#jtDomHUD{position:absolute;top:80px;left:50%;transform:translateX(-50%);display:flex;gap:4px;pointer-events:none;z-index:12;white-space:nowrap;font:700 10px Arial;color:#eef4ff}
#jtDomHUD b{padding:4px 7px;border:1px solid #b9c4d0;background:#17263bdf;border-radius:5px;min-width:57px;text-align:center}
#jtDomHUD b[data-side="0"]{border-color:#67dcff;background:#104966;color:#c3f5ff}
#jtDomHUD b[data-side="1"]{border-color:#ff795f;background:#6d2e31;color:#ffc5b7}
#jtDomHUD b[data-side="contested"]{border-color:#ffd269;background:#6c501a;color:#fff1b7}
.jtDomTile{border-color:#ffc858!important;background:linear-gradient(145deg,#203e50,#142638)!important}
@media(max-height:460px){#jtDomHUD{top:86px;font-size:9px;gap:3px}#jtDomHUD b{padding:3px 5px;min-width:49px}}
#jtTeamHUD[hidden]''')
p.write_text(s)
