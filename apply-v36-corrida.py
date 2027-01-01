from pathlib import Path
import sys
p=Path(sys.argv[1])/'index.html';s=p.read_text()
def rep(a,b):
 global s
 assert s.count(a)==1,(a[:100],s.count(a))
 s=s.replace(a,b,1)
# Distance-controlled phase (reference's 9 and 14 rad/s) without changing movement speeds or collisions.
rep("if(a.moving)a.walk+=travelled*(a.run?3.8:3.0);","if(a.moving)a.walk+=travelled*(a.run?2.23:2.08);")
# Render-only run pose. Use actual elapsed game time, immediate hold for aiming/firing.
gait="""// Original rig adapted to the user's reference: stride cadence from actual travelled distance,
 // gradual idle/walk/sprint, counter-swing, lower running carry. No changes to gameplay collision or shot rays.
function jtGaitFrame(a){
 const pace=clamp(a.pace||0,0,1),air=a.y>(a.ground||0)+.04,crouch=crouchAmount(a),phase=a.walk||0;
 const hold=a===hero||a.hp<=0||a.emoteT>0||air||crouch>.08||a.flashUntil>elapsed||(a===player&&(aiming||fireHeld||reloadT>0));
 const target=!hold&&a.run&&pace>.18?1:0;
 const dt=clamp(elapsed-(a.jtGaitAt??(elapsed-1/60)),0,.10);a.jtGaitAt=elapsed;
 const prior=a.jtGaitBlend||0;let mix=hold?0:prior+(target-prior)*(1-Math.exp(-12*dt));
 if(mix<.005)mix=0;if(mix>.995)mix=1;a.jtGaitBlend=mix;
 return {pace,phase,mix,air,crouch,hold,lean:(.035+.17*mix)*pace*(1-crouch)};
}
function jtSprintCarry(a,base,gait){
 const m=gait.mix;if(!m)return base;
 const phase=gait.phase,gripRun=avatarLocal(a,.26,1.04+bodyBob(a)+.025*Math.cos(phase),.19+.065*Math.sin(phase));
 const yaw=a.angle+.10*Math.sin(phase),pitch=-.26,fRun=[Math.sin(yaw)*Math.cos(pitch),Math.sin(pitch),Math.cos(yaw)*Math.cos(pitch)];
 const grip=base.grip.map((v,i)=>v+(gripRun[i]-v)*m),f=norm(base.f.map((v,i)=>v+(fRun[i]-v)*m)),right=norm(cross([0,1,0],f)),up=cross(f,right),length=base.length,at=(x,y,z)=>add(grip,add(mul(right,x),add(mul(up,y),mul(f,z))));
 return {id:base.id,grip,f,right,up,at,length,muzzle:at(0,.085,length),visualLean:gait.lean*m};
}
"""
rep("function jtMotionPose(a,key,air,crouch,sprint){",gait+"function jtMotionPose(a,key,air,crouch,sprint,gait=null){")
rep("let bend=0,hinge=0,lean=0;","let bend=0,hinge=0,lean=0,ankle=0;")
rep("if(leg){hinge=.375;bend=(air?(side===1?.72:.40):Math.max(0,Math.sin(phase))*pace*(sprint?.94:.52))*(1-crouch);}\n  if(arm&&side===-1&&sprint){hinge=1.08;bend=-.58*pace;}\n  lean=(sprint?.13:.045)*pace*(1-crouch);\n }\n return {bend,hinge,lean};",
"""if(leg){hinge=.46;bend=(air?(side===1?.72:.40):Math.max(0,Math.sin(phase))*pace*(.50+.42*(gait?.mix??(sprint?1:0))))*(1-crouch);if(!air&&crouch<.08)ankle=.12*Math.sin(phase-.7)*pace;}
  if(arm&&side===-1&&sprint){hinge=1.08;bend=-.50*pace*(gait?.mix??1);}
  lean=leg?0:(gait?.lean??((sprint?.13:.045)*pace*(1-crouch)));
 }
 return {bend,hinge,lean,ankle};""")
# add adjacent heel/toe roll, shared by shoe and shin, preserves mesh continuity
rep("if(!pose.bend||q[1]>=pose.hinge)return q.slice();\n const t=Math.min(1,(pose.hinge-q[1])/.09),a=pose.bend*t,y=q[1]-pose.hinge,z=q[2];\n return [q[0],pose.hinge+y*Math.cos(a)-z*Math.sin(a),y*Math.sin(a)+z*Math.cos(a)];",
"""let v=q;
 if(pose.ankle&&q[1]<.18){const k=pose.ankle*clamp((.18-q[1])/.13,0,1),c=Math.cos(k),s=Math.sin(k),y=q[1]-.15,z=q[2]-.022;v=[q[0],.15+y*c-z*s,.022+y*s+z*c];}
 if(!pose.bend||v[1]>=pose.hinge)return v.slice();
 const t=Math.min(1,(pose.hinge-v[1])/.09),a=pose.bend*t,y=v[1]-pose.hinge,z=v[2];
 return [v[0],pose.hinge+y*Math.cos(a)-z*Math.sin(a),y*Math.sin(a)+z*Math.cos(a)];""")
# Shoulder follows torso during lowered running carry.
rep("const shoulder=avatarLocal(a,side*.285,1.435+bodyBob(a),0);","const lean=g.visualLean||0,shoulder=avatarLocal(a,side*.285,1.435+bodyBob(a)-.685*(1-Math.cos(lean)),.685*Math.sin(lean));")
# g is purely rendering pose, separate gunPose used by gameplay
rep("const crouch=crouchAmount(a),bob=bodyBob(a),r=a.angle,cs=Math.cos(r),sn=Math.sin(r),g=a===hero?jtLobbyGunPose(a):gunPose(a,isBot),air=a.y>(a.ground||0)+.04,dead=a.hp<=0;",
"""const crouch=crouchAmount(a),bob=bodyBob(a),r=a.angle,cs=Math.cos(r),sn=Math.sin(r),gait=jtGaitFrame(a),combatGun=a===hero?jtLobbyGunPose(a):gunPose(a,isBot),g=jtSprintCarry(a,combatGun,gait),air=a.y>(a.ground||0)+.04,dead=a.hp<=0;""")
rep("angle=air?(sign===1?-.43:.38):Math.sin(a.walk+(sign===1?Math.PI:0))*(a.run?.78:.47)*a.pace;",
    "angle=air?(sign===1?-.43:.38):Math.sin(a.walk+(sign===1?Math.PI:0))*(.44+.35*gait.mix)*gait.pace;")
rep("angle=sign===1?-1.16:(a.run&&!aiming&&!fireHeld)?-Math.sin(a.walk)*.65*a.pace:-1.28;",
    "angle=sign===1?-1.16:gait.mix>0?-.12-Math.sin(a.walk)*.68*gait.pace:-1.28;")
rep("const sprint=a.run&&(a!==player||(!aiming&&!fireHeld))&&!(a.flashUntil>elapsed),motion=jtMotionPose({...a,dead},key,air,crouch,sprint);",
    "const sprint=gait.mix>0,motion=jtMotionPose({...a,dead},key,air,crouch,sprint,gait);")
# Blend free arm from grip to opposite swing, never detach weapon hand.
rep("const gripAttached=arm&&!dead&&!(a.emoteT>0)&&!(a===hero&&jtPreviewId),gripFrames=gripAttached?new Map():null;const transform=q=>{if(gripAttached)return jtGripArm(a,g,sg,human(q),null,gripFrames);let v=",
    "const gripAttached=arm&&!dead&&!(a.emoteT>0)&&!(a===hero&&jtPreviewId),freeMix=gripAttached&&sg===-1?gait.mix:0,gripFrames=gripAttached?new Map():null;const transform=q=>{const h=human(q);if(gripAttached&&!freeMix)return jtGripArm(a,g,sg,h,null,gripFrames);let v=")
rep("sub(jtFlex(human(q),motion),p)","sub(jtFlex(h,motion),p)")
rep("let w=yawRotate(v);return [w[0]+a.x,w[1]+a.y+(dead?.28:0),w[2]+a.z]};",
    "let w=yawRotate(v),free=[w[0]+a.x,w[1]+a.y+(dead?.28:0),w[2]+a.z];if(freeMix>0&&freeMix<1){const held=jtGripArm(a,g,sg,h,null,gripFrames);return held.map((x,i)=>x+(free[i]-x)*freeMix)}return free};")
rep("if(gripAttached)return jtGripArm(a,g,sg,human(q),base,gripFrames);let bend=q[1]<motion.hinge?motion.bend*Math.min(1,(motion.hinge-q[1])/.09):0;",
    "if(gripAttached&&!freeMix)return jtGripArm(a,g,sg,human(q),base,gripFrames);let bend=q[1]<motion.hinge?motion.bend*Math.min(1,(motion.hinge-q[1])/.09):0;if(motion.ankle&&q[1]<.18)bend+=motion.ankle*clamp((.18-q[1])/.13,0,1);")
rep("return yawRotate(dead?rotate(v,Math.PI/2):v);};",
    "const free=yawRotate(dead?rotate(v,Math.PI/2):v);if(freeMix>0&&freeMix<1){const held=jtGripArm(a,g,sg,human(q),base,gripFrames);return norm(held.map((x,i)=>x+(free[i]-x)*freeMix))}return free;};")
# keep separate finger pose for unarmed; free swinging hand stays naturally curled in combat.
rep("V36 · ANATOMIA + FLUIDEZ","V36 · CORRIDA + ANATOMIA")
p.write_text(s)
s=p.read_text()
rep('<span id="hptext">HP 200/200</span>','<span id="hptext">HP 200/200</span><span id="jtActionStatus" hidden></span>')
rep('function updateHUD(){paintStanceButtons();','function updateHUD(){paintStanceButtons();const action=reloadT>0?"RECARREGANDO":player.emoteT>0?"EMOTE":player.y>(player.ground||0)+.06?"NO AR":crouching?"AGACHADO":aiming?"MIRANDO":player.run?"CORRENDO":"";const status=$(\'jtActionStatus\');status.hidden=!action;jtHudText(\'jtActionStatus\',action);')
rep('</head>','<style id="jtGaitHudStyle">#jtActionStatus{position:absolute;right:0;bottom:calc(100% + 4px);border:1px solid #79d9e45c;background:#081a26c9;padding:2px 7px;border-radius:4px;font:700 10px Arial;color:#c9f8ff;white-space:nowrap;pointer-events:none;}#jtActionStatus[hidden]{display:none!important}body.mobile-controls #jtActionStatus{font-size:8px;padding:2px 4px}</style></head>')
p.write_text(s)
# The existing launcher rewrites V35.4 animation anchors at startup. Retarget only
# these three obsolete cosmetic anchors so it never overwrites the new stride.
p=Path(sys.argv[1])/'server.cjs';s=p.read_text()
rep('"a.walk+=travelled*(a.run?3.8:3.0)","a.walk+=travelled*(a.run?3.25:2.9)"','"a.walk+=travelled*(a.run?3.8:3.0)","a.walk+=travelled*(a.run?2.23:2.08)"')
rep('["html","(a.run?.78:.47)*a.pace","(a.run?.86:.50)*a.pace"],','')
rep('["html","(a.run&&!aiming&&!fireHeld)?-Math.sin(a.walk)","(a.run&&(a!==player||!aiming&&!fireHeld))?-Math.sin(a.walk)"],','')
p.write_text(s)
