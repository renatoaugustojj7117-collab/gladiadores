from pathlib import Path
import sys
base=Path(sys.argv[1])
def patch(file, pairs):
 p=base/file;s=p.read_text()
 for a,b in pairs:
  n=s.count(a)
  assert n==1,(file,a[:100],n)
  s=s.replace(a,b)
 p.write_text(s)
patch('index.html',[
 ("#jtEmoteWheel p{margin:6px", "#jtLobbyEmote{position:absolute;left:50%;bottom:15%;transform:translateX(-50%);z-index:2;background:#132638ed;border:1px solid #7defff;color:#d9fffa;border-radius:8px;padding:7px 13px;font:bold 12px Arial;cursor:pointer;pointer-events:auto}#menu.paused #jtLobbyEmote{display:none}#jtEmoteWheel .jtEmoteChoices button:nth-child(4) span{color:#ffdc77}#jtEmoteWheel .jtEmoteChoices button:nth-child(5) span{color:#ff8dbf}#jtEmoteWheel .jtEmoteChoices button:nth-child(6) span{color:#83f8cc}@media(max-height:480px){#jtLobbyEmote{bottom:13%;font-size:10px;padding:5px 8px}}@media(max-width:560px) and (orientation:portrait){#jtLobbyEmote{bottom:30%}}\n#jtEmoteWheel p{margin:6px"),
 ('<div id="lobbyNote">','<button id="jtLobbyEmote" aria-label="Experimentar emotes">✦ EMOTES</button><div id="lobbyNote">'),
 ('RITMO NEON</button></div><p>1 / 2 / 3 ou toque · mover cancela','RITMO NEON</button><button data-emote="4"><span>★</span>CAMPEÃO</button><button data-emote="5"><span>♥</span>CORAÇÃO</button><button data-emote="6"><span>✺</span>ÓRBITA</button></div><p id="jtEmoteHint">1–6 ou toque · mover cancela'),
 ("V36 · ARENA DE FERRO + CORRIDA","V36 · 6 EMOTES + ARENA DE FERRO"),
 ("const jtEmoteNames=['','ESTANDARTE','SAUDAÇÃO','RITMO NEON'];let jtEmoteRestoreLook=false;", "const jtEmoteNames=['','ESTANDARTE','SAUDAÇÃO','RITMO NEON','CAMPEÃO','CORAÇÃO','ÓRBITA'];let jtEmoteRestoreLook=false;\nfunction jtLobbyEmoteReady(){return state==='menu'&&!hasGame&&!!onlineIdentity&&$('lobbyModal').hidden&&$('matchSearch').hidden&&$('accountGate').hidden&&$('loadingScreen').hidden}\nfunction jtLobbyEmoteToggle(){if(!jtLobbyEmoteReady())return;if(jtEmoteIsOpen()){jtEmoteClose();return}if(hero.emoteT>0){hero.emoteT=0;return}$('jtEmoteHint').textContent='Experimente grátis · 1–6 ou toque';$('jtEmoteWheel').hidden=false;}"),
 ("function jtEmoteChoose(id){if(state", "function jtEmoteChoose(id){if(jtLobbyEmoteReady()&&jtEmoteNames[id]){jtEmoteClose();hero.emoteId=id;hero.emoteT=INTRO_EMOTE_DURATION;return}if(state"),
 ("aiming=false;$('jtEmoteWheel').hidden=false;paintEmote()", "aiming=false;$('jtEmoteHint').textContent='1–6 ou toque · mover cancela';$('jtEmoteWheel').hidden=false;paintEmote()"),
 ("if(a.emoteId===3)return -1.45+sign*.92*Math.sin(t*16);", "if(a.emoteId===3)return -1.45+sign*.92*Math.sin(t*16);if(a.emoteId===4)return -2.45-.30*Math.sin(t*20+sign*.4);if(a.emoteId===5)return -2.72+.12*Math.sin(t*9);if(a.emoteId===6)return -1.1+sign*.6*Math.sin(t*14);"),
 ("function jtEmoteLeg(a,sign){if(a.emoteId===3)", "function jtEmoteLeg(a,sign){const t=emoteProgress(a);if(a.emoteId===4)return sign*.12*Math.sin(t*20);if(a.emoteId===5)return 0;if(a.emoteId===6)return sign*.26*Math.sin(t*14);if(a.emoteId===3)"),
 ("function drawIntroEmote(a){if(!(a.emoteT>0)||a.hp<=0)return;", """function jtDrawExpandedEmote(a){const t=emoteProgress(a),f=emoteBlend(a);if(f<=0)return;const pt=(x,y,z)=>avatarLocal(a,x,y,z),gold=[1,.78,.23],pink=[1,.23,.52],mint=[.14,1,.74],blue=[.20,.65,1];
 if(a.emoteId===4){for(let i=0;i<12;i++){const th=i*Math.PI/6+t*2,rad=.64+.28*Math.sin(Math.PI*t);box(a.x+Math.cos(th)*rad,a.y+.04+((t*1.65+i/12)%1)*1.55,a.z+Math.sin(th)*rad,.08*f,.16*f,.08*f,i%2?gold:[1,.96,.65],th,1)}const y=2.14+.07*Math.sin(t*15);for(let i=-2;i<=2;i++)box(...pt(i*.10,y+Math.abs(i%2)*.13,0),.09*f,.14*f,.08*f,gold,a.angle,1);}
 if(a.emoteId===5){const pulse=(.50+.09*Math.sin(t*13))*f;for(let i=0;i<24;i++){const th=i*Math.PI/12,x=16*Math.sin(th)**3/19,y=(13*Math.cos(th)-5*Math.cos(th*2)-2*Math.cos(th*3)-Math.cos(th*4))/19;box(...pt(x*pulse,1.90+y*pulse,.15),.09*f,.09*f,.09*f,i%3?pink:[1,.67,.81],a.angle,1)}}
 if(a.emoteId===6){for(let i=0;i<20;i++){const th=i*Math.PI/10+t*9,rad=.68+.17*Math.sin(t*8);box(a.x+rad*Math.cos(th),a.y+1.05+.65*Math.sin(th),a.z+rad*Math.sin(th),.08*f,.09*f,.08*f,i%2?mint:blue,th,1)}for(let i=0;i<8;i++){const th=i*Math.PI/4-t*10;box(a.x+.94*Math.cos(th),a.y+.035,a.z+.94*Math.sin(th),.11*f,.03,.11*f,mint,th,1)}}}
function drawIntroEmote(a){if(!(a.emoteT>0)||a.hp<=0)return;if(a.emoteId>=4&&a.emoteId<=6){jtDrawExpandedEmote(a);return;}"""),
 ("if(key.startsWith('braco')&&a!==hero)", "if(key.startsWith('braco')&&(a!==hero||a.emoteT>0))"),
 ("const spread=a===hero&&arm?sg*(jtPreviewId?.065:.15):0;", "const spread=arm&&a.emoteT>0&&a.emoteId>=4?sg*emoteBlend(a)*(a.emoteId===5?-.34:a.emoteId===4?.18:.64):a===hero&&arm?sg*(jtPreviewId?.065:.15):0;"),
 ("if(a===hero){motion.bend=0;motion.lean=0;}", "if(a===hero){motion.bend=0;motion.lean=0;}if(arm&&a.emoteT>0&&a.emoteId>=4){motion.hinge=1.08;motion.bend=emoteBlend(a)*(a.emoteId===5?-.6:a.emoteId===4?-.75:-.30)}"),
 ("""const d=Math.hypot(...offset),hit=obstacleRay(center,norm(offset));const target=add(center,mul(offset,Math.min(1,Math.max(.12,(hit-.18)/d))));cam=cam.map((x,i)=>x+(target[i]-x)*k);dir=norm(sub(add(center,mul(side,.32)),cam));""","""const cameraAt=off=>{const d=Math.hypot(...off),hit=obstacleRay(center,norm(off));return add(center,mul(off,Math.min(1,Math.max(.10,(hit-.25)/d))))};const visible=pos=>{const foot=[player.x,player.y+.2,player.z],v=sub(pos,foot);return obstacleRay(foot,norm(v))>Math.hypot(...v)-.12};let target=cameraAt(offset);if(!visible(target)||Math.hypot(...sub(target,center))<2.5){for(const sign of [1,-1]){const candidate=cameraAt(add(mul(front,2.7),add(mul(side,sign*2.8),[0,.7,0])));if(visible(candidate)&&Math.hypot(...sub(candidate,center))>2.4){target=candidate;break}}}const blended=cam.map((x,i)=>x+(target[i]-x)*k),off=sub(blended,center);cam=Math.hypot(...off)>.01?cameraAt(off):target;dir=norm(sub(center,cam));"""),
 ("drawLobbyPlatform();character(hero,false)", "drawLobbyPlatform();character(hero,false);drawIntroEmote(hero)"),
 ("function update(dt){elapsed+=dt;", "function update(dt){elapsed+=dt;if(state==='menu'&&!hasGame){hero.emoteT=jtLobbyEmoteReady()?Math.max(0,hero.emoteT-dt):0;if(!jtLobbyEmoteReady()&&jtEmoteIsOpen())jtEmoteClose();}"),
 ("function beginMatch(){", "function beginMatch(){jtEmoteClose();hero.emoteT=0;"),
 ("function showMenu(msg=''){jtEmoteClose();", "function showMenu(msg=''){jtEmoteClose();hero.emoteT=0;"),
 ("document.querySelectorAll('#jtEmoteWheel [data-emote]').forEach", "document.body.append($('jtEmoteWheel'));$('jtLobbyEmote').onclick=jtLobbyEmoteToggle;document.querySelectorAll('#jtEmoteWheel [data-emote]').forEach"),
 ("pause();return}if(state!=='play')return;if(e.code==='F2'", "pause();return}if(state==='menu'&&jtLobbyEmoteReady()&&!e.repeat&&!['INPUT','TEXTAREA'].includes(e.target?.tagName)){if(e.code==='KeyV'){e.preventDefault();jtLobbyEmoteToggle();return}if(jtEmoteIsOpen()&&/^Digit[1-6]$/.test(e.code)){e.preventDefault();jtEmoteChoose(+e.code.slice(-1));return}}if(state!=='play')return;if(e.code==='F2'"),
 ("jtEmoteIsOpen()&&/^Digit[123]$/.test", "jtEmoteIsOpen()&&/^Digit[1-6]$/.test"),
])
patch('online.js', [('[1,2,3].includes(v.emoteId)','[1,2,3,4,5,6].includes(v.emoteId)'),('[1,2,3].includes(other.emoteId)','[1,2,3,4,5,6].includes(other.emoteId)')])
patch('legacy-server.cjs',[('[1,2,3].includes(id)','[1,2,3,4,5,6].includes(id)')])
