import json,base64,statistics as st,math
from pathlib import Path
p=Path(__file__).resolve().parent
s=(p/'reader.html').read_text()
data=json.JSONDecoder().raw_decode(s.split('const data=',1)[1])[0]
out=[]
for d in data:
 a=base64.b64decode(d['p'])
 # Follow the signed interface from four margins toward the centre.
 def edge(axis,x,z):
  j=902*axis+41*z+20+x
  return d['sign']*(a[j+41]-a[j])
 levels=range(21)
 scale=max(1,st.median(abs(edge(k,x,z))for k in (0,1)for x in range(-20,21)for z in levels))
 def path(k,side):
  v=[0]*21
  for i in range(20,0,-1):
   v=[max(v[j]-scale*abs(z-j) for j in range(max(0,z-1),min(21,z+2)))+edge(k,i*side,z) for z in levels]
  return [max(v[j]-scale*abs(z-j)for j in range(max(0,z-1),min(21,z+2)))for z in levels]
 paths=[path(k,side) for k in (0,1)for side in (-1,1)]
 axes=[]
 for k in (0,1):
  score=[sum(v[z] for v in paths[2*k:2*k+2]) for z in levels]
  axes.append(d['z0']+.5+max(levels,key=score.__getitem__))
 agree=abs(axes[0]-axes[1])<=1
 out.append(dict(tile=d['tile'],i=d['i'],peak=d['peak'],med=d['med'],axes=axes,agree=agree,z=st.mean(axes) if agree else d['mix']))
assert len(out)==723
