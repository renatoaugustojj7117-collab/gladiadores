from pathlib import Path
import sys
p=Path(sys.argv[1]);s=p.read_text()
def replace(a,b):
 global s
 assert s.count(a)==1,(s.count(a),a[:100]);s=s.replace(a,b,1)
replace('function drawHeldGun(g){\n const {id,at,f,grip}=g,','function drawHeldGun(g,closeModel=false){\n const {id,at,f,grip}=g,')
replace("const bevel=jtMaterialQuality==='detail'&&Math.hypot(grip[0]-cam[0],grip[1]-cam[1],grip[2]-cam[2])<9;","const bevel=closeModel&&jtMaterialQuality==='detail';")
replace("a.arm!=null&&!a.airPhase)))drawHeldGun(g);if(a!==hero", "a.arm!=null&&!a.airPhase)))drawHeldGun(g,a===hero||a===player);if(a!==hero")
replace('drawHeldGun(jtFirstViewPose(player));','drawHeldGun(jtFirstViewPose(player),true);')
p.write_text(s)
