from PIL import Image
from pathlib import Path
import sys
label=sys.argv[1] if len(sys.argv)>1 else 'publish'
for k in ['pc','touch']:
 for id in ['jt_eclipse','ravena','ciborgue']:
  for pose in ['front','profile','back','armed','emote']:
   a=Image.open(f'/tmp/body-before-{k}-{id}-{pose}.png').convert('RGBA');b=Image.open(f'/tmp/body-{label}-{k}-{id}-{pose}.png').convert('RGBA')
   assert a.size==b.size and a.tobytes()==b.tobytes(),(k,id,pose)
print('PASS 30 masked/covered/legacy pose captures pixel-identical')
