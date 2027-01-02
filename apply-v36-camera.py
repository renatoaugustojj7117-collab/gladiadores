from pathlib import Path
import sys
p=Path(sys.argv[1]);s=p.read_text()
def rep(a,b):
 global s
 assert s.count(a)==1,(s.count(a),a[:100])
 s=s.replace(a,b,1)
rep('<div id="hud"><div id="jtFpsHud"', '<div id="hud"><button id="jtPerspective" type="button" aria-label="Alternar primeira e terceira pessoa" title="Alternar câmera [P]" aria-pressed="false">3ª PESSOA</button><div id="jtFpsHud"')
# Insert style before the close of existing first style block.
pos=s.index('</style>')
s=s[:pos]+'''\n#hud #jtPerspective{position:absolute;right:2.1%;top:30%;z-index:7;pointer-events:auto!important;border:1px solid #79c9dd;background:#122332e8;color:#e8fdff;border-radius:8px;padding:8px 10px;font:800 11px Arial;min-height:34px;touch-action:manipulation}
#hud #jtPerspective[aria-pressed="true"]{background:#10818c;color:white;border-color:#6de9dc}
body.mobile-controls #hud #jtPerspective{right:2%;top:25%;font-size:10px;min-height:29px;padding:5px 7px}
body:not(.in-match) #jtPerspective{display:none!important}
'''+s[pos:]
# A perspective preference only on this browser; it never changes a network or player profile field.
rep('function camera(){if(jtSquadActive', '''let jtFirstPerson=false;try{jtFirstPerson=gameStorage.getItem('jt_camera_v36')==='first'}catch{}
function jtFirstViewActive(){return jtFirstPerson&&player&&player.hp>0&&!player.emoteT&&!brActive&&hasGame&&state==='play'}
function jtSetPerspective(first){jtFirstPerson=!!first;try{gameStorage.setItem('jt_camera_v36',first?'first':'third')}catch{}jtPaintPerspective();}
function jtPaintPerspective(){const b=$('jtPerspective');b.textContent=jtFirstPerson?'1ª PESSOA':'3ª PESSOA';b.setAttribute('aria-pressed',String(jtFirstPerson));if($('jtPerspectiveUi'))$('jtPerspectiveUi').value=jtFirstPerson?'first':'third';}
function camera(){if(jtSquadActive''')
rep('dir=[Math.sin(yaw)*Math.cos(pitch),Math.sin(pitch),Math.cos(yaw)*Math.cos(pitch)];let r=', '''dir=[Math.sin(yaw)*Math.cos(pitch),Math.sin(pitch),Math.cos(yaw)*Math.cos(pitch)];
 if(jtFirstViewActive()){cam=[player.x+Math.sin(yaw)*crouchBack(player),player.y+1.72-crouchDrop(player),player.z+Math.cos(yaw)*crouchBack(player)];return;}
 let r=''')
# Cosmetic pose: based on camera and local animation state. No world equipment/movement/network state mutation.
rep('function jtGripArm(a,g,side,q,n,prepared=null){','''function jtFirstViewPose(a){
 const id=weapon,base=dir.slice(),right=norm(cross([0,1,0],base)),up=cross(base,right),phase=a.walk,pace=clamp(a.pace||0,0,1),moving=pace*(a.run?1:.65),reload=reloadT>0?Math.sin(Math.PI*clamp(reloadT/weapons[id].reload,0,1)):0,settle=clamp(fireCD/.16,0,1);
 const grip=add(cam,add(mul(base,.68-.045*settle),add(mul(right,-(aiming?.085:.20)+.025*Math.sin(phase)*moving),mul(up,-(aiming?.22:.31)-.09*reload+.028*Math.cos(phase*2)*moving))));
 const f=norm(add(base,mul(up,-.18*reload+.015*Math.sin(phase)*moving))),rr=norm(cross([0,1,0],f)),uu=cross(f,rr),length=weapons[id].length,at=(x,y,z)=>add(grip,add(mul(rr,x),add(mul(uu,y),mul(f,z))));
 const viewShoulder=side=>add(cam,add(mul(base,.26),add(mul(right,side===1?-.34:.34),mul(up,side===1?-.54:-.58))));
 return {id,grip,f,right:rr,up:uu,length,at,muzzle:at(0,.085,length),viewShoulder};
}
function jtGripArm(a,g,side,q,n,prepared=null){''')
rep("const lean=g.visualLean||0,shoulder=avatarLocal(a,side*.285,1.435+bodyBob(a)-.685*(1-Math.cos(lean)),.685*Math.sin(lean));","const lean=g.visualLean||0,shoulder=g.viewShoulder?g.viewShoulder(side):avatarLocal(a,side*.285,1.435+bodyBob(a)-.685*(1-Math.cos(lean)),.685*Math.sin(lean));")
rep("function newCharacter(a,isBot){","function newCharacter(a,isBot,viewOnly=false){")
rep("g=jtSprintCarry(a,combatGun,gait),air=", "g=viewOnly?jtFirstViewPose(a):jtSprintCarry(a,combatGun,gait),air=")
rep("closed&&gait.mix>.65?", "closed&&!viewOnly&&gait.mix>.65?")
# Skip body and head meshes when displaying own hands; leave other players untouched.
rep("for(const sourceMesh of (derived?modelParts.slice(0,6).concat(detailMeshes(skinId),jtFootMeshes(jtTailoredSkin(skinId)),jtAnatomyMeshes(),fingers,bareHead):modelParts.concat(jtFootMeshes(),jtAnatomyMeshes(),fingers))){const source=", "for(const sourceMesh of (derived?modelParts.slice(0,6).concat(detailMeshes(skinId),jtFootMeshes(jtTailoredSkin(skinId)),jtAnatomyMeshes(),fingers,bareHead):modelParts.concat(jtFootMeshes(),jtAnatomyMeshes(),fingers))){if(viewOnly&&!sourceMesh[0].startsWith('braco'))continue;const source=")
rep("freeMix=gripAttached&&sg===-1?gait.mix:0", "freeMix=gripAttached&&!viewOnly&&sg===-1?gait.mix:0")
rep("const shoulder=(h,world)=>{if(!arm||dead)return world;", "const shoulder=(h,world)=>{if(viewOnly||!arm||dead)return world;")
rep("const shoulderNormal=(h,base,world)=>{if(!arm||dead)return world;", "const shoulderNormal=(h,base,world)=>{if(viewOnly||!arm||dead)return world;")
rep("if(a!==hero)box(a.x,.018,a.z,.88,.015,.70,[.16,.18,.18]);\n if(!fallback)","if(!viewOnly&&a!==hero)box(a.x,.018,a.z,.88,.015,.70,[.16,.18,.18]);\n if(!fallback)")
# Original shot effects remain in world; cosmetic display uses its own transform.
rep("const m=a.shotMuzzle||g.muzzle,d=a.shotDirection||g.f;","const m=viewOnly?g.muzzle:a.shotMuzzle||g.muzzle,d=viewOnly?g.f:a.shotDirection||g.f;")
rep("&&!(jtSquadActive&&player.hp<=0))character(player,false);","&&!(jtSquadActive&&player.hp<=0)&&!jtFirstViewActive())character(player,false);")
rep("drawAngel(b);if(fallback)softRender(w,h);","drawAngel(b);if(jtFirstViewActive()){if(!fallback)gl.clear(gl.DEPTH_BUFFER_BIT);if(!newCharacter(player,false,true))drawHeldGun(jtFirstViewPose(player));}if(fallback)softRender(w,h);")
rep("if(state!=='play')return;if(e.code==='F2'", "if(state!=='play')return;if(e.code==='KeyP'){e.preventDefault();if(!e.repeat)jtSetPerspective(!jtFirstPerson);return}if(e.code==='F2'")
rep("$('jtLobbyEmote').onclick=jtLobbyEmoteToggle;", "$('jtLobbyEmote').onclick=jtLobbyEmoteToggle;$('jtPerspective').addEventListener('pointerdown',e=>{e.stopPropagation();e.preventDefault();jtSetPerspective(!jtFirstPerson)});$('jtPerspective').addEventListener('click',e=>{if(e.detail===0)jtSetPerspective(!jtFirstPerson)});jtPaintPerspective();")
rep("case 'settings':title='CONFIGURAÇÕES';h=line('CENÁRIO DO LOBBY'", "case 'settings':title='CONFIGURAÇÕES';h=line('CÂMERA NA PARTIDA','<select id=\"jtPerspectiveUi\"><option value=\"third\">Terceira pessoa</option><option value=\"first\">Primeira pessoa</option></select>')+line('CENÁRIO DO LOBBY'")
rep("if(page==='settings'){initMusicSettings();", "if(page==='settings'){initMusicSettings();jtPaintPerspective();$('jtPerspectiveUi').onchange=e=>jtSetPerspective(e.target.value==='first');")
s=s.replace("V: emote · 1/2/3:", "V: emote · P: câmera · 1/2/3:")
p.write_text(s)
s=p.read_text()
rep('right:2.1%;top:30%;z-index:7','right:26.5%;top:2%;z-index:7')
rep('mul(base,.68-.045*settle)','mul(base,.89-.045*settle)')
rep('mul(up,-(aiming?.22:.31)-.09*reload','mul(up,-(aiming?.23:.36)-.09*reload')
rep('function jtSprintCarry(a,base,gait){','''function jtHeldGesture(a,base,gait){
 if(a===hero||a.hp<=0||a.emoteT>0)return base;
 const recharge=a===player&&reloadT>0?Math.sin(Math.PI*clamp(reloadT/weapons[base.id].reload,0,1)):0;
 const pulse=a.flashUntil>elapsed?clamp((a.flashUntil-elapsed)/.12,0,1):0;
 const sway=gait.mix<.05&&!gait.hold?Math.sin(gait.phase)*gait.pace*.025:0;
 if(!recharge&&!pulse&&!sway)return base;
 const grip=add(base.grip,add(mul(base.right,sway),add(mul(base.up,-.065*recharge+.016*pulse),mul(base.f,-.045*recharge-.035*pulse))));
 const f=norm(add(base.f,mul(base.up,-.20*recharge+.035*pulse))),right=norm(cross([0,1,0],f)),up=cross(f,right),length=base.length,at=(x,y,z)=>add(grip,add(mul(right,x),add(mul(up,y),mul(f,z))));
 return {...base,grip,f,right,up,at,muzzle:at(0,.085,length)};
}
function jtSprintCarry(a,base,gait){''')
rep('g=viewOnly?jtFirstViewPose(a):jtSprintCarry(a,combatGun,gait),air=', 'g=viewOnly?jtFirstViewPose(a):jtHeldGesture(a,jtSprintCarry(a,combatGun,gait),gait),air=')
p.write_text(s)
