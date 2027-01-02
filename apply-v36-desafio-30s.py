from pathlib import Path
import sys
d=Path(sys.argv[1]);p=d/'index.html';s=p.read_text()
def rep(a,b):
 global s
 assert s.count(a)==1,(a[:120],s.count(a))
 s=s.replace(a,b,1)
rep('<b id="jtTrainDamage">0</b><small>DANO</small>','<b id="jtTrainDamage">0</b><small id="jtTrainDamageLabel">DANO</small>')
rep('<button id="jtTrainToggle">TREINO [T]</button></div><div id="jtTrainPanel"', '''<button id="jtTrainToggle">TREINO [T]</button><button id="jtChallengeBtn" aria-label="Iniciar Desafio 30 segundos">DESAFIO 30s</button></div><div id="jtChallengeResult" hidden role="dialog" aria-label="Resultado do Desafio 30 segundos"><small>CAMPO JAVALI · DESAFIO 30s</small><h2 id="jtChallengeTitle">TEMPO ESGOTADO</h2><div class="jtChScore"><b id="jtChallengeFinal">0</b><span>PONTOS</span></div><div class="jtChMetrics"><div><b id="jtChallengeFinalHits">0/0</b><small>ACERTOS / TIROS</small></div><div><b id="jtChallengeFinalAccuracy">0%</b><small>PRECISÃO</small></div><div><b id="jtChallengeFinalBest">0</b><small>RECORDE PESSOAL</small></div></div><p>Recorde local neste navegador · sem XP ou Dimas.</p><div class="jtChActions"><button id="jtChallengeRetry">TENTAR NOVAMENTE</button><button id="jtChallengeBack">TREINO LIVRE</button></div></div><div id="jtTrainPanel"''')
rep('<small>Treino grátis · sem XP, Dimas ou compras</small></div><div id="jtDomHUD"', '''<div class="jtChallengeInfo"><b>DESAFIO 30s · RECORDE <span id="jtChallengePanelBest">0</span></b><small>Acerte apenas o alvo dourado. Cada acerto vale 100 pontos, centro vale 150. O alvo ativo muda após cada acerto. Comece pelo botão no HUD. Recorde local; sem recompensas ou progresso de missões.</small></div><small>Treino grátis · sem XP, Dimas ou compras</small></div><div id="jtDomHUD"''')
css="""<style id="jtChallengeStyles">
#jtChallengeResult[hidden]{display:none!important}.jtTraining #pcHudTopBar{display:none!important}
#jtChallengeBtn{background:linear-gradient(135deg,#ffce62,#d49830)!important;color:#18232c!important;border:1px solid #fff1a8;border-radius:5px;font:900 11px Arial;padding:8px 9px;touch-action:manipulation!important;white-space:nowrap}
#jtChallengeBtn.jtCancel{background:#4a2a36!important;color:#ffe4d2!important;border-color:#ff9f91}
#jtChallengeResult{position:absolute;z-index:35;left:50%;top:50%;transform:translate(-50%,-50%);width:min(460px,84vw);max-height:90vh;overflow:auto;background:linear-gradient(150deg,#173c4cfa,#162537fd);border:1px solid #ffd166;border-top:4px solid #ffd166;border-radius:12px;box-shadow:0 14px 40px #000a;color:#f1f7ff;text-align:center;padding:16px;pointer-events:auto;touch-action:pan-y}
#jtChallengeResult>small{font:900 11px Arial;letter-spacing:2px;color:#93eedd}#jtChallengeResult h2{font:900 24px Arial;color:#fff2c5;margin:7px 0 10px}.jtChScore{display:flex;flex-direction:column;gap:1px;margin:8px 0 12px}.jtChScore b{font:900 52px Arial;color:#ffdf70;line-height:1}.jtChScore span,.jtChMetrics small{font:900 10px Arial;color:#afc9da;letter-spacing:1px}.jtChMetrics{display:grid;grid-template-columns:repeat(3,1fr);gap:6px}.jtChMetrics>div{padding:9px 3px;background:#112b3b;border:1px solid #456779;border-radius:6px;display:grid;gap:4px}.jtChMetrics b{font:900 19px Arial;color:#f4fbff}.jtChMetrics small{font-size:9px}#jtChallengeResult p{font:11px Arial;color:#b8cdd7;margin:10px 0}.jtChActions{display:flex;gap:7px}.jtChActions button{flex:1;border-radius:6px;border:1px solid #7393a8;background:#24445a;font:900 11px Arial;padding:10px;color:#eaf9ff;touch-action:manipulation}#jtChallengeRetry{background:#ffce62;color:#212d34;border-color:#ffeaab}
.jtChallengeInfo{margin:6px 0;padding:7px;border:1px solid #9b814d;border-radius:5px;background:#3a3529;text-align:left;color:#ffdb81;display:grid;gap:4px}.jtChallengeInfo b{font:900 10px Arial}.jtChallengeInfo small{line-height:1.3}
@media(max-height:550px){#jtChallengeBtn{font-size:9px;padding:6px}#jtChallengeResult{padding:10px;width:min(390px,74vw)}#jtChallengeResult h2{font-size:19px;margin:5px 0}.jtChScore{margin:5px 0 8px}.jtChScore b{font-size:38px}.jtChMetrics>div{padding:5px 3px}.jtChMetrics b{font-size:16px}.jtChMetrics small{font-size:8px}#jtChallengeResult p{margin:6px 0;font-size:10px}.jtChActions button{padding:8px}.jtChallengeInfo{padding:4px;margin:4px 0}#jtTrainPanel{max-height:calc(100vh - 96px);overflow:auto;touch-action:pan-y}}
@media(orientation:portrait){#jtTrainHUD{max-width:98vw;gap:4px;flex-wrap:wrap;justify-content:center}#jtTrainPanel{width:92vw;max-height:70vh;overflow:auto}}
</style>"""
rep('</head>',css+'</head>')
rep('function jtTrainArena(){', """// Personal arcade challenge: separate local record, no account economy or free-practice mission progress.
const JT_CHALLENGE_SECONDS=30,JT_CHALLENGE_ORDER=[1,0,2,3];
let jtChallenge=null,jtChallengeBest=0,jtChallengeBestAccount=null;
function jtChallengeAccount(){return onlineIdentity?String(onlineIdentity.id):null}
function jtChallengeReadBest(){const account=jtChallengeAccount();if(account===jtChallengeBestAccount)return jtChallengeBest;jtChallengeBestAccount=account;jtChallengeBest=0;if(!account)return 0;try{const v=JSON.parse(gameStorage.getItem('jt_training_challenge_v1_'+account)||'null');if(Number.isSafeInteger(v?.score)&&v.score>=0&&v.score<=1000000)jtChallengeBest=v.score}catch{}return jtChallengeBest}
function jtChallengeRemaining(now=performance.now()){const c=jtChallenge;if(!c)return JT_CHALLENGE_SECONDS;if(c.phase!=='running')return 0;return Math.max(0,c.left-(c.started===null?0:(now-c.started)/1000))}
function jtChallengeReset(restore=false){const c=jtChallenge;if(c&&restore){jtTrainTargets=c.targets.map(a=>({...a}));jtTrainMoving=c.moving;fireHeld=false;reloadT=0;ammo=weapons.map(w=>w.mag);reserve=weapons.map(()=>999);walls=[];gelCount=3;}
 jtChallenge=null;$('jtChallengeResult').hidden=true;
}
function jtChallengeStart(){
 if(!jtTrainActive||state!=='play'||!jtChallengeAccount()||document.hidden||jtChallenge?.phase==='running')return false;
 if(jtChallenge)jtChallengeReset(true);
 jtChallengeReadBest();const saved=jtTrainTargets.map(a=>({...a})),moving=jtTrainMoving;
 // Repeatable target order and starting point. Keep free-practice statistics separate.
 jtTrainTargets=[{x:-8.5,z:-3,y:0,hp:200,flash:0},{x:0,z:1,y:0,hp:200,flash:0},{x:8.5,z:8,y:0,hp:200,flash:0},{x:0,z:17,y:0,hp:200,flash:0}];
 jtChallenge={phase:'running',account:jtChallengeAccount(),left:JT_CHALLENGE_SECONDS,started:performance.now(),score:0,index:0,shots:0,hits:0,bull:0,damage:0,targets:saved,moving};
 jtTrainMoving=false;Object.assign(player,{x:0,z:-15,y:0,ground:0,angle:0,hp:200,motionV:[0,0],visualYaw:0});yaw=0;pitch=-.055;fireCD=0;reloadT=0;ammo=weapons.map(w=>w.mag);reserve=weapons.map(()=>999);walls=[];traces=[];gelCount=3;resetControls();$('jtTrainPanel').hidden=true;notice='';updateHUD();return true;
}
function jtChallengeFinish(){
 const c=jtChallenge;if(!c||c.phase!=='running')return false;c.phase='result';c.left=0;c.started=null;fireHeld=false;resetControls();if(document.pointerLockElement===cv){manualUnlock=true;document.exitPointerLock()}$('jtTrainPanel').hidden=true;
 const account=jtChallengeAccount();if(account!==c.account){jtChallengeReset(true);return false}
 const previous=jtChallengeReadBest(),record=c.score>previous;
 if(record){jtChallengeBest=c.score;try{gameStorage.setItem('jt_training_challenge_v1_'+account,JSON.stringify({score:c.score,hits:c.hits,shots:c.shots,bull:c.bull}))}catch{}}
 jtHudText('jtChallengeTitle',record?'NOVO RECORDE!':'TEMPO ESGOTADO');jtHudText('jtChallengeFinal',c.score);jtHudText('jtChallengeFinalHits',c.hits+'/'+c.shots);jtHudText('jtChallengeFinalAccuracy',c.shots?Math.round(100*c.hits/c.shots)+'%':'0%');jtHudText('jtChallengeFinalBest',jtChallengeBest);$('jtChallengeResult').hidden=false;return true;
}
function jtChallengeSync(now=performance.now()){const c=jtChallenge;if(!c||c.phase!=='running')return false;if(c.account!==jtChallengeAccount()){jtChallengeReset(true);return false}if(jtChallengeRemaining(now)<=0){jtChallengeFinish();return false}return c.started!==null;}
function jtChallengePause(){const c=jtChallenge;if(!c||c.phase!=='running'||c.started===null)return;const now=performance.now();if(!jtChallengeSync(now))return;c.left=jtChallengeRemaining(now);c.started=null;fireHeld=false;}
function jtChallengeResume(){const c=jtChallenge;if(c?.phase==='running'&&c.started===null&&state==='play'&&!document.hidden&&c.account===jtChallengeAccount())c.started=performance.now();}
function jtChallengeActiveTarget(){const c=jtChallenge;return c?.phase==='running'?jtTrainTargets[JT_CHALLENGE_ORDER[c.index%JT_CHALLENGE_ORDER.length]]:null}
function jtChallengeToggle(){if(!jtTrainActive||state!=='play')return;if(jtChallenge){jtChallengeReset(true);updateHUD()}else jtChallengeStart()}
document.addEventListener('visibilitychange',()=>{if(!jtTrainActive)return;if(document.hidden)jtChallengePause();else jtChallengeResume()});
function jtTrainArena(){""")
rep("function jtTrainStop(){jtTrainActive=false;","function jtTrainStop(){jtChallengeReset();jtTrainActive=false;")
rep("function jtTrainReset(){jtTrainTargets=","function jtTrainReset(){jtChallengeReset();jtChallengeReadBest();jtTrainTargets=")
rep("function jtTrainShot(hit,wall,range,w){if(hit.actor&&hit.t<wall&&hit.t<range){const damage=hit.head?w.head:w.body;jtTrainStats.hits++;if(hit.head)jtTrainStats.bull++;jtTrainStats.damage+=damage;jtMissionTrain(hit.head);","function jtTrainShot(hit,wall,range,w){if(hit.actor&&hit.t<wall&&hit.t<range){const damage=hit.head?w.head:w.body;if(jtChallenge){if(jtChallenge.phase!=='running'||hit.actor!==jtChallengeActiveTarget())return;const c=jtChallenge;c.hits++;if(hit.head)c.bull++;c.damage+=damage;c.score+=hit.head?150:100;c.index++;}else{jtTrainStats.hits++;if(hit.head)jtTrainStats.bull++;jtTrainStats.damage+=damage;jtMissionTrain(hit.head);}")
rep("function jtTrainTick(dt){jtTrainTickT+=dt;","function jtTrainTick(dt){jtChallengeSync();jtTrainTickT+=dt;")
rep("function jtTrainDraw(){for(const a of jtTrainTargets){const f=a.flash>0,white=[.91,.92,.88],red=[.85,.17,.19],dark=[.17,.22,.26];","function jtTrainDraw(){const target=jtChallengeActiveTarget();for(const a of jtTrainTargets){const f=a.flash>0,active=a===target,white=target&&!active?[.36,.43,.48]:active?[1,.85,.36]:[.91,.92,.88],red=target&&!active?[.22,.29,.35]:active?[1,.59,.12]:[.85,.17,.19],dark=[.17,.22,.26];if(active){box(a.x,2.18,a.z,.36,.20,.24,[1,.79,.18],Math.PI/4,.83);box(a.x,.035,a.z,1.5,.045,1.0,[1,.73,.14],0,.8);}")
rep("function jtTrainMap(X,Z){for(const a of jtTrainTargets){mx.fillStyle='#ffc94b';","function jtTrainMap(X,Z){const target=jtChallengeActiveTarget();for(const a of jtTrainTargets){mx.fillStyle=target&&a!==target?'#668497':'#ffc94b';")
rep("const q=jtTrainStats,put=(id,v)=>","const c=jtChallenge,q=c||jtTrainStats,put=(id,v)=>")
rep("put('jtTrainDamage',q.damage);put('clock','∞');put('round','CAMPO JAVALI · TREINO LIVRE');put('ps',q.hits);put('bs',q.bull);","put('jtTrainDamage',c?c.score:q.damage);put('jtTrainDamageLabel',c?'PONTOS':'DANO');put('clock',c?('00:'+String(Math.ceil(jtChallengeRemaining())).padStart(2,'0')):'∞');put('round',c?'DESAFIO 30s · ALVO DOURADO · RECORDE '+jtChallengeBest:'CAMPO JAVALI · TREINO LIVRE');put('gameModeTag',c?'CAMPO JAVALI · DESAFIO 30s':'CAMPO JAVALI · TREINO LIVRE');put('ps',c?c.score:q.hits);put('bs',q.bull);put('jtChallengeBtn',c?'CANCELAR':'DESAFIO 30s');$('jtChallengeBtn').classList.toggle('jtCancel',!!c);$('jtChallengeBtn').setAttribute('aria-label',c?'Cancelar desafio e voltar ao treino':'Iniciar Desafio 30 segundos');$('jtChallengeBtn').hidden=c?.phase==='result';$('jtTrainMove').disabled=!!c;$('jtTrainClear').disabled=!!c;put('jtChallengePanelBest',jtChallengeBest);")
rep("function jtTrainResetStats(){jtTrainStats=","function jtTrainResetStats(){if(jtChallenge)return;jtTrainStats=")
rep("function shoot(){if(state!=='play'||player.hp<=0||prepActive()||jtEmoteIsOpen()||player.emoteT>0||fireCD>0||reloadT>0||(brActive&&(brLanding||!roundOwned[weapon])))return;","function shoot(){if(state!=='play'||player.hp<=0||prepActive()||jtEmoteIsOpen()||player.emoteT>0||fireCD>0||reloadT>0||(brActive&&(brLanding||!roundOwned[weapon])))return;if(jtTrainActive&&jtChallenge&&!jtChallengeSync())return;")
rep("if(jtTrainActive)jtTrainStats.shots++;else if(!brActive)jtStatsLocalShot();","if(jtTrainActive){if(jtChallenge)jtChallenge.shots++;else jtTrainStats.shots++}else if(!brActive)jtStatsLocalShot();")
rep("function showMenu(msg=''){jtEmoteClose();","function showMenu(msg=''){if(jtTrainActive&&hasGame)jtChallengePause();jtEmoteClose();")
rep("if(!jtTrainActive)lock();else{setFreeLook(false);yaw=0;pitch=-.055;}","if(!jtTrainActive)lock();else{setFreeLook(false);jtChallengeResume();}")
rep("$('jtTrainToggle').onclick=jtTrainPanelToggle;","$('jtTrainToggle').onclick=jtTrainPanelToggle;$('jtChallengeBtn').onclick=jtChallengeToggle;$('jtChallengeRetry').onclick=jtChallengeStart;$('jtChallengeBack').onclick=()=>{if(jtTrainActive&&state==='play'){jtChallengeReset(true);updateHUD()}};")
rep("if(jtTrainActive){jtTrainMoving=!jtTrainMoving;","if(jtTrainActive&&!jtChallenge){jtTrainMoving=!jtTrainMoving;")
rep("function applyIdentity(user,legacy=null){jtStatsRun=null;","function applyIdentity(user,legacy=null){if(jtChallenge)jtChallengeReset(true);jtChallengeBestAccount=null;jtStatsRun=null;")
rep("function jtTrainPanelToggle(){if(!jtTrainActive||state!=='play')return;","function jtTrainPanelToggle(){if(!jtTrainActive||state!=='play'||jtChallenge?.phase==='result')return;")
rep("if(state!=='play')return;if(brActive&&brFlight){brFlightStep(dt);return;}const preparing=prepActive();","if(state!=='play')return;if(jtTrainActive&&jtChallenge?.phase==='result'){updateHUD();return;}if(brActive&&brFlight){brFlightStep(dt);return;}const preparing=prepActive();")
rep('8 armas · alvos móveis e fixos · precisão ao vivo · grátis','8 armas · treino livre e Desafio 30s · grátis')
p.write_text(s)
