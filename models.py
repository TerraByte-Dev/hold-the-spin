"""Smooth custom cage curves. Model-space strokes have their own draw order in normalized challenge time."""
from shapes import *
def kitten(d):
 # A single silhouette made of overlapping volumes. The ruff and the paws meet the body without seams.
 def loft(keys,both=False,n=30):
  P=spline(keys)
  def f(a,y):
   x,z,w,r=np.moveaxis(P(y),-1,0)
   return XYZ(x+w*np.sin(a),y,z+r*np.cos(a))
  y=L(keys[0][0],keys[-1][0],n)
  grid=f(L(0,T,53)[None,:],y[:,None])
  for j in range(0,n-1,4):d.solid(grid[j:j+5],both)
  return f
 def lane(f,theta,start,stop,at,dur,g=.45,r=1.22,sym=True):
  d.line(f(theta,L(start,stop,44)),at,dur,r,g,sym=sym,tip=.28)
 def hoop(f,y,at,dur,g=.44,r=1.22):
  d.line(f(L(0,T,110),y),at,dur,r,g)
 # Cheeks, chin and a subtle forward muzzle all belong to one surface.
 head=spline([[-269,1,55,57],[-266,52,8,97],[-247,93,-34,137],[-223,124,-61,159],[-180,149,-83,184],[-140,158,-82,203],[-117,152,-70,209],[-96,132,-54,210],[-67,81,-12,194],[-54,47,43,161],[-49,2,100,108]])
 def skull(a,y):
  w,b,f=np.moveaxis(head(y),-1,0);c=np.cos(a);x=w*np.sin(a)
  z=(b+f)*.5+c*(f-b)*.5+np.maximum(0,c)**2*(bell(x/74)*bell((y+101)/37)*24+48*(1-c))
  return XYZ(x,y,z)
 def face(x,y):
  return skull(np.arcsin(np.clip(x/head(y)[...,0],-.998,.998)),y)
 def mark(pts,at,dur,r,g,acc=0,both=True,loop=False,tip=0):
  x,y=curve(pts,42,loop).T;d.line(face(x,y),at,dur,r,g,acc,both,tip)
 d.solid(skull(L(0,T,73)[None,:],L(-269,-49,43)[:,None]))
 # Curved ear cones sit in the forehead. The interior lines are kept clear of the crown.
 def ear(a,v):
  s=(1-v)**.91
  return XYZ(99+59*v+57*s*np.cos(a),-185-186*v-30*np.cos(a)*s-14*np.sin(a)*s,51+13*v+48*s*np.sin(a))
 d.solid(ear(L(0,T,49)[None,:],L(0,.999,25)[:,None]),True)
 d.group("head")
 d.arc([(76,-244,92),(104,-274,86),(144,-338,72),(146,-253,85),(139,-208,108)],.051,.128,1.91,.87,sym=True,tip=.45)
 for j in range(4):
  d.arc([(101+j*9,-249+j*8,104),(131+j*3,-292+j*6,89),(142,-321+j*7,79)],.544+.036*j,.14,1.21,.57,sym=True,tip=.85)
 # A high swept eye, with one iris, pupil and a separate brow.
 mark([(24,-141),(50,-162),(82,-168),(117,-172)],-.8,.1,2.75,1,tip=.5)
 mark([(24,-141),(58,-127),(91,-137),(117,-172)],.17,.12,2.13,.99,tip=.38)
 mark([(50,-161),(51,-139),(66,-129),(83,-137),(88,-168)],.245,.122,2.26,1,1)
 mark([(68,-164),(63,-147),(67,-132),(73,-148)],.274,.15,1.89,1,1,loop=True)
 mark([(28,-163),(47,-179),(84,-184),(122,-194)],.49,.116,1.39,.87,1,tip=.72)
 mark([(20,-166),(28,-180),(45,-193)],.687,.122,1.4,.81,tip=.8)
 mark([(-16,-112),(0,-115),(16,-112),(0,-101)],-.2,.09,2,1,0,False,True)
 mark([(0,-101),(0,-94),(13,-90),(25,-94)],-.2,.09,1.85,.94,tip=.26)
 for j in range(3):
  p=face(48+4*j,-106+9*j)
  d.arc([p,(100,-121+15*j,214),(174,-128+21*j,214),(244-7*j,-113+29*j,186)],.081+.024*j,.144,1.52,.89,sym=True,tip=.72)
 # Cheek filigree and an eight-point star in the brow.
 for j in range(3):
  mark([(97,-119+j*7),(118-j*4,-124+j*8),(139-j*5,-143+j*9)],.42+j*.071,.16,1.52,.73,tip=.85)
 def jewel(x,y,z,r,at,g=1):
  a=L(0,T,73)
  d.line(XYZ(x+.73*r*np.cos(a)**3,y+r*np.sin(a)**3,z+0*a),at,.115,1.70,g,1)
 jewel(0,-210,175,16,.419)
 for j in [0,1]:
  mark([(5,-239-j*6),(22,-218-j*6),(56+j*8,-201-j*6)],.62+.041*j,.11,1.24,.8,tip=.88)
 for j,v in enumerate([1.07,1.39,1.75,2.11,2.47,2.82,pi]):
  lane(skull,v,-268,-72,.583+.033*j,.182,.32,1.03,j!=6)
 for i,y in enumerate([-242,-211,-180,-148,-117,-90,-70]):
  a=1.12 if -210<y<-90 else .14
  d.line(skull(L(a,T-a,104),y),.54+.048*i,.154,1,.32,tip=.65)
 body=loft([[-136,0,46,65,69],[-86,0,44,86,88],[-51,0,33,87,87],[2,0,13,90,103],[68,0,9,103,124],[124,0,-5,110,131],[197,0,-29,153,155],[261,0,-40,164,160],[317,0,-40,153,147],[341,0,-42,102,89]])
 rump=loft([[121,106,-58,2,3],[137,112,-52,36,55],[197,119,-41,65,92],[253,124,-31,71,114],[301,121,-33,65,103],[333,114,-21,46,80],[340,112,-18,27,40]],True)
 d.group("body")
 for sign in [1,-1]:
  leg=loft([[91,sign*68,91,10,11],[109,sign*66,91,31,34],[149,sign*60,100,42,46],[199,sign*54,110,41,42],[254,sign*51,123,37,39],[288,sign*50,140,36,42],[317,sign*53,154,48,68],[338,sign*53,155,48,68],[352,sign*53,155,41,58],[356,sign*53,155,27,44]])
  d.group('paw'+str(sign))
  d.line(leg(L(-1.1,1.1,37),304),.345,.118,1.22,.65,tip=.61)
 d.arc([(97,211,121),(112,165,95),(143,159,58),(173,193,34),(176,259,31),(146,315,48),(91,329,93)],.174,.19,1.49,.82,sym=True,tip=.56)
 for j in (37,65):
  d.arc([(j,325,224),(j,336,227),(j,349,218)],.45,.119,1.69,.85,sym=True,tip=.62)
 # Articulated collar. The pendant is a crescent formed by two circular arcs.
 for j in [0,1,2]:
  d.line(ring([0,-15+j*11,19],[94+j*2,0,0],[0,0,108+j*3],120),.207+j*.033,.165,1.62,.9 if j!=1 else .52,1)
 a=L(-1.367,1.367,73)
 d.line(XYZ(92*np.sin(a),22+52*np.cos(a),37+99*np.cos(a)),.352,.206,1.73,.96,1)
 for j in range(8):
  t=(j+.5)*.168
  d.line([(98*sin(t),8,19+114*cos(t)),(92*sin(t),22+52*cos(t),37+99*cos(t))],.376+.022*j,.14,1.19,.79,1,sym=True,tip=.4)
 for j in [0,1]:
  a=L(.53,pi-.53,61)
  d.line(XYZ(24*np.cos(a),93+24*np.sin(a)-(8 if j else 0)*(np.sin(a)-sin(.53))/(1-sin(.53)),143),.459+j*.06,.136,1.69,.94,1)
 jewel(0,88,143,10,.516)
 for j,y in enumerate([44,77,114,158,195,235,275,309]):
  d.line(body(L(1.19,T-1.19,85),y),.56+j*.038,.156,1.05,.29,tip=.4)
 for j,t in enumerate([1.25,1.70,2.18,2.68,pi]):
  lane(body,t,5,329,.655+.035*j,.161,.35,1.07,j!=4)
 for j in range(4):
  d.arc([(113-j*4,172+j*32,76),(156-j*5,188+j*31,54),(176-j*3,220+j*27,-8),(142,222+j*27,-104)],.62+.045*j,.137,1.19,.55,sym=True,tip=.77)
  d.arc([(29,162+j*32,123),(56,164+j*32,146+j*5),(87,157+j*32,129)],.635+.053*j,.143,1.04,.51,sym=True,tip=.63)
 d.arc([(81,105,103),(52,139,116),(0,150,134)],.554,.125,1.54,.87,sym=True,tip=.4)
 # Tail as a bent 3D tube. Its two edges come from tangent contours, with a rounded tip.
 tail=curve([(109,298,-115),(171,302,-151),(233,264,-160),(272,169,-148),(253,44,-105),(264,-28,-78),(307,-54,-70),(350,-27,-68),(348,14,-68),(317,27,-69)],132)
 v=norm(np.gradient(tail,axis=0));u=norm(np.cross(v,[0,0,1]));w=norm(np.cross(u,v))
 p=L(0,T,37);r=L(26,19,len(tail));r[:9]*=np.sqrt(1-L(.99999,0,9)**2);r[-11:]=r[-11]*np.sqrt(1-L(0,.99999,11)**2)
 grid=tail[:,None,:]+r[:,None,None]*(u[:,None,:]*np.sin(p)[None,:,None]+w[:,None,:]*np.cos(p)[None,:,None])
 for i in range(0,len(tail)-1,4):d.solid(grid[i:i+5])
 d.group("tail")
 for j in [0,9,18,27]:
  d.line(grid[:,j],.5+j*.009,.21,1.12,.53,tip=.27)
 for j,i in enumerate(range(17,124,9)):
  d.line(grid[i],.32+.042*j,.15,1.24,.76 if j%3==0 else .45,1 if j%3==0 else 0)





def coupe(d):
 # A wedge-shaped coachwork, a louvred glass roof and four radial turbines.
 P=spline([[-374,133,-67,-61,-23,64,.84],[-365,166,-71,-62,-29,77,.83],
 [-318,178,-76,-68,-39,88,.82],[-248,186,-84,-81,-43,90,.82],
 [-188,181,-106,-102,-39,92,.74],[-136,171,-132,-124,-32,93,.72],
 [-92,163,-140,-134,-27,93,.735],[-36,159,-139,-132,-21,93,.76],
 [0,158,-128,-121,-18,92,.77],[72,159,-76,-70,-20,92,.804],[118,166,-44,-41,-27,90,.823],
 [170,179,-26,-29,-35,88,.81],[231,180,-16,-23,-32,85,.816],[278,174,-4,-9,-15,84,.836],
 [318,165,9,9,6,82,.844],[359,150,25,25,28,79,.85],[372,132,34,34,36,74,.86],[375,103,37,37,38,71,.865]])
 def top(u,z):
  w,h,b,c,l,p=np.moveaxis(P(z),-1,0);q=np.abs(u)
  a=np.minimum(1,q/p);v=np.maximum(0,(q-p)/(1-p))
  return XYZ(w*u,h+(b-h)*a**3+(c-b)*v*(1.08-.08*v),z)
 def side(y,z,delta=0):
  w,h,b,c,l,p=np.moveaxis(P(z),-1,0)
  return XYZ(w-10*np.maximum(0,(y-c)/(l-c))**1.26+delta,y,z)
 def contour(x,z,at,span,r,g,accent=0,both=True):
  d.line(top(x,z),at,span,r,g,accent,sym=both,tip=.12)
 def rib(z,at,span,r,g,w=1,acc=0):
  contour(L(-w,w,49),z,at,span,r,g,acc,False)
 def trim(pts,t=-1,r=1.9,g=.91,ac=0,both=True,soft=False):
  v=curve(pts,44) if soft else np.asarray(pts)
  d.line(v,t,.14,r,g,ac,both,tip=.13)
 z=L(-374,375,134)
 roof=top(L(-1,1,43)[None,:],z[:,None]);floor=side(P(z)[:,4],z)
 hull=np.concatenate([roof,floor[:,None,:],mirror(floor)[:,None,:]],axis=1)
 for j in range(0,len(hull)-1,3):d.solid(hull[j:j+4])
 for zc in [-226,220]:
  d.solid([ring([x,62,zc],[0,76,0],[0,0,76],96) for x in [135,177]],True)
 d.group("car")
 for zc in [-226,220]:
  def ring_at(x,r,at,span,weight,light,accent=0):
   d.line(ring([x,62,zc],[0,r,0],[0,0,r],112),at,span,weight,light,accent,True)
  ring_at(178,75,-1,.08,2.20,1)
  ring_at(178,57,.053,.177,1.9,.99)
  ring_at(178,51,.266,.143,1.29,.89,1)
  ring_at(179,14,.225,.123,1.96,.97)
  ring_at(179,8,.302,.114,1.52,.99,1)
  ring_at(135,74,.653,.149,1.08,.47)
  a=L(-.344,pi+.344,88)
  d.line(side(62-82*np.sin(a),zc+82*np.cos(a)),.012,.14,1.63,.84,sym=True)
  for j in range(9):
   def polar(t,r):
    a=T*j/9+t+.16
    return (179,62+r*cos(a),zc+r*sin(a))
   d.arc([polar(-.16,14),polar(.014,33),polar(.24,50)],.281+j*.009,.15,1.42,.95,sym=True,n=20)
   d.arc([polar(.06,14),polar(.18,33),polar(.276,50)],.556+j*.012,.134,1.13,.52,sym=True,n=20)
  for j in range(16):
   a=j*T/16
   trim([(137,62+74*cos(a),zc+74*sin(a)),(178,62+75*cos(a),zc+75*sin(a))],.741+.005*j,1,.33)
 z=L(-260,134,108)
 contour(P(z)[:,5],z,-1,.14,2.08,1)
 for z in [-251,125]:
  rib(z,-1,.11,1.71,.91,P(z)[5])
 contour(1,L(-374,375,149),-1,.13,1.87,.94)
 rib(-374,-1,.1,1.89,.95);rib(375,-1,.1,1.74,.94)
 for z in [-128,-12]:rib(z,.102,.137,1.49,.85,P(z)[5])
 # Belt crease, front splitter and side glazing.
 z=L(-364,354,122)
 d.line(side(np.maximum(P(z)[:,3]+4,12+z*.057),z),.113,.18,1.63,.94,sym=True)
 for lo,hi in [(-370,-305),(-146,139),(298,370)]:
  z=L(lo,hi,42)
  d.line(side(P(z)[:,4]-6,z),.152,.148,1.84,.95,sym=True)
 z=L(-186,104,66);frac=P(z)[:,5]
 contour(frac+(1-frac)*.86,z,.124,.165,1.64,.86)
 for a,b,t in [(-149,-188,.226),(-129,-163,.589),(-20,48,.48),(-2,99,.246)]:
  f=L(0,1,27);z=a+(b-a)*f
  contour(P(z)[:,5]+(1-P(z)[:,5])*f*.86,z,t,.125,1.40,.78)
 # Clear illuminated blades. Distinct blades and a rolled surround at each end.
 trim([(63,14,337),(125,13,334),(153,8,320)],.134,2.61,1,1)
 trim([(62,16,336),(70,0,280),(145,-6,280),(153,8,320)],.283,1.66,.96)
 trim([(0,49,375),(91,48,374),(146,41,356),(159,34,334)],.153,1.68,.96)
 trim([(0,73,377),(117,72,375),(155,70,352),(164,68,314)],.219,2.03,.97)
 trim([(13,52,376),(84,52,374),(69,68,375),(13,68,376),(13,52,376)],.478,1.65,.89)
 for j in range(4):
  trim([(99,51+4*j,372),(142,47+4*j,356)],.554+j*.028,1.19,.79)
 trim([(9,-20,-375),(114,-20,-375),(158,-21,-361)],.108,2.36,1,1)
 trim([(32,-5,-375),(117,-5,-375),(153,-7,-363)],.32,1.70,.96,1)
 trim([(0,20,-375),(115,20,-375),(161,16,-362)],.285,1.46,.88)
 trim([(0,57,-375),(130,57,-374),(157,62,-365)],.239,1.65,.89)
 for x in (105,132):d.line(ring([x,46,-373],[10,0,0],[0,8,0],44),.702,.138,1.69,.89,sym=True)
 # Hood ridges and the doors.
 for x,start,end,t in [(.79,126,289,.231),(.53,144,317,.382),(.94,128,317,.525),(.85,-356,-231,.332)]:
  contour(x,L(start,end,68),t,.18,1.55,.8)
 z,y=np.array([[-120,-29],[-112,29],[-85,67],[85,71],[116,49],[103,-19]]).T
 d.line(side(y,z),.281,.165,1.66,.88,sym=True)
 for i in range(5):
  z=L(-148+i*3,-25+i*24,49)
  d.line(side(8+i*10+z*.043,z),.372+i*.029,.165,1.59,.84,sym=True,tip=.15)
 z=L(-77,-46,8)
 d.line(side(-9+z*0,z,1),.408,.117,2.23,.99,sym=True)
 trim([(154,-24,74),(177,-50,66),(207,-52,55),(205,-44,53),(176,-43,65)],.385,1.81,.98)
 for j in range(7):rib(-167-17*j,.341+.027*j,.152,1.75,.88,.689)
 for j in range(3):rib(-315-15*j,.571+.036*j,.121,1.49,.77,.585)
 # Very fine section lines build late. Avoid burying the readable silhouette.
 for j,v in enumerate([.008,.25,.50,.675,.89]):
  contour(v,L(-348,357,125),.569+.043*j,.172,1.11,.35,both=j>0)
 for j,y in enumerate([-302,-244,-155,-95,-51,33,86,152,181,219,255,299,330]):
  rib(y,.57+.021*j,.148,1.05,.34)
 for j,z in enumerate([-304,-139,-71,3,71,129,311]):
  c,b=P(z)[3:5]
  d.line(side(L(c,b,32),z),.692+.022*j,.16,1.09,.36,sym=True)


