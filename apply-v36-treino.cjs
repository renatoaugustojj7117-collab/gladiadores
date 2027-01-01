'use strict';const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');const file=process.argv[2]||'v35-online/index.html';let s=fs.readFileSync(file,'utf8');
function one(a,b){assert.equal(s.split(a).length,2,'anchor '+a.slice(0,120));s=s.replace(a,b)}
const code=`
let jtTrainActive=false,jtTrainTargets=[],jtTrainMoving=false,jtTrainStats={shots:0,hits:0,bull:0,damage:0},jtTrainTickT=0;
function jtTrainArena(){staticBoxes=[];solid=[];const ground=[.36,.42,.48],dark=[.14,.22,.29],blue=[.17,.40,.59],yellow=[1,.73,.17],teal=[.14,.51,.54];deco(0,-.15,0,36,.3,48,ground);
 for(const k of [-1,1])block(k*17.5,0,.5,48,4,dark);for(const k of [-1,1])block(0,k*23.5,35,.5,4,dark);
 for(let z=-18;z<=18;z+=6){deco(0,.012,z,32,.024,.06,blue);for(const x of [-12,0,12])deco(x,.015,z,.3,.03,.7,yellow);}
 for(const x of [-13.5,13.5]){block(x,-4,2,3,1.05,teal);block(x,1,2,2,1.6,blue);block(x,6,2.4,2.4,.7,yellow);}
 for(const x of [-8,0,8]){deco(x,.025,-15,4.3,.05,2.4,blue,0,.15);deco(x,.032,-13.7,4.3,.064,.15,yellow,0,.4);}
 for(const x of [-15,15])for(const z of [-16,0,16])deco(x,3,z,.16,6,.16,steelTrain);
}
const steelTrain=[.22,.30,.38];
function jtTrainStart(){jtTrainActive=true;jtTrainArena();}
function jtTrainStop(){jtTrainActive=false;jtTrainTargets=[];document.body.classList.remove('jtTraining');$('jtTrainHUD').hidden=true;$('jtTrainPanel').hidden=true;}
function jtTrainReset(){jtTrainTargets=[{x:-8.5,z:-3,y:0,hp:200,flash:0},{x:0,z:1,y:0,hp:200,flash:0},{x:8.5,z:8,y:0,hp:200,flash:0},{x:0,z:17,y:0,hp:200,flash:0}];jtTrainMoving=false;jtTrainTickT=0;jtTrainStats={shots:0,hits:0,bull:0,damage:0};roundOwned=weapons.map(()=>true);ammo=weapons.map(w=>w.mag);reserve=weapons.map(()=>999);weapon=0;player.z=-15;gelCount=3;shieldLeft=0;shopClosed=true;time=90;bot.hp=0;notice='';document.body.classList.add('jtTraining');$('jtTrainPanel').hidden=true;}
function jtTrainRay(o,d){let best={t:Infinity,head:false,actor:null};for(const a of jtTrainTargets){let t=rayBox(o,d,{x:a.x,z:a.z,y:.72,w:1.22,d:.20,h:1.22});if(t<best.t){const hit=add(o,mul(d,t));best={t,head:Math.hypot(hit[0]-a.x,hit[1]-1.33)<.235,actor:a};}}return best;}
function jtTrainShot(hit,wall,range,w){if(hit.actor&&hit.t<wall&&hit.t<range){const damage=hit.head?w.head:w.body;jtTrainStats.hits++;if(hit.head)jtTrainStats.bull++;jtTrainStats.damage+=damage;hit.actor.flash=.20;hitT=.15;damageT=.6;$('damage').textContent=damage+(hit.head?'!':'');$('damage').className=hit.head?'head':'';sound(hit.head?850:450,.06,'sine',.06);}}
function jtTrainTick(dt){jtTrainTickT+=dt;for(const a of jtTrainTargets)a.flash=Math.max(0,a.flash-dt);if(jtTrainMoving&&jtTrainTargets[3])jtTrainTargets[3].x=Math.sin(jtTrainTickT*1.4)*5.5;}
function jtTrainDraw(){for(const a of jtTrainTargets){const f=a.flash>0,white=[.91,.92,.88],red=[.85,.17,.19],dark=[.17,.22,.26];box(a.x,.38,a.z,.12,.76,.12,dark);box(a.x,1.33,a.z,1.32,1.32,.14,dark);for(const [size,c] of [[1.22,white],[.88,red],[.58,white],[.34,f?[.25,1,.55]:red]])box(a.x,1.33,a.z-.09-(1.22-size)*.065,size,size,.028,c,0,f?.8:.05);box(a.x,1.33,a.z+.084,1.18,1.18,.026,white);box(a.x,1.33,a.z+.106,.48,.48,.028,red);box(a.x,.025,a.z,.9,.05,.65,dark);}}
function jtTrainMap(X,Z){for(const a of jtTrainTargets){mx.fillStyle='#ffc94b';mx.beginPath();mx.arc(X(a.x),Z(a.z),3,0,Math.PI*2);mx.fill()}}
function jtTrainHud(){const active=jtTrainActive&&state==='play';$('jtTrainHUD').hidden=!active;if(!active){$('jtTrainPanel').hidden=true;return;}const q=jtTrainStats,put=(id,v)=>{const el=$(id);v=String(v);if(el.textContent!==v)el.textContent=v;};put('jtTrainShots',q.shots);put('jtTrainHits',q.hits);put('jtTrainAccuracy',q.shots?Math.round(q.hits*100/q.shots)+'%':'0%');put('jtTrainBull',q.bull);put('jtTrainDamage',q.damage);put('clock','∞');put('round','CAMPO JAVALI · TREINO LIVRE');put('ps',q.hits);put('bs',q.bull);put('aliveCount',jtTrainTargets.length);put('killCount',q.hits);$('safeStatus').hidden=true;if(reserve[weapon]<50)reserve[weapon]=999;
 for(const b of document.querySelectorAll('#jtTrainPanel [data-train-weapon]'))b.classList.toggle('chosen',Number(b.dataset.trainWeapon)===weapon);
}
function jtTrainPanelToggle(){if(!jtTrainActive||state!=='play')return;const p=$('jtTrainPanel');p.hidden=!p.hidden;if(!p.hidden){setFreeLook(false);if(document.pointerLockElement===cv){manualUnlock=true;document.exitPointerLock()}$('jtTrainSens').value=$('sens').value;$('jtTrainSensVal').textContent=$('sens').value;fireHeld=false;}}
function jtTrainResetStats(){jtTrainStats={shots:0,hits:0,bull:0,damage:0};ammo=weapons.map(w=>w.mag);reserve=weapons.map(()=>999);gelCount=3;walls=[];reloadT=0;updateHUD();}
`;
one('let jtSquadActive=false,',code+'\nlet jtSquadActive=false,');
one('function brRestore(){jtSquadStop();','function brRestore(){jtTrainStop();jtSquadStop();');
one("if(jtSquadActive)brRestore();else valeSwitchV36(false);","if(jtSquadActive||jtTrainActive)brRestore();else valeSwitchV36(false);");
one("resetControls();applyControls();scheduleHud();lock()}","resetControls();applyControls();scheduleHud();if(!jtTrainActive)lock();else{setFreeLook(false);yaw=0;pitch=-.055;}}");
one("if(mode.type==='cs')jtSquadStart();resetRound();","if(mode.type==='cs')jtSquadStart();if(mode.type==='train')jtTrainStart();resetRound();");
one("if(jtSquadActive)jtSquadReset();paintEmote();","if(jtSquadActive)jtSquadReset();if(jtTrainActive)jtTrainReset();paintEmote();");
one("function stepSafe(dt,protectedRound){if(jtSquadActive)","function stepSafe(dt,protectedRound){if(jtTrainActive)return;if(jtSquadActive)");
one("function botAI(dt){if(jtSquadActive)","function botAI(dt){if(jtTrainActive){jtTrainTick(dt);return;}if(jtSquadActive)");
one("function aimTarget(){if(jtSquadActive)","function aimTarget(){if(jtTrainActive)return null;if(jtSquadActive)");
one("function updateCrosshair(){if(jtSquadActive)","function updateCrosshair(){if(jtTrainActive){camera();const hit=jtTrainRay(cam,dir);$('cross').classList.toggle('enemy',hit.t<obstacleRay(cam,dir)&&hit.t<weapons[weapon].range);return;}if(jtSquadActive)");
one("ammo[weapon]--;fireCD=w.rate;","ammo[weapon]--;if(jtTrainActive)jtTrainStats.shots++;fireCD=w.rate;");
one("const hit=jtSquadActive?jtSquadRay(muzzle,d):","const hit=jtTrainActive?jtTrainRay(muzzle,d):jtSquadActive?jtSquadRay(muzzle,d):");
one("if(!struck&&hit.t<wall&&hit.t<w.range&&hit.actor&&hit.actor.hp>0&&(!jtSquadActive||!hit.actor.squadAlly)){","if(jtTrainActive){if(!struck)jtTrainShot(hit,wall,w.range,w);}else if(!struck&&hit.t<wall&&hit.t<w.range&&hit.actor&&hit.actor.hp>0&&(!jtSquadActive||!hit.actor.squadAlly)){");
one("const hit=jtSquadActive?jtSquadRay(cam,dir):","const hit=jtTrainActive?jtTrainRay(cam,dir):jtSquadActive?jtSquadRay(cam,dir):");
one("stepFreeLook(dt);stepGloo(dt);time-=dt;","stepFreeLook(dt);stepGloo(dt);if(!jtTrainActive)time-=dt;");
one("else if(time<=0&&state==='play'&&!brActive){","else if(time<=0&&state==='play'&&!brActive&&!jtTrainActive){");
one("else if(jtSquadActive)gl.clearColor(.38,.63,.83,1);","else if(jtTrainActive)gl.clearColor(.33,.72,.86,1);else if(jtSquadActive)gl.clearColor(.38,.63,.83,1);");
one("else if(jtSquadActive){jtSquadRender();drawIntroEmote(player);}else","else if(jtTrainActive){jtTrainDraw();drawIntroEmote(player);}else if(jtSquadActive){jtSquadRender();drawIntroEmote(player);}else");
one("drawIntroEmote(bot)}drawSafe()","drawIntroEmote(bot)}if(!jtTrainActive)drawSafe()");
one("if(jtSquadActive)jtSquadMap(X,Z);else","if(jtTrainActive)jtTrainMap(X,Z);else if(jtSquadActive)jtSquadMap(X,Z);else");
// No shrinking safe overlay in training (the rectangle remains static).
one("if(state!=='menu'||hasGame){const b=safeBounds()","if(!jtTrainActive&&(state!=='menu'||hasGame)){const b=safeBounds()");
one("if(brActive)brHUD();jtSquadHud();}","if(brActive)brHUD();jtSquadHud();jtTrainHud();}");
one("cs:['CONTRA SQUAD 4V4'","train:['CAMPO DE TREINAMENTO','CAMPO JAVALI · 8 ARMAS · ALVOS','CAMPO JAVALI · TREINO LIVRE'],cs:['CONTRA SQUAD 4V4'");
one("cs:{rounds:4},br:{rounds:1}","cs:{rounds:4},train:{rounds:1},br:{rounds:1}");
one("<b>X1 ONLINE</b><span class=\"muted\">Jogue com amigos por código de convite</span>","<b>CAMPO DE TREINAMENTO</b><span class=\"muted\">8 armas · alvos móveis e fixos · precisão ao vivo · grátis</span>'+btn('ENTRAR NO TREINO','mode:train','goldBtn')+'</div><div class=\"tile\"><b>X1 ONLINE</b><span class=\"muted\">Jogue com amigos por código de convite</span>");
// Key T toggles options; escape closes options first.
one("if(e.code==='Escape'){if(jtEmoteIsOpen())","if(e.code==='Escape'){if(jtTrainActive&&!$('jtTrainPanel').hidden){$('jtTrainPanel').hidden=true;return}if(jtEmoteIsOpen())");
one("if(e.repeat)return;if(e.code==='KeyV')","if(e.repeat)return;if(e.code==='KeyT'&&jtTrainActive){jtTrainPanelToggle();return}if(e.code==='KeyV')");
const weapons=JSON.parse(s.match(/const weapons=(\[[^\n]*?\]);let goal=5;/)[1]);
const panel='<div id="jtTrainHUD" hidden><div><b id="jtTrainShots">0</b><small>TIROS</small></div><div><b id="jtTrainHits">0</b><small>ACERTOS</small></div><div><b id="jtTrainAccuracy">0%</b><small>PRECISÃO</small></div><div><b id="jtTrainBull">0</b><small>CENTRO</small></div><div><b id="jtTrainDamage">0</b><small>DANO</small></div><button id="jtTrainToggle">TREINO [T]</button></div><div id="jtTrainPanel" hidden><header><b>CAMPO JAVALI · TREINO</b><button id="jtTrainClose">✕</button></header><div class="jtTrainGuns">'+weapons.map((w,i)=>'<button data-train-weapon="'+i+'">'+w.name+'</button>').join('')+'</div><label>SENSIBILIDADE <span id="jtTrainSensVal">100</span><input type="range" id="jtTrainSens" min="25" max="180"></label><div class="jtTrainActions"><button id="jtTrainMove">ALVO MÓVEL: NÃO</button><button id="jtTrainClear">ZERAR ESTATÍSTICAS</button></div><small>Treino grátis · sem XP, Dimas ou compras</small></div>';
one('<div id="jtTeamHUD" hidden>',panel+'<div id="jtTeamHUD" hidden>');
one("$('buyGel').onclick=()=>buyRoundItem(3);","$('buyGel').onclick=()=>buyRoundItem(3);$('jtTrainToggle').onclick=jtTrainPanelToggle;$('jtTrainClose').onclick=()=>{$('jtTrainPanel').hidden=true;};document.querySelectorAll('#jtTrainPanel [data-train-weapon]').forEach(b=>b.onclick=()=>{if(jtTrainActive)switchWeapon(+b.dataset.trainWeapon)});$('jtTrainSens').oninput=e=>{if(!jtTrainActive)return;$('sens').value=e.target.value;$('jtTrainSensVal').textContent=e.target.value;saveSettings()};$('jtTrainMove').onclick=()=>{if(jtTrainActive){jtTrainMoving=!jtTrainMoving;$('jtTrainMove').textContent='ALVO MÓVEL: '+(jtTrainMoving?'SIM':'NÃO')}};$('jtTrainClear').onclick=()=>{if(jtTrainActive)jtTrainResetStats()};");
one("V36 · HUMANOIDE + 4V4 + EMOTES","V36 · CAMPO DE TREINO + 4V4");
one('</head>',`<style>
#jtTrainHUD[hidden],#jtTrainPanel[hidden]{display:none!important}#jtTrainHUD{position:absolute;left:50%;top:74px;transform:translateX(-50%);display:flex;align-items:center;gap:8px;background:#142337ed;color:#fff;border:1px solid #439fbd;padding:5px 9px;border-radius:7px;z-index:15;white-space:nowrap;pointer-events:auto}#jtTrainHUD>div{display:flex;flex-direction:column;align-items:center;gap:1px;min-width:37px}#jtTrainHUD b{font:bold 15px Arial;color:#ffdb6e}#jtTrainHUD small{font:bold 9px Arial;color:#c0dce8}#jtTrainToggle{font:bold 10px Arial;color:#e9f8ff;background:#25506b;border-radius:5px;padding:8px}
#jtTrainPanel{position:fixed;top:135px;left:50%;transform:translateX(-50%);width:min(460px,72vw);padding:12px;border:1px solid #5bd8d0;border-radius:9px;background:#132639f5;color:white;box-shadow:0 6px 25px #0009;z-index:1200;pointer-events:auto}#jtTrainPanel header{display:flex;justify-content:space-between;align-items:center;font:bold 12px Arial;color:#a5f0e5}#jtTrainPanel button{border:1px solid #54768b;background:#213b50;color:white;border-radius:5px;padding:7px;font:bold 10px Arial;touch-action:manipulation}#jtTrainPanel button.chosen{border-color:#ffc84d;color:#ffc84d}#jtTrainPanel .jtTrainGuns{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:4px;margin:8px 0}#jtTrainPanel label{display:block;font:bold 11px Arial}#jtTrainPanel input{width:100%;display:block;margin:5px 0}#jtTrainPanel .jtTrainActions{display:flex;justify-content:space-between;gap:5px;margin-bottom:5px}#jtTrainPanel small{font-size:9px;color:#a8bbca}.jtTraining #roundShieldStatus{display:none!important}.jtTraining #safeStatus{display:none!important}.jtTraining #weapons{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:3px}.jtTraining #weapons button{font-size:9px;padding:2px 3px;min-width:0}
@media(max-height:550px){.jtTraining #weapons{display:none!important}#jtTrainHUD{top:50px;gap:5px;padding:3px 6px}#jtTrainHUD>div{min-width:29px}#jtTrainHUD b{font-size:11px}#jtTrainHUD small{font-size:7px}#jtTrainToggle{font-size:9px;padding:5px}#jtTrainPanel{top:88px;padding:7px;width:min(410px,66vw)}#jtTrainPanel button{padding:5px;font-size:9px}}
</style></head>`);
for(const m of s.matchAll(/<script(?:\s[^>]*)?>([\s\S]*?)<\/script>/gi))if(m[1].trim())new vm.Script(m[1]);fs.writeFileSync(file,s);console.log('PASS training range and local metrics syntax');
