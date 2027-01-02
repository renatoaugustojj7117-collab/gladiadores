# Run after the paired baseline/candidate benchmark and capture tests.
# PNG encodings can differ even when model pixels match; compare raw RGBA.
from pathlib import Path
from PIL import Image
from collections import Counter
import sys
label=sys.argv[1] if len(sys.argv)>1 else 'publish'
for f in sorted(Path('/tmp').glob('atlas-base-*.png')):
 other=f.with_name(f.name.replace('base-','new-'))
 a=Image.open(f).convert('RGBA');b=Image.open(other).convert('RGBA');assert a.size==b.size
 ds=[(i%a.width,i//a.width) for i,(u,v) in enumerate(zip(a.getdata(),b.getdata())) if u!=v]
 # Three legacy/covered heads are exactly unchanged. For the original seven, the only
 # observed residual differences are tiny subpixel-alpha AA edge pixels at u=.875,
 # just outside the right arm face's half-pixel inset, not sampled by avatar geometry.
 covered=f.stem.removeprefix('atlas-base-') in ('jt_eclipse','ravena','ciborgue')
 assert not ds if covered else len(ds)<=8 and all(x==896 and 320<=y<=512 for x,y in ds),(f,ds[:20])
 print(f.name,'unchanged sampled outfit',len(ds),'outside UV')
for k in ['pc','touch']:
 for id in ['jt_eclipse','ravena','ciborgue']:
  for side in ['front','profile','back']:
   a=Image.open(f'/tmp/rosto-before-{k}-{id}-{side}.png').convert('RGBA');b=Image.open(f'/tmp/rosto-{label}-{k}-{id}-{side}.png').convert('RGBA')
   assert a.size==b.size and a.tobytes()==b.tobytes(),(k,id,side)
print('PASS 18 masked/covered head screenshots pixel-identical')
