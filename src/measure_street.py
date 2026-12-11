"""Measure organic shapes (canopies, bushes, clouds, plant) from the reference and turn each into a
smooth closed Bezier path: flood-fill the region inside its outline, take the contour, smooth it,
resample evenly and join with Catmull-Rom curves. Output: shapes.json (clean path data only)."""
import json, numpy as np, cv2
im=cv2.imread(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'street-reference.png'))[:,:,::-1].astype(int)  # RGB
H,W,_=im.shape
lum=im.mean(axis=2)
navy=(lum<78)
def region(seed, bbox, wall):
    x0,y0,x1,y1=bbox
    w=cv2.dilate(wall[y0:y1,x0:x1].astype(np.uint8),np.ones((3,3),np.uint8))>0
    sub=(~w).astype(np.uint8)*255
    m=np.zeros((y1-y0+2,x1-x0+2),np.uint8)
    img=sub.copy()
    cv2.floodFill(img,m,(seed[0]-x0,seed[1]-y0),128)
    full=np.zeros((H,W),np.uint8); full[y0:y1,x0:x1]=(img==128).astype(np.uint8)*255
    return full
def smooth_path(mask, grow=0, sigma=4.0, step=9.0, close=True):
    if grow: mask=cv2.dilate(mask,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*grow+1,2*grow+1)))
    mask=cv2.morphologyEx(mask,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5)))
    cs,_=cv2.findContours(mask,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
    out=[]
    for c in sorted(cs,key=cv2.contourArea,reverse=True):
        if cv2.contourArea(c)<150: break
        p=c[:,0,:].astype(float); n=len(p)
        k=int(sigma*3); w=np.exp(-0.5*(np.arange(-k,k+1)/sigma)**2); w/=w.sum()
        ps=np.stack([np.convolve(np.r_[p[-k:,i],p[:,i],p[:k,i]],w,'valid') for i in (0,1)],1)
        d=np.r_[0,np.cumsum(np.hypot(*np.diff(np.r_[ps,ps[:1]],axis=0).T))]
        N=max(8,int(d[-1]/step)); t=np.linspace(0,d[-1],N,endpoint=False)
        q=np.stack([np.interp(t,d,np.r_[ps[:,i],ps[:1,i]]) for i in (0,1)],1)
        s=f'M{q[0,0]:.1f} {q[0,1]:.1f}'
        for i in range(N):
            p0,p1,p2,p3=q[i-1],q[i],q[(i+1)%N],q[(i+2)%N]
            c1=p1+(p2-p0)/6; c2=p2-(p3-p1)/6
            s+=f'C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]:.1f} {p2[1]:.1f}'
        out.append(s+'Z')
    return out
def shaded(seed,bbox,dark_lum,grow=3,wall=None):
    seeds=seed if isinstance(seed[0],tuple) else [seed]
    reg=np.zeros((H,W),np.uint8)
    for sd in seeds: reg|=region(sd,bbox,navy if wall is None else wall)
    if len(seeds)>1: reg=cv2.morphologyEx(reg,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(11,11)))
    outer=smooth_path(reg,grow=grow,sigma=2.5,step=6)[:1]
    dark=((lum<dark_lum)&(reg>0)).astype(np.uint8)*255
    dark=cv2.morphologyEx(dark,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)))
    inner=smooth_path(dark,grow=0,sigma=5,step=10)[:4]
    return {'outer':outer,'dark':inner}
S={}
S['treeL']=shaded((150,230),(0,150,300,410),192)
S['treeM']=shaded((1370,200),(1200,120,1540,370),192)
S['treeR']=shaded((2030,250),(1900,160,2138,400),192)
for name,seed,bbox in (('bushL1',((70,525),(140,495)),(0,440,230,560)),('bushL2',(180,538),(100,480,260,560)),
                       ('bushH1',(560,530),(500,470,680,560)),('bushH2',((640,485),(690,525)),(580,410,730,560)),
                       ('bushM',(1420,520),(1350,460,1490,560)),('bushR',(2060,525),(1990,460,2138,560)),
                       ('plantL',(1600,515),(1530,480,1680,535)),('plantR',(1890,515),(1820,480,1975,535)),
                       ('pot',(335,505),(300,470,370,530))):
    S[name]=shaded(seed,bbox,168 if name.startswith('bush') else 175,wall=(lum<115)|(lum>213))
# clouds: outline is light blue, not navy
cl=(im[:,:,2]-im[:,:,0]>60)&(lum<235)
for name,seed,bbox in (('cloud1',(714,140),(580,55,860,175)),('cloud2',(1818,128),(1680,45,1960,165))):
    S[name]={'outer':smooth_path(region(seed,bbox,cl),grow=3,sigma=3,step=8)[:1],'dark':[]}
json.dump(S,open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'shapes.json'),'w'))
for k,v in S.items(): print(k,len(v['outer']),len(v['dark']),[len(x) for x in v['outer']])
