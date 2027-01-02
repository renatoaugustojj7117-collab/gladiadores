from pathlib import Path
import sys
p=Path(sys.argv[1])/'index.html';s=p.read_text()
def replace(a,b):
 global s
 assert s.count(a)==1,(a[:140],s.count(a))
 s=s.replace(a,b)
# Keep avatar collision and actual gameplay gun pose/bodyBob intact. Visual body only.
replace("function jtMotionPose(a,key,air,crouch,sprint,gait=null){", """// Visual two-segment leg rig on the ground. Uses the existing travel-driven gait phase;
 // physics/colliders, server pose, aim and weapon origin stay untouched.
function jtGroundStride(gait,side){
 const phase=((gait.phase+(side===1?Math.PI:0))%(2*Math.PI)+2*Math.PI)%(2*Math.PI)/(2*Math.PI);
 const stance=phase<.58,u=stance?phase/.58:(phase-.58)/.42,smooth=u*u*(3-2*u),stride=(.225+.075*gait.mix)*gait.pace;
 return {phase,stance,u,z:(stance?1-2*u:-1+2*smooth)*stride};
}
function jtVisualBodyBob(a,gait){
 const old=bodyBob(a);if(a===hero)return a.emoteT>0?old:-.014;if(a.hp<=0||a.emoteT>0||gait.air)return old;
 const w=clamp(1-gait.crouch/.16,0,1),pace=gait.pace;
 // Pelvis rises at midstance, lowers on long strides; keep both leg targets in reach.
 const reach=Math.max(Math.abs(jtGroundStride(gait,-1).z),Math.abs(jtGroundStride(gait,1).z));
 const grounded=(Math.sqrt(Math.max(0,.738*.738-reach*reach))-.75)*clamp(pace/.15,0,1);
 return old+(grounded-old)*w;
}
function jtLegRig(a,side,gait,bob){
 const idle=a===hero;if(a.hp<=0||a.emoteT>0||gait.air||(!idle&&gait.pace<.015)||gait.crouch>=.16)return null;
 const blend=idle?1:clamp(gait.pace/.12,0,1)*clamp(1-gait.crouch/.16,0,1);
 const step=jtGroundStride(gait,side),phase=step.phase,stance=idle||step.stance,u=idle?.5:step.u,z=idle?side*.045:step.z;
 const lift=stance?0:(.12+.065*gait.mix)*gait.pace*Math.sin(Math.PI*u)**2;
 const pitch=stance?0:.14*gait.pace*Math.sin(2*Math.PI*u);
 const hy=.90+bob,ay=.15+lift+Math.abs(Math.sin(pitch))*.225;
 const L1=.44,L2=.31,dy=ay-hy,limit=Math.sqrt(Math.max(0,(L1+L2-.0001)**2-dy*dy)),az=clamp(z,-limit,limit),d=Math.max(.132,Math.hypot(dy,az));
 const dyN=dy/d,dzN=az/d,t=(L1*L1-L2*L2+d*d)/(2*d),h=Math.sqrt(Math.max(0,L1*L1-t*t));
 const ky=hy+dyN*t+dzN*h,kz=dzN*t-dyN*h;
 const thigh=Math.atan2(-kz,hy-ky),shin=Math.atan2(kz-az,ky-ay);
 return {blend,stance,phase,hy,ky,kz,ay,az,thigh,shin,pitch,sections:new Map()};
}
function jtLegSection(r,y){
 let s=r.sections.get(y);if(s)return s;
 let cy,cz,ang;
 if(y<=.15){const d=y-.15,cs=Math.cos(r.pitch),sn=Math.sin(r.pitch);cy=r.ay+d*cs;cz=r.az+d*sn;ang=r.pitch;}
 else if(y<.46){const u=(y-.15)/.31;cy=r.ay+(r.ky-r.ay)*u;cz=r.az+(r.kz-r.az)*u;const b=clamp((y-.15)/.075,0,1),k=clamp((.46-y)/.080,0,1);ang=(r.pitch+(r.shin-r.pitch)*b)*k+(r.thigh+r.shin)*.5*(1-k);}
 else {const u=(y-.46)/.44;cy=r.ky+(r.hy-r.ky)*u;cz=r.kz*(1-u);const k=clamp((y-.46)/.080,0,1);ang=(r.thigh+r.shin)*.5*(1-k)+r.thigh*k;}
 s=[cy,cz,Math.cos(ang),Math.sin(ang)];r.sections.set(y,s);return s;
}
function jtLegDeform(r,q){const [y,z,c,s]=jtLegSection(r,q[1]);return [q[0],y-q[2]*s,z+q[2]*c];}
function jtLegDeformNormal(r,q,n){const [,,c,s]=jtLegSection(r,q[1]);return [n[0],n[1]*c-n[2]*s,n[1]*s+n[2]*c];}
function jtShoulderWeight(y){const t=clamp((y-1.29)/.185,0,1);return t*t*(3-2*t)*.96;}
function jtMotionPose(a,key,air,crouch,sprint,gait=null){""")
# broaden shoulder/upper torso and shorten neck; smooth upper arms near chest.
replace("[.79,.242,.155],[.91,.236,.143],[1,.201,.111]","[.79,.242,.155],[.91,.244,.143],[1,.234,.121]")
replace("[.70,.080,.077],[.87,.087,.087],[1,.075,.073]","[.70,.080,.077],[.87,.091,.088],[1,.084,.079]")
replace("sign*.105*Math.max(0,(t-.60)/.40)","sign*.126*Math.max(0,(t-.54)/.46)")
replace("const y=head?1.595+(q[1]-lo)*.65:leg?q[1]*1.20:key==='torso'?.89+(q[1]-.75)*.83:q[1];", """let y=head?1.567+(q[1]-lo)*.65:leg?q[1]*1.20:key==='torso'?.89+(q[1]-.75)*.83:q[1];
 if(key==='torso')y-=.040*nx*nx*clamp((t-.80)/.20,0,1);
 if(arm)y-=.044*clamp((t-.82)/.18,0,1)*Math.min(1,nx*nx+.40*nz*nz);""")
replace("if(m<.05||Math.abs(n[1])>.9)return n;if(key==='cabeca')","if(n[1]>.9&&(key==='torso'||key.startsWith('braco')))return norm([nx*.29,1,nz*.14]);if(m<.05||Math.abs(n[1])>.9)return n;if(key==='cabeca')")
replace("[[1.49,.103,.086,0,0],[1.54,.073,.067,0,0],[1.59,.073,.071,0,-.004],[1.63,.076,.074,0,-.006]]","[[1.49,.103,.086,0,0],[1.53,.076,.069,0,0],[1.565,.074,.071,0,-.004],[1.60,.076,.074,0,-.006]]")
# Fix sleeve top and hand bottom caps, keep texture on other four faces.
replace("fill(0,.90,1,.10,grad(0,.90,1,1,[[0,'#c99571'],[.5,'#b88565'],[1,'#9b694d']]));\n  }","fill(0,.90,1,.10,grad(0,.90,1,1,[[0,'#c99571'],[.5,'#b88565'],[1,'#9b694d']]));\n   if(f===4)fill(0,0,1,1,grad(0,0,1,1,[[0,'#303b42'],[1,'#1a272e']]));else if(f===5)fill(0,0,1,1,'#b88565');\n  }")
# change visual bob, separate game bob; share per-leg sections between mesh parts.
replace("const crouch=crouchAmount(a),bob=bodyBob(a),r=a.angle,cs=Math.cos(r),sn=Math.sin(r),gait=jtGaitFrame(a),combatGun", "const crouch=crouchAmount(a),r=a.angle,cs=Math.cos(r),sn=Math.sin(r),gait=jtGaitFrame(a),bob=jtVisualBodyBob(a,gait),legRigs=[jtLegRig(a,-1,gait,bob),jtLegRig(a,1,gait,bob)],combatGun")
# insert anchor transform functions after gait params before old transforms; use same world and normal logic.
a="const gripAttached=arm&&!dead&&!(a.emoteT>0)&&!(a===hero&&jtPreviewId),freeMix=gripAttached&&sg===-1?gait.mix:0,gripFrames=gripAttached?new Map():null;const transform=q=>{const h=human(q);if(gripAttached&&!freeMix)return jtGripArm(a,g,sg,h,null,gripFrames);"
b="""const gripAttached=arm&&!dead&&!(a.emoteT>0)&&!(a===hero&&jtPreviewId),freeMix=gripAttached&&sg===-1?gait.mix:0,gripFrames=gripAttached?new Map():null,rig=leg?legRigs[sg===1?1:0]:null;
 const shoulder=(h,world)=>{if(!arm||dead)return world;const k=jtShoulderWeight(h[1]);if(k<=0)return world;let v=[h[0],h[1]-drop,h[2]+back];if(motion.lean)v=add(rotate(sub(v,[0,.75,0]),motion.lean),[0,.75,0]);v[1]+=bob;const anchor=yawRotate(v);anchor[0]+=a.x;anchor[1]+=a.y;anchor[2]+=a.z;return world.map((x,i)=>x+(anchor[i]-x)*k);};
 const shoulderNormal=(h,base,world)=>{if(!arm||dead)return world;const k=jtShoulderWeight(h[1]);if(k<=0)return world;const anchor=yawRotate(rotate(base,motion.lean));return norm(world.map((x,i)=>x+(anchor[i]-x)*k));};
 const transform=q=>{const h=human(q);if(rig&&rig.blend>=.999){const v=jtLegDeform(rig,h),w=yawRotate(v);return [w[0]+a.x,w[1]+a.y,w[2]+a.z];}if(gripAttached&&!freeMix)return shoulder(h,jtGripArm(a,g,sg,h,null,gripFrames));"""
replace(a,b)
replace("v[1]+=bob;if(dead)v=rotate(v,Math.PI/2);let w=yawRotate(v),free=[w[0]+a.x,w[1]+a.y+(dead?.28:0),w[2]+a.z];if(freeMix>0&&freeMix<1){const held=jtGripArm(a,g,sg,h,null,gripFrames);return held.map((x,i)=>x+(free[i]-x)*freeMix)}return free};", """v[1]+=bob;if(rig){const grounded=jtLegDeform(rig,h);for(let i=0;i<3;i++)v[i]+=(grounded[i]-v[i])*rig.blend;}if(dead)v=rotate(v,Math.PI/2);let w=yawRotate(v),free=[w[0]+a.x,w[1]+a.y+(dead?.28:0),w[2]+a.z];if(freeMix>0&&freeMix<1){const held=jtGripArm(a,g,sg,h,null,gripFrames);return shoulder(h,held.map((x,i)=>x+(free[i]-x)*freeMix))}return shoulder(h,free)};""")
replace("if(a===hero){motion.bend=0;motion.lean=0;}","if(a===hero){motion.bend=arm&&jtPreviewId&&!a.emoteT?-.14:0;motion.hinge=arm&&jtPreviewId&&!a.emoteT?1.10:motion.hinge;motion.lean=0;}")
replace("if(gripAttached&&!freeMix)return jtGripArm(a,g,sg,human(q),base,gripFrames);","if(rig&&rig.blend>=.999)return yawRotate(jtLegDeformNormal(rig,human(q),base));if(gripAttached&&!freeMix){const h=human(q);return shoulderNormal(h,base,jtGripArm(a,g,sg,h,base,gripFrames));}")
replace("if(leg&&crouch>0)v=kneeNormal(v,q,a);const free=yawRotate(dead?rotate(v,Math.PI/2):v);if(freeMix>0&&freeMix<1){const held=jtGripArm(a,g,sg,human(q),base,gripFrames);return norm(held.map((x,i)=>x+(free[i]-x)*freeMix))}return free;};","if(leg&&crouch>0)v=kneeNormal(v,q,a);if(rig){const grounded=jtLegDeformNormal(rig,human(q),base);v=norm(v.map((x,i)=>x+(grounded[i]-x)*rig.blend));}const free=yawRotate(dead?rotate(v,Math.PI/2):v);if(freeMix>0&&freeMix<1){const h=human(q),held=jtGripArm(a,g,sg,h,base,gripFrames);return shoulderNormal(h,base,norm(held.map((x,i)=>x+(free[i]-x)*freeMix)))}return arm?shoulderNormal(human(q),base,free):free;};")
replace("hero.y=jtPreviewId?0:.008*(1+Math.sin(elapsed*1.8));","hero.y=0;")
p.write_text(s)
