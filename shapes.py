"""Second Sight, Hold the Spin. Layers of parametric curves, no depth sort, no change in angular velocity."""
from pathlib import Path
from math import sin,cos,pi
from functools import lru_cache
import os,math,json
import numpy as np
from scipy.interpolate import CubicSpline,PchipInterpolator
from scipy.ndimage import gaussian_filter1d
from scipy.spatial import ConvexHull
import cv2
cv2.setNumThreads(1)
T=2*pi;D=32;period=8
# title, seconds, turns, inclination, opening angle, tint, wire, dark
films={10:('Night Index - Mooncat',32,4,-.123,-.455,'87CEFF','DAF5FF','060A18'),
       11:('Night Index - Strada',32,4,-.33,-.948,'FFA984','FFF0DA','110913')}
pins={10:'FFC561',11:'FF563E'}
def filename(k):return f'{k+2:02d} - {films[k][0]}.mp4'
def hue(h):return [int(h[j:j+2],16) for j in [0,2,4]]
def sm(t,a,b):
 u=max(0,min(1,(t-a)/(b-a)));return u*u*(3-2*u)
def detail(t):
 t=t%D
 if t>30.45:return 1-sm(t,30.45,31.98)
 return min(1,max(0,(t-5.75)/22.5))
def angle(k,t):return T*((t/period)%1)+films[k][4]
def projection(k,t,flip=1):
 a=flip*angle(k,t);b=flip*films[k][3]
 Y=[[cos(a),0,sin(a)],[0,1,0],[-sin(a),0,cos(a)]]
 X=[[1,0,0],[0,cos(b),-sin(b)],[0,sin(b),cos(b)]]
 return np.asarray(X)@np.asarray(Y)@np.diag([1,1,flip])
def L(a,b,n):return np.linspace(a,b,n)
def XYZ(x,y,z):return np.stack(np.broadcast_arrays(x,y,z),axis=-1)
def curve(p,n=50,close=False):
 a=np.array(p,float)
 if close:a=np.vstack((a,a[:1]))
 u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(a,axis=0),axis=1)**.7)]
 return CubicSpline(u,a,axis=0,bc_type='periodic' if close else 'natural')(L(0,u[-1],n))
def spline(a):
 a=np.array(a,float);return PchipInterpolator(a[:,0],a[:,1:],axis=0)
def ring(o,u,v,n=72,start=0,end=T):
 t=L(start,end,n+1)[:,None];return np.array(o)+np.cos(t)*u+np.sin(t)*v
def mirror(a):return np.array(a)*[-1,1,1]
def bell(x):return np.exp(-x*x)
def norm(a):return a/np.maximum(1e-10,np.linalg.norm(a,axis=-1,keepdims=True))
class Drawing:
 def __init__(self):self.lines=[];self.pieces=[];self.stroke=0;self.groups={};self.begin=0
 def solid(self,a,both=False):
  p=np.asarray(a).reshape(-1,3);p=p[ConvexHull(p).vertices];self.pieces.append(p)
  if both:self.pieces.append(mirror(p))
 def group(self,key):
  self.groups[key]=[self.begin,len(self.pieces)];self.begin=len(self.pieces)
 def line(self,p,start=-1,span=.12,r=1.45,val=.85,accent=0,sym=False,tip=0):
  # A continuous reveal follows the actual arclength of each stroke.
  p=np.array(p,float);dl=np.linalg.norm(np.diff(p,axis=0),axis=1);d=(np.cumsum(dl)-.5*dl)/max(1.e-10,dl.sum())
  width=r*(1-tip*(2*d-1)**4)
  when=start+span*.69*d
  for v in ([p,mirror(p)] if sym else [p]):
   self.lines.append(np.column_stack([v[:-1],v[1:],width,np.full_like(d,accent),np.full_like(d,val),when,np.full_like(d,span*.31)]))
   self.stroke+=1
 def arc(self,p,*a,n=48,closed=False,**kw):self.line(curve(p,n,closed),*a,**kw)
 def bake(self):
  self.seg=np.vstack(self.lines);self.surf=np.vstack(self.pieces)
  self.split=np.cumsum([len(p) for p in self.pieces])[:-1]
  assert np.isfinite(self.seg).all()
  for i in range(2):
   assert np.max(self.seg[:,9]+self.seg[:,10])<=1.000001
  return self
@lru_cache(None)
def get(k):
 import models
 d=Drawing()
 (models.kitten if k==10 else models.coupe)(d)
 return d.bake()
@lru_cache(985)
def outline_at(k,index):
 m=get(k);R=projection(k,index/60)
 return silhouette(m,R)
def silhouette(m,R):
 # Union of the projected solid patches gives a smooth outer contour. No internal triangulation edges.
 S=3;C=439
 a=(m.surf@R[:2].T+C)*S
 assert a.min()>1 and a.max()<S*C*2-1
 a=np.ascontiguousarray(a.astype('f'))
 paths3=np.split(a,m.split);out=[]
 mask=np.zeros((2*S*C,2*S*C),np.uint8)
 for key,(first,last) in m.groups.items():
  if key!="body":mask.fill(0)
  for p in paths3[first:last]:
   cv2.fillConvexPoly(mask,np.rint(cv2.convexHull(p)).astype('i'),255)
  paths=cv2.findContours(mask,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0]
  for v in paths:
   if cv2.contourArea(v)<26*S*S:continue
   q=v[:,0]/S-C
   q=gaussian_filter1d(q, S*dict(head=4.35,body=4.35,tail=2.85,car=5.15).get(key,4.6),axis=0,mode='wrap')[::6]
   if len(q)<3:continue
   xy=np.column_stack((q,np.zeros(len(q))))
   f=np.column_stack((xy,np.roll(xy,-1,axis=0),np.tile([2.45,0,1.],(len(q),1))))
   if key.startswith("paw"):
    f[:,8]*=.88*np.clip((q[:,1]-145)/52,0,1)
    f[:,6]=1.85
   if key=="body":
    f[:,8]*=np.clip((q[:,1]+121)/27,0,1)
   if key=="tail":f[:,6]=2.04
   out.append(f)
 return np.vstack(out)
def position(k,t,flip=1,force=None):
 m=get(k);R=projection(k,t,flip)
 a=m.seg;d=detail(t) if force is None else force
 mask=a[:,9]<d
 q=a[mask];f=q[:,:9].copy()
 phase=np.clip((d-q[:,9])/q[:,10],0,1)
 f[:,8]*=phase**2*(3-2*phase)
 for j in [0,3]:f[:,j:j+3]=f[:,j:j+3]@R.T
 i=round(t*60)
 edge=outline_at(k,i%480) if abs(60*t-i)<1.e-6 and flip==1 else silhouette(m,R)
 out=np.vstack((f,edge))
 for j in [0,3]:out[:,j:j+3]+=[540,931,0]
 return out
def description(k):
 m=get(k)
 print(k,len(m.seg),m.stroke,'strokes',len(m.surf),'hull points',flush=True)
 for d in [0,.25,.5,.75,1]:
  a=m.seg;q=np.clip((d-a[:,9])/a[:,10],0,1);print(d,round(sum(q*q*(3-2*q)*np.linalg.norm(a[:,:3]-a[:,3:6],axis=1))),flush=True)
if __name__=='__main__':
 import sys
 for k in map(int,sys.argv[1:]):description(k)

