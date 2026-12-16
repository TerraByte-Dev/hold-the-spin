"""Bake subpixel silhouette paths for one revolution. Retain editable XYZ lines, timing and palette."""
from shapes import *
import sys,base64
def encode(a):
 return base64.b64encode(np.ascontiguousarray(a,dtype='<i2').tobytes()).decode()
def data(k):
 # Each loop begins with a count. Negative values encode clipped Y masks on paws and throat.
 out=[]
 for i in range(480):
  a=outline_at(k,i)
  cuts=np.flatnonzero((np.linalg.norm(a[1:,:2]-a[:-1,3:5],axis=1)>.0001)|(np.abs(np.diff(a[:,8]))>.5))+1
  strokes=np.split(a,cuts)
  if k==10:assert any(s[:,1].min() < -200 and s[:,8].min()==1 for s in strokes)
  out.append(len(strokes))
  for s in strokes:
   pts=cv2.approxPolyDP(s[:,:2].astype('f'),.48,True).reshape(-1,2)
   out.extend((len(pts),185 if s[0,6]<1.9 else (-245 if s[:,8].min()<.999 else round(100*s[0,6]))))
   out.extend(np.rint(pts*4).astype('i').ravel())
 t=films[k]
 m=get(k);a=m.seg.copy();a[:,:6]*=8;a[:,6:]*=10000
 assert abs(a).max()<32767
 return dict(wires=encode(a.round()),frames=encode(out),tilt=t[3],angle=t[4],white='#'+t[6],accent='#'+pins[k])
if __name__=='__main__':
 out=Path(sys.argv[1]) if len(sys.argv)>1 else Path('.')
 out.mkdir(exist_ok=True,parents=True)
 for k,name in ((10,'cat'),(11,'car')):
  dest=out/(name+'.js')
  dest.write_text('const model = '+json.dumps(data(k),separators=(',',':'))+';\n',encoding='utf-8')
  print(name,dest.stat().st_size,flush=True)

