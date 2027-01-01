'use strict';
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const root=process.argv[2]||'v35-online/';
const file=n=>require('node:path').join(root,n);
let h=fs.readFileSync(file('index.html'),'utf8'),o=fs.readFileSync(file('online.js'),'utf8'),l=fs.readFileSync(file('legacy-server.cjs'),'utf8');
function one(s,a,b){assert.equal(s.split(a).length,2,'Missing or ambiguous anchor: '+a.slice(0,130));return s.replace(a,b);}
assert(!h.includes('jtEmoteWheel'),'Already applied; use the original package.');
const css=`<style>
#jtEmoteWheel[hidden]{display:none!important} #jtEmoteWheel{position:fixed;bottom:22%;left:50%;transform:translateX(-50%);z-index:1100;width:min(430px,62vw);padding:10px;background:#101d2cf2;border:1px solid #67daca;border-radius:12px;box-shadow:0 8px 26px #07131aa0;text-align:center;color:#fff;pointer-events:auto;touch-action:manipulation}
#jtEmoteWheel header{display:flex;align-items:center;justify-content:space-between;padding:0 3px 7px;font:bold 12px Arial;letter-spacing:.8px;color:#8cf3de}
#jtEmoteWheel header button{background:#283748;border:0;color:white;padding:5px 10px;border-radius:5px}
#jtEmoteWheel .jtEmoteChoices{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:6px}
#jtEmoteWheel .jtEmoteChoices button{min-width:0;min-height:60px;background:#1b3348;border:1px solid #526e8b;border-radius:7px;color:white;padding:5px 2px;font:700 11px Arial;touch-action:manipulation}
#jtEmoteWheel .jtEmoteChoices button span{display:block;font:bold 21px Arial;color:#ffc857;margin:1px 0 4px}
#jtEmoteWheel .jtEmoteChoices button:nth-child(2) span{color:#7defff}#jtEmoteWheel .jtEmoteChoices button:nth-child(3) span{color:#f9a9ff}
#jtEmoteWheel p{margin:6px 0 0;font:10px Arial;color:#b6c6db}
@media(max-height:480px){#jtEmoteWheel{bottom:24%;padding:6px;width:min(380px,62vw)}#jtEmoteWheel .jtEmoteChoices button{min-height:46px;font-size:10px}#jtEmoteWheel .jtEmoteChoices button span{font-size:16px;margin:0 0 2px}#jtEmoteWheel header{padding-bottom:4px}#jtEmoteWheel p{margin-top:3px}}
</style>`;
h=one(h,'</head>',css+'</head>');
const panel=`<div id="jtEmoteWheel" hidden role="dialog" aria-label="Escolher emote"><header><strong>EMOTES · V36</strong><button id="jtEmoteClose" aria-label="Fechar emotes">✕</button></header><div class="jtEmoteChoices"><button data-emote="1"><span>♛</span>ESTANDARTE</button><button data-emote="2"><span>✦</span>SAUDAÇÃO</button><button data-emote="3"><span>♫</span>RITMO NEON</button></div><p>1 / 2 / 3 ou toque · mover cancela</p></div>`;
h=one(h,'<div id="gameModeTag"',panel+'<div id="gameModeTag"');
const old=h.match(/function toggleBattleEmote\(\)\{[^\n]*\}\nfunction paintEmote\(\)\{[^\n]*\}/);assert(old);
h=one(h,old[0],`const jtEmoteNames=['','ESTANDARTE','SAUDAÇÃO','RITMO NEON'];let jtEmoteRestoreLook=false;
function jtEmoteIsOpen(){return !$('jtEmoteWheel').hidden}
function jtEmoteClose(restore=false){$('jtEmoteWheel').hidden=true;const back=jtEmoteRestoreLook;jtEmoteRestoreLook=false;if(restore&&back&&state==='play'&&!prepActive())lock()}
function jtEmoteChoose(id){if(state!=='play'||!player||player.hp<=0||!jtEmoteNames[id]||Math.abs(player.y-(player.ground||0))>.07||Math.abs(player.v)>.05){jtEmoteClose();return}jtEmoteClose(true);player.emoteId=id;player.emoteT=INTRO_EMOTE_DURATION;fireHeld=false;runTouch=false;crouching=false;player.crouch=false;aiming=false;player.pace=0;player.run=false;sprinting=false;player.flashUntil=0;sound(240,.14,'sine',.025);paintEmote()}
function toggleBattleEmote(){if(state!=='play'||!player||player.hp<=0)return;if(player.emoteT>0){player.emoteT=0;paintEmote();return}if(jtEmoteIsOpen()){jtEmoteClose(true);return}if(Math.abs(player.y-(player.ground||0))>.07||Math.abs(player.v)>.05)return;jtEmoteRestoreLook=!isMobileControls()&&freeLook;if(jtEmoteRestoreLook){setFreeLook(false);if(document.pointerLockElement===cv){manualUnlock=true;document.exitPointerLock()}}fireHeld=false;mouseDown=false;runTouch=false;aiming=false;$('jtEmoteWheel').hidden=false;paintEmote()}
function paintEmote(){const active=(player?.emoteT||0)>0;if(state!=='play'||!player||player.hp<=0)jtEmoteClose();for(const id of ['emote','pcEmote']){const e=$(id);if(e){e.classList.toggle('active',active||jtEmoteIsOpen());e.setAttribute('aria-pressed',String(active||jtEmoteIsOpen()));e.title=active?'Cancelar '+jtEmoteNames[player.emoteId||1]:'Escolher emote [V]';}}}
function jtEmoteMotion(x,z,dt){if(jtEmoteIsOpen()&&Math.hypot(x,z)>.25)jtEmoteClose();if(player.emoteT>0){player.emoteT=Math.max(0,player.emoteT-dt);if(Math.hypot(x,z)>.25)player.emoteT=0;else{fireHeld=false;runTouch=false;aiming=false;crouching=false;player.run=false}}paintEmote();return player.emoteT>0}
function jtEmoteArm(a,sign){const t=emoteProgress(a);if(a.emoteId===2)return sign===1?-2.55-.36*Math.sin(t*24):-.12-.17*Math.sin(t*12);if(a.emoteId===3)return -1.45+sign*.92*Math.sin(t*16);const raise=emoteEase(t/.26)*emoteEase((.68-t)/.23);return sign===1?-2.80*raise-.13*(1-raise):-.18}
function jtEmoteLeg(a,sign){if(a.emoteId===3)return sign*.36*Math.sin(emoteProgress(a)*16);return a.emoteId===2?0:sign===1?-.83*emoteEase(emoteProgress(a)/.17):0}
function jtDrawNewEmote(a){const t=emoteProgress(a),f=emoteBlend(a);if(f<=0)return;const c=a.emoteId===2?[.13,.92,1]:[.85,.25,1],d=a.emoteId===2?[1,.82,.3]:[.25,1,.78];for(let i=0;i<18;i++){const th=i*Math.PI/9+t*5,rad=.75+.24*Math.sin(t*12+i*.45);box(a.x+Math.cos(th)*rad,a.y+.025,a.z+Math.sin(th)*rad,.11*f,.04,.11*f,i%2?c:d,th,1)}for(let i=0;i<8;i++){const th=i*Math.PI/4+t*9,rad=.52+.16*Math.sin(t*12+i);box(a.x+Math.cos(th)*rad,a.y+.28+((t*2+i/8)%1)*1.65,a.z+Math.sin(th)*rad,.07*f,.10*f,.07*f,i%2?c:d,th,1)}}`);
h=one(h,'function drawIntroEmote(a){if(!(a.emoteT>0)||a.hp<=0)return;','function drawIntroEmote(a){if(!(a.emoteT>0)||a.hp<=0)return;if(a.emoteId===2||a.emoteId===3){jtDrawNewEmote(a);return;}');
h=one(h,'run:false,emoteT:0','run:false,emoteT:0,emoteId:1');
h=one(h,'function resetRound(){jtValeMarks=[];','function resetRound(){jtEmoteClose();jtValeMarks=[];');
h=one(h,'player.emoteT=0;paintEmote();headshotKill','player.emoteT=0;jtEmoteClose();paintEmote();headshotKill');
h=one(h,'function showMenu(msg=\'\'){','function showMenu(msg=\'\'){jtEmoteClose();');
h=one(h,'const t=emoteProgress(a),v=emoteBlend(a),raise=emoteEase(t/.26)*emoteEase((.68-t)/.23);const pose=sign===1?-2.80*raise-.13*(1-raise):-.18;angle=angle*(1-v)+pose*v;','const v=emoteBlend(a),pose=jtEmoteArm(a,sign);angle=angle*(1-v)+pose*v;');
h=one(h,"if(key==='perna_esquerda'&&a.emoteT>0)angle=-.83*emoteBlend(a)*emoteEase(emoteProgress(a)/.17);","if(key.startsWith('perna')&&a.emoteT>0)angle=jtEmoteLeg(a,key==='perna_direita'?-1:1)*emoteBlend(a);");
h=one(h,'player.emoteT=Math.max(0,(player.emoteT||0)-dt);bot.emoteT=Math.max(0,(bot.emoteT||0)-dt);','bot.emoteT=Math.max(0,(bot.emoteT||0)-dt);');
h=one(h,'if(player.emoteT>0){if(Math.hypot(x,z)>.25){player.emoteT=0;}else{x=0;z=0;runTouch=false;fireHeld=false;aiming=false;crouching=false;}}paintEmote();','if(jtEmoteMotion(x,z,dt)){x=0;z=0;}');
h=one(h,"if(e.code==='Escape'){if(!$('matchSearch').hidden)","if(e.code==='Escape'){if(jtEmoteIsOpen()){jtEmoteClose(true);return}if(!$('matchSearch').hidden)");
h=one(h,"if(e.repeat)return;if(e.code==='KeyV'){toggleBattleEmote();return}","if(e.repeat)return;if(e.code==='KeyV'){toggleBattleEmote();return}if(jtEmoteIsOpen()&&/^Digit[123]$/.test(e.code)){e.preventDefault();jtEmoteChoose(+e.code.slice(-1));return}");
h=one(h,"$('buySMG').onclick=()=>buyRoundItem(0);","document.querySelectorAll('#jtEmoteWheel [data-emote]').forEach(b=>b.addEventListener('click',()=>jtEmoteChoose(+b.dataset.emote)));$('jtEmoteClose').onclick=()=>jtEmoteClose(true);$('buySMG').onclick=()=>buyRoundItem(0);");
h=one(h,"prepActive()||player.emoteT>0||fireCD>0","prepActive()||jtEmoteIsOpen()||player.emoteT>0||fireCD>0");
h=one(h,"V36 · ARSENAL + ROTA DUPLA","V36 · ARSENAL + EMOTES + ROTA DUPLA");
o=one(o,"score=[s.score[session.side],s.score[1-session.side]];","bot.emoteId=[1,2,3].includes(other.emoteId)?other.emoteId:1;bot.emoteT=other.hp>0?clamp((Number(other.emoteRemaining)||0)/1000-ping/2000,0,INTRO_EMOTE_DURATION):0;score=[s.score[session.side],s.score[1-session.side]];");
o=one(o,"skinId:skinDef().id,arm:weapon}:null","skinId:skinDef().id,arm:weapon,emoteId:player.emoteT>0?player.emoteId:0,emoteT:player.emoteT}:null");
o=one(o,"if(runTouch&&Math.hypot(x,z)<.15)z=1;let n=","if(runTouch&&Math.hypot(x,z)<.15)z=1;if(jtEmoteMotion(x,z,dt)){x=0;z=0;}bot.emoteT=Math.max(0,(bot.emoteT||0)-dt);let n=");
o=one(o,"prepActive()||fireCD>0||reloadT>0||player.hp<=0","prepActive()||jtEmoteIsOpen()||player.emoteT>0||fireCD>0||reloadT>0||player.hp<=0");
o=one(o,"if(state==='play'&&!prepActive()&&gelCount>0)","if(state==='play'&&!prepActive()&&!player.emoteT&&gelCount>0)");
l=one(l,"arm:2,lastFire:0","arm:2,emoteId:0,emoteUntil:0,lastFire:0");
l=one(l,"p.arm=clamp(Math.floor(num(b.arm,2)),0,guns.length-1)}","p.arm=clamp(Math.floor(num(b.arm,2)),0,guns.length-1);const id=num(b.emoteId,0);p.emoteId=p.hp>0&&[1,2,3].includes(id)&&dist<.20&&!p.run&&!p.crouch?id:0;p.emoteUntil=p.emoteId?now+clamp(num(b.emoteT,0),0,4.2)*1000:0}");
l=one(l,"lastPose,reloadAt,reloadGun,...p})=>({...p,reloadRemaining:","lastPose,reloadAt,reloadGun,emoteUntil,...p})=>({...p,emoteRemaining:p.hp>0?Math.max(0,emoteUntil-Date.now()):0,reloadRemaining:");
o=one(o,"if(s.phase==='round'){state='round';notice=","if(s.phase==='round'){state='round';player.emoteT=0;bot.emoteT=0;jtEmoteClose();paintEmote();notice=");
l=one(l,"now=Date.now();if(a.type==='heal'","now=Date.now();if(['heal','gel','reload','shot'].includes(a.type)){p.emoteId=0;p.emoteUntil=0;}if(a.type==='heal'");
o=one(o,"const oldEmote=toggleBattleEmote;toggleBattleEmote=function(){if(!online())return oldEmote()};","// V36: emote selector also uses the X1 cosmetic pose.");
o=one(o,"if(online()&&e.code==='Escape'){e.stopImmediatePropagation();e.preventDefault();if(confirm(","if(online()&&e.code==='Escape'){e.stopImmediatePropagation();e.preventDefault();if(jtEmoteIsOpen()){jtEmoteClose(true);return}if(confirm(");
for(const m of h.matchAll(/<script(?:\s[^>]*)?>([\s\S]*?)<\/script>/gi))if(m[1].trim())new vm.Script(m[1]);
new vm.Script(o);new vm.Script(l);
fs.writeFileSync(file('index.html'),h);fs.writeFileSync(file('online.js'),o);fs.writeFileSync(file('legacy-server.cjs'),l);
console.log('PASS: 3 emote choices, manual input, cosmetic X1 pose, syntax');
