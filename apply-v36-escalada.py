from pathlib import Path
import sys
p=Path(sys.argv[1])/'index.html';s=p.read_text()
def rep(a,b):
 global s
 assert s.count(a)==1,(a[:100],s.count(a))
 s=s.replace(a,b,1)
# Local arcade only, separate match clock and stage order. No awardMatch, history,
# missions, currency or server integration by design.
esc=r'''
// Escalada 1v1: local arcade challenge. The confirmed round elimination is the
// only way to advance; timeouts never award a stage. All equipment is temporary.
const JT_ESC_ORDER=Object.freeze([0,4,6,5,7,1,3,2]),JT_ESC_DURATION=300,JT_ESC_ROUND=40,JT_ESC_PREP=3,JT_ESC_RESPAWN=2;
let jtEscActive=false,jtEscLeft=0,jtEscOutcome='',jtEscTurns=0,jtEscBotAmmo=0;
function jtEscStage(side){return JT_ESC_ORDER[Math.min(JT_ESC_ORDER.length-1,Math.max(0,score[side]||0))]}
function jtEscStart(){jtEscActive=true;jtEscLeft=JT_ESC_DURATION;jtEscOutcome='';jtEscTurns=0;goal=JT_ESC_ORDER.length;score=[0,0];document.body.classList.add('jt-escalada')}
function jtEscStop(){jtEscActive=false;jtEscLeft=0;jtEscOutcome='';jtEscTurns=0;jtEscBotAmmo=0;document.body.classList.remove('jt-escalada');const h=$('jtEscHUD');if(h)h.hidden=true;const r=$('jtEscResult');if(r)r.hidden=true}
function jtEscResetRound(){
 jtEscTurns++;time=JT_ESC_ROUND;shieldLeft=JT_ESC_PREP;roundCash=0;shopClosed=true;weapon=jtEscStage(0);roundOwned=weapons.map((_,i)=>i===weapon);bot.arm=jtEscStage(1);jtEscBotAmmo=weapons[bot.arm].mag;gelCount=gelPurchased=medCount=botGelsLeft=0;fireHeld=false;notice='ESCALADA · ETAPA '+(score[0]+1)+' DE '+goal;
}
function jtEscBotStats(){const w=weapons[jtEscStage(1)];return {speed:4.65,accuracy:.62,interval:Math.max(.34,w.rate*1.8),damage:Math.max(10,Math.round(w.body*.58)),wall:w.body,turn:.85}}
function jtEscBotReady(){if(!jtEscActive)return true;const w=weapons[bot.arm];if(jtEscBotAmmo<=0){jtEscBotAmmo=w.mag;botShot=w.reload;return false}jtEscBotAmmo--;return true}
function jtEscRound(winner,head=false){
 if(!jtEscActive||state!=='play'||jtEscOutcome)return false;
 const valid=(winner===0&&bot.hp<=0&&player.hp>0)||(winner===1&&player.hp<=0&&bot.hp>0);
 if(valid){score[winner]=Math.min(goal,score[winner]+1);if(score[winner]>=goal)jtEscOutcome=winner===0?'VITÓRIA NA ESCALADA':'BOT VENCEU A ESCALADA';}
 player.emoteT=0;jtEmoteClose();paintEmote();headshotKill=valid&&winner===0&&head;
 $('headshotBanner').hidden=!headshotKill;$('cross').classList.remove('enemy');
 if(valid){notice=winner===0?'ETAPA CONCLUÍDA!':'BOT AVANÇOU UMA ETAPA';$('feed').textContent=winner===0?'VOCÊ AVANÇOU · '+score[0]+'/'+goal:'BOT AVANÇOU · '+score[1]+'/'+goal;sound(winner===0?440:90,.25,'triangle');}
 else{notice='TEMPO DO DUELO · SEM AVANÇO';$('feed').textContent='NENHUMA ETAPA CONCLUÍDA';}
 if(jtEscOutcome)notice=jtEscOutcome;
 state='round';roundDelay=JT_ESC_RESPAWN;fireHeld=false;runTouch=false;sprinting=false;updateHUD();return valid;
}
function jtEscTick(dt){
 if(!jtEscActive||!hasGame||jtEscOutcome||(state!=='play'&&state!=='round'))return;
 jtEscLeft=Math.max(0,jtEscLeft-dt);
 if(jtEscLeft>0)return;
 jtEscOutcome=score[0]===score[1]?'EMPATE · TEMPO ESGOTADO':score[0]>score[1]?'VITÓRIA · TEMPO ESGOTADO':'BOT VENCEU · TEMPO ESGOTADO';
 state='round';roundDelay=Math.min(roundDelay>0?roundDelay:JT_ESC_RESPAWN,JT_ESC_RESPAWN);fireHeld=false;runTouch=false;sprinting=false;notice=jtEscOutcome;updateHUD();
}
function jtEscFinish(){const result=jtEscOutcome,final=[...score],msg=result+' · '+final.join(' × ')+' ETAPAS · SEM XP/DIMAS';matchEnded=true;hasGame=false;showMenu(msg);$('start').textContent='COMEÇAR';jtHudText('jtEscResultTitle',result);jtHudText('jtEscResultPlayer',final[0]);jtHudText('jtEscResultBot',final[1]);$('jtEscResultCard').dataset.result=final[0]===final[1]?'tie':final[0]>final[1]?'win':'loss';$('jtEscResult').hidden=false;}
function jtEscHud(){
 const el=$('jtEscHUD');jtHudHidden(el,!jtEscActive||state==='menu');if(!jtEscActive)return;
 jtHudText('round','ESCALADA · PRIMEIRO A '+goal);
 for(const [side,n] of [[0,'Player'],[1,'Bot']]){jtHudText('jtEsc'+n,score[side]>=goal?'CONCLUÍDO':weapons[jtEscStage(side)].name);jtHudStyle($('jtEsc'+n+'Fill'),'width',(100*score[side]/goal)+'%');jtHudText('jtEsc'+n+'Count',score[side]+'/'+goal);}
 const phase=jtEscOutcome?'FIM DA PARTIDA':state==='round'?'RETORNO EM '+Math.max(0,Math.ceil(roundDelay))+'s':prepActive()?'PREPARE-SE · '+Math.ceil(shieldLeft)+'s':'DUELO · '+Math.max(0,Math.ceil(time))+'s';
 jtHudText('jtEscPhase',phase);jtHudText('safeStatus','ETAPA '+Math.min(goal,score[0]+1)+'/'+goal);
}
'''
rep("let safeElapsed=0;let brActive=false;", "let safeElapsed=0;let brActive=false;\n"+esc)
# No shrinking zone in this arcade mode; disable all round-buy paths. All other modes keep original code.
rep("function stepSafe(dt,protectedRound){if(jtTrainActive)return;", "function stepSafe(dt,protectedRound){if(jtEscActive||jtTrainActive)return;")
rep("function drawSafe(){const b=safeBounds()", "function drawSafe(){if(jtEscActive)return;const b=safeBounds()")
rep("function paintSafe(){const e=$('safeStatus');if(jtTrainActive)", "function paintSafe(){const e=$('safeStatus');if(jtEscActive){jtHudHidden(e,state!=='play');e.classList.remove('outside');return;}if(jtTrainActive)")
rep("if(!jtDomActive&&!jtTrainActive&&(state!=='menu'||hasGame)){const b=safeBounds()", "if(!jtEscActive&&!jtDomActive&&!jtTrainActive&&(state!=='menu'||hasGame)){const b=safeBounds()")
rep("function jtQuickApply(key){\n if(state!=='play'", "function jtQuickApply(key){\n if(jtEscActive||state!=='play'")
rep("function paintRoundShop(){\n const free=", "function paintRoundShop(){\n if(jtEscActive){jtHudHidden($('roundShieldStatus'),true);jtHudHidden($('roundShop'),true);jtRoundShopCacheKey='';return;}\n const free=")
rep("function jtBuyWeapon(i){if(state!=='play'", "function jtBuyWeapon(i){if(jtEscActive||state!=='play'")
rep("function buyRoundItem(i){if(state!=='play'", "function buyRoundItem(i){if(jtEscActive||state!=='play'")
# Reset after normal actor allocations, before HUD and without touching existing modes.
rep("if(jtTrainActive)jtTrainReset();paintEmote();", "if(jtTrainActive)jtTrainReset();if(jtEscActive)jtEscResetRound();paintEmote();")
# Actual elimination enters existing finishRound call site; mode has private result handler.
rep("function finishRound(winner,head=false){if(state!=='play')return;", "function finishRound(winner,head=false){if(jtEscActive){jtEscRound(winner,head);return;}if(state!=='play')return;")
rep("function botStats(){const i=rankIndex()", "function botStats(){if(jtEscActive)return jtEscBotStats();const i=rankIndex()")
rep("if(botShot<=0&&dist<30){botShot=stats.interval;", "if(botShot<=0&&dist<(jtEscActive?Math.min(30,weapons[bot.arm].range):30)&&jtEscBotReady()){botShot=stats.interval;")
# No healing/gel in this specific mode, including keyboard, touch, hidden panels.
rep("function placeGel(owner='player'){if(brActive", "function placeGel(owner='player'){if(jtEscActive)return false;if(brActive")
rep("function heal(){if(state!=='play'", "function heal(){if(jtEscActive||state!=='play'")
# Dedicated total clock, stage timer stops before input processing, timeout doesn't grant a stage.
rep("function update(dt){elapsed+=dt;if(state==='menu'", "function update(dt){elapsed+=dt;jtEscTick(dt);if(state==='menu'")
rep("if(roundDelay<=0){if(jtDomActive)", "if(roundDelay<=0){if(jtEscActive){if(jtEscOutcome){jtEscFinish();return;}resetRound();return;}if(jtDomActive)")
rep("if(!jtTrainActive)time-=dt;}fireCD=", "if(!jtTrainActive)time-=dt;if(jtEscActive&&time<=0){time=0;jtEscRound(null);return;}}fireCD=")
rep("jtSquadHud();jtTrainHud();jtDomHud();", "jtSquadHud();jtTrainHud();jtDomHud();jtEscHud();")
# Lifecycle cleanup including online's brRestore call, disable stats/award persistence.
rep("function brRestore(){jtTrainStop();", "function brRestore(){jtEscStop();jtTrainStop();")
rep("if(!hasGame){jtStatsRun=null;if(jtSquadActive||jtTrainActive)", "if(!hasGame){jtEscStop();jtStatsRun=null;if(jtSquadActive||jtTrainActive)")
rep("function jtStatsLocalBegin(){if(jtDomActive||", "function jtStatsLocalBegin(){if(jtEscActive||jtDomActive||")
rep("valeSwitchV36(mode.type==='rank'?'ferro':mode.type==='classic'", "valeSwitchV36(mode.type==='rank'||mode.type==='esc'?'ferro':mode.type==='classic'")
rep("if(mode.type==='train')jtTrainStart();jtStatsLocalBegin();", "if(mode.type==='train')jtTrainStart();if(mode.type==='esc')jtEscStart();jtStatsLocalBegin();")
# Menu and HUD; no fake online or rewards.
rep("train:['CAMPO DE TREINAMENTO','CAMPO JAVALI · 8 ARMAS · ALVOS','CAMPO JAVALI · TREINO LIVRE'],", "train:['CAMPO DE TREINAMENTO','CAMPO JAVALI · 8 ARMAS · ALVOS','CAMPO JAVALI · TREINO LIVRE'],esc:['ESCALADA 1V1','ARENA DE FERRO · 8 ETAPAS · CONTRA BOT','ESCALADA · ARENA DE FERRO'],")
rep("dom:{rounds:100},train:{rounds:1},br:", "dom:{rounds:100},train:{rounds:1},esc:{rounds:8},br:")
rep('<div class="tile"><b>CAMPO DE TREINAMENTO</b>',"<div class=\"tile\"><b>ESCALADA 1V1 · NOVO</b><span class=\"muted\">Contra bot · 8 etapas · cada eliminação avança para uma arma virtual diferente · vence quem completar ou liderar em 5 min · sem XP/Dimas</span>'+btn('SELECIONAR','mode:esc','goldBtn')+'</div><div class=\"tile\"><b>CAMPO DE TREINAMENTO</b>")
rep('<div class="tiny" id="round">OBJETIVO: 5 • ROUND 1</div></div>', '<div class="tiny" id="round">OBJETIVO: 5 • ROUND 1</div><div id="jtEscHUD" hidden><div class="jtEscSide jtEscBlue"><small>VOCÊ <b id="jtEscPlayerCount">0/8</b></small><strong id="jtEscPlayer">MP40</strong><i><em id="jtEscPlayerFill"></em></i></div><div class="jtEscSide jtEscRed"><small>BOT <b id="jtEscBotCount">0/8</b></small><strong id="jtEscBot">MP40</strong><i><em id="jtEscBotFill"></em></i></div><span id="jtEscPhase">PREPARE-SE</span></div></div>')
css=r'''
#jtEscHUD[hidden]{display:none!important}#jtEscHUD{display:grid;grid-template-columns:repeat(2,minmax(100px,1fr));gap:3px 5px;width:270px;max-width:44vw;margin:4px auto 0;pointer-events:none;font:700 10px Arial,sans-serif;text-shadow:none}
.jtEscSide{padding:4px 6px;background:#122232e8;border:1px solid #449ac5;border-radius:4px;text-align:left;min-width:0}.jtEscRed{border-color:#e27857}.jtEscSide small{display:flex;justify-content:space-between;font-size:9px;color:#cde9f5}.jtEscSide strong{display:block;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;font-size:10px;color:white;margin:2px 0 3px}.jtEscSide i{display:block;background:#182533;height:4px;border-radius:3px;overflow:hidden}.jtEscSide em{display:block;background:#72e6ff;width:0;height:100%}.jtEscRed em{background:#ff9975}#jtEscPhase{grid-column:1/-1;justify-self:center;background:#102338dc;color:#ffeeae;border:1px solid #ccaa60;padding:3px 8px;border-radius:4px}
body.jt-escalada #weapons button:not(.chosen){display:none!important}body.jt-escalada.in-match #wrap-pcGel,body.jt-escalada.in-match #wrap-pcHeal,body.jt-escalada.in-match #wrap-leftBag,body.jt-escalada.in-match #touch #gel,body.jt-escalada.in-match #touch #medTouch,body.jt-escalada.in-match #items,body.jt-escalada.in-match #pcBag{display:none!important}body.jt-escalada #hp #safeStatus{max-width:100px}
@media(max-height:460px){#jtEscHUD{width:235px;grid-template-columns:repeat(2,minmax(86px,1fr));gap:2px 4px;margin-top:2px}.jtEscSide{padding:2px 4px}.jtEscSide small,.jtEscSide strong,#jtEscPhase{font-size:9px}#jtEscPhase{padding:2px 5px}}
'''
rep('#jtDomHUD[hidden]{display:none!important}',css+'\n#jtDomHUD[hidden]{display:none!important}')

rep('<div id="lobbyToast" role="status"></div>','<div id="lobbyToast" role="status"></div><div id="jtEscResult" hidden role="dialog" aria-modal="true" aria-label="Resultado da Escalada"><section id="jtEscResultCard" data-result="tie"><small>ESCALADA 1V1 • ARENA DE FERRO</small><h2 id="jtEscResultTitle">VITÓRIA</h2><div class="jtEscFinalScore"><div><span>VOCÊ</span><b id="jtEscResultPlayer">8</b></div><i>×</i><div><span>BOT</span><b id="jtEscResultBot">0</b></div></div><p>ETAPAS CONCLUÍDAS · MODO ARCADE</p><small>Equipamento temporário, sem XP ou Dimas.</small><div class="jtEscFinalActions"><button id="jtEscClose">LOBBY</button><button id="jtEscRetry">JOGAR DE NOVO</button></div></section></div>')
rep("#jtEscHUD[hidden]{display:none!important}",r"""#jtEscResult[hidden]{display:none!important}#jtEscResult{position:absolute;inset:0;display:grid;place-items:center;background:#070d17c9;z-index:25;padding:8px;pointer-events:auto}
#jtEscResultCard{width:min(440px,88vw);max-height:94%;overflow:auto;text-align:center;background:linear-gradient(145deg,#172941,#0c1524 67%);border:1px solid #627d99;border-top:4px solid #e0b54e;padding:20px 22px;color:#f2f6ff;box-shadow:0 20px 50px #0009}#jtEscResultCard[data-result=win]{border-top-color:#53dfd2}#jtEscResultCard[data-result=loss]{border-top-color:#f08764}#jtEscResultCard small{display:block;color:#9eb4c9;font-size:11px;letter-spacing:.4px}#jtEscResultCard h2{font-size:clamp(21px,3.7vw,33px);color:#ffde78;margin:9px 0 15px}#jtEscResultCard[data-result=win] h2{color:#79f1dd}#jtEscResultCard[data-result=loss] h2{color:#ffb299}.jtEscFinalScore{display:flex;gap:12px;justify-content:center;align-items:center}.jtEscFinalScore div{width:100px;padding:8px;background:#104565;border:1px solid #65d6ff}.jtEscFinalScore div:last-child{background:#6d2d31;border-color:#ff9477}.jtEscFinalScore span{font-size:11px}.jtEscFinalScore b{display:block;font-size:44px}.jtEscFinalScore i{font-style:normal;font-size:25px;color:#d7e5f6}.jtEscFinalActions{display:flex;gap:8px;justify-content:center;margin-top:18px}.jtEscFinalActions button{padding:12px;flex:1}.jtEscFinalActions #jtEscRetry{background:#ffca34;color:#152132;border-color:#ffe188}#jtEscResultCard p{font-size:11px;margin:14px 0 5px;color:#d1dded}
@media(max-height:460px){#jtEscResultCard{width:min(380px,78vw);padding:12px 18px}#jtEscResultCard h2{margin:5px 0 8px;font-size:21px}.jtEscFinalScore b{font-size:33px}.jtEscFinalScore div{padding:5px}#jtEscResultCard p{margin:8px 0 4px}.jtEscFinalActions{margin-top:10px}}
#jtEscHUD[hidden]{display:none!important}""")
rep("$('searchCancel').onclick=cancelSearch;","$('searchCancel').onclick=cancelSearch;$('jtEscClose').onclick=()=>{$('jtEscResult').hidden=true};$('jtEscRetry').onclick=()=>{if(mode.type==='esc'&&!hasGame){$('jtEscResult').hidden=true;beginMatch()}};")
rep("if(e.code==='Escape'){if(jtTrainActive", "if(e.code==='Escape'){if(!$('jtEscResult').hidden){$('jtEscResult').hidden=true;return;}if(jtTrainActive")


# The global HUD writes the selected clock once; avoid overwriting then re-writing
# Escalada's match clock and stage text on every animation frame.
rep("let t=Math.ceil(Math.max(0,time));jtHudText('clock'","let t=Math.ceil(Math.max(0,jtEscActive?jtEscLeft:time));jtHudText('clock'")
rep("if(!jtTrainActive&&!jtDomActive)jtHudText('round'","if(!jtTrainActive&&!jtDomActive&&!jtEscActive)jtHudText('round'")

p.write_text(s)
