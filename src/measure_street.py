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
def building_mask():
    """Where the house and market stand in street.py (outline included). A canopy that the reference
    stops at a building is carried on behind it, so the building overlaps the tree instead of the
    leaves wrapping around the building's edge."""
    b=np.zeros((H,W),np.uint8)
    cv2.fillPoly(b,[np.array([(194,360),(404,203),(614,360)])],255)        # roof
    cv2.rectangle(b,(210,354),(599,556),255,-1)                             # house body
    cv2.rectangle(b,(500,212),(548,322),255,-1)                             # chimney
    cv2.rectangle(b,(1466,304),(2020,326),255,-1)                           # market cornice
    cv2.rectangle(b,(1478,316),(2008,556),255,-1)                           # market body
    return b
BUILD=building_mask()
WALLS=np.zeros((H,W),np.uint8)
cv2.rectangle(WALLS,(210,354),(599,556),255,-1); cv2.rectangle(WALLS,(1478,316),(2008,556),255,-1)
ZONE=cv2.dilate(WALLS,np.ones((1,41),np.uint8))   # just beside a wall, below the eaves/cornice
def mirror(m,axis):
    out=np.zeros_like(m); xs=np.arange(W); src=np.round(2*axis-xs).astype(int); ok=(src>=0)&(src<W)
    out[:,xs[ok]]=m[:,src[ok]]; return out
def _circ(seg):
    x,y=seg[:,0],seg[:,1]; A=np.c_[2*x,2*y,np.ones(len(x))]; sol=np.linalg.lstsq(A,x*x+y*y,rcond=None)[0]
    cx,cy=sol[0],sol[1]; r=float(np.sqrt(max(sol[2]+cx*cx+cy*cy,0)))
    return cx,cy,r,float(np.sqrt(np.mean((np.hypot(x-cx,y-cy)-r)**2)))
def fit_circles(mask, sigma=3.0, max_r=150, tol=1.6, margin=4, fill=None, up_only=False):
    """Rebuild a bumpy outline from true circles only (like the bushes): walk the smoothed outline,
    split it where it turns inward (the valleys between bumps), fit a least-squares circle to each
    outward bump (splitting it again if one circle does not fit within tol px). Stretches that no
    circle fits are skipped when they sit behind a building. Then fill the inside with extra circles
    kept `margin` px clear of the outline, so the union is the shape and the rim is never covered."""
    cs,_=cv2.findContours(mask,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
    c=max(cs,key=cv2.contourArea); p=c[:,0,:].astype(float)
    k=int(sigma*3); w=np.exp(-0.5*(np.arange(-k,k+1)/sigma)**2); w/=w.sum()
    p=np.stack([np.convolve(np.r_[p[-k:,i],p[:,i],p[:k,i]],w,'valid') for i in (0,1)],1)
    n=len(p); h=5
    v1=p-np.roll(p,h,0); v2=np.roll(p,-h,0)-p
    turn=np.arctan2(v1[:,0]*v2[:,1]-v1[:,1]*v2[:,0],(v1*v2).sum(1)); sgn=np.sign(turn.mean())
    convex=(turn*sgn)>0.02
    st=int(np.argmin(turn*sgn)); p=np.roll(p,-st,0); convex=np.roll(convex,-st)
    runs=[]; i=0
    while i<n:
        if convex[i]:
            j=i
            while j<n and convex[j]: j+=1
            runs.append((i,j)); i=j
        else: i+=1
    hid=cv2.dilate(BUILD,np.ones((9,9),np.uint8))
    circles=[]; miss=[]
    def fit(seg):
        if len(seg)<7: miss.append(seg); return
        cx,cy,r,e=_circ(seg)
        if (r>max_r or r<6 or e>tol) and len(seg)>=14:
            m=len(seg)//2; fit(seg[:m+2]); fit(seg[m-2:]); return
        if r>max_r or r<6: miss.append(seg); return
        circles.append([round(cx,1),round(cy,1),round(r,1)])
    for a_,b_ in runs:
        seg=p[a_:b_]
        if len(seg)>3 and np.mean([hid[int(y),int(x)]>0 for x,y in seg])>.5: continue   # along a building edge: hidden
        if up_only and len(seg)>3:   # dark half: only its top edge is drawn; the rest is clipped by the canopy
            nrm=np.gradient(seg,axis=0); 
            if np.mean(nrm[:,0]*sgn)>0 and False: pass
            ctr=seg.mean(0); cx_,cy_,r_,e_=_circ(seg)
            if cy_<ctr[1]: continue   # circle centre above the arc = a bottom edge
        fit(seg)
    if fill is not None: mask=fill
    # interior: greedy circles at the deepest uncovered points, clear of the outline
    dist=cv2.distanceTransform((mask>0).astype(np.uint8),cv2.DIST_L2,5)
    cov=np.zeros_like(mask)
    for x,y,r in circles: cv2.circle(cov,(int(round(x)),int(round(y))),max(int(r-2),1),255,-1)
    want=(dist>margin+1)&(cov==0); inner=[]
    for _ in range(200):
        d=np.where(want,dist,0); idx=np.unravel_index(np.argmax(d),d.shape)
        if d[idx]<margin+2: break
        y,x=idx; r=float(dist[y,x]-margin)
        inner.append([int(x),int(y),round(r,1)]); cv2.circle(cov,(int(x),int(y)),int(r),255,-1); want&=(cov==0)
    vis=[sg for sg in miss if len(sg)>3 and np.mean([hid[int(y),int(x)]>0 for x,y in sg])<.7 and len(sg)>=7]
    return {'c':circles,'in':inner,'gaps':[[round(float(sg[0][0])),round(float(sg[0][1])),len(sg)] for sg in vis]}
def shaded(seed,bbox,dark_lum,grow=3,wall=None,behind=None,side=1):
    seeds=seed if isinstance(seed[0],tuple) else [seed]
    reg=np.zeros((H,W),np.uint8)
    for sd in seeds: reg|=region(sd,bbox,navy if wall is None else wall)
    if len(seeds)>1: reg=cv2.morphologyEx(reg,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(11,11)))
    dark=((lum<dark_lum)&(reg>0)).astype(np.uint8)*255
    vis=None
    if behind is not None:
        # continue the canopy behind the building with the mirror image of its free side
        reg=cv2.morphologyEx(reg,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(13,13)))  # drop slivers along roof/cornice
        reg=cv2.dilate(reg,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*grow+1,2*grow+1))); grow=0
        vis=reg.copy(); vdark=dark.copy()
        hid=cv2.erode(BUILD,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5)))  # under the building only
        # fill behind the building: mirror of the free side, the canopy's convex hull, and the canopy
        # carried sideways into the building (so its lower edge runs on behind the wall)
        hull=np.zeros_like(reg); cs,_=cv2.findContours(reg,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
        cv2.fillPoly(hull,[cv2.convexHull(max(cs,key=cv2.contourArea))],255)
        smear=reg.copy()
        for k in range(2,90,2): smear|=np.roll(reg,k*side,axis=1)
        add=(mirror(reg,behind)|hull|smear)&hid&~reg
        closed=cv2.morphologyEx(reg|add,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15)))
        # nothing new may show outside the building: keep the extension a few px inside its outline,
        # touching the building edge only where the visible canopy actually meets it
        inside=cv2.erode(BUILD,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)))
        near=cv2.dilate(BUILD,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)))&cv2.dilate(reg,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15)))
        reg=closed&(reg|inside|near|(smear&ZONE))   # beside a wall the lower edge runs straight on into it
        dsm=dark.copy()
        for k in range(2,90,2): dsm|=np.roll(dark,k*side,axis=1)
        dark=dark|((mirror(dark,behind)|dsm)&(cv2.dilate(BUILD,np.ones((9,9),np.uint8))|ZONE)&reg)
    outer=smooth_path(reg,grow=grow,sigma=2.5,step=6)[:1]
    dark=cv2.morphologyEx(dark,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)))
    inner=smooth_path(dark,grow=0,sigma=5,step=10)[:4]
    out={'outer':outer,'dark':inner}
    if behind is not None:   # trees: also as true circles
        out['lobes']=fit_circles(vis,fill=reg)
        dk=cv2.morphologyEx(dark,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15)))
        out['dlobes']=fit_circles(dk,sigma=4,tol=2.0,max_r=90,up_only=True)
        # body under the dark bumps: the dark area with its top edge pulled 10px down (so the circles
        # make the visible top edge) and filled straight down past the canopy (the canopy clips it)
        body=(dk>0)&(np.roll(dk,10,axis=0)>0)
        body=np.maximum.accumulate(body,axis=0).astype(np.uint8)*255; body[600:]=0
        out['dlobes']['body']=smooth_path(body,sigma=4,step=10)[:1]
    return out
S={}
S['treeL']=shaded((150,230),(0,150,300,410),192,behind=146)
S['treeM']=shaded((1370,200),(1200,120,1540,370),192,behind=1395)
S['treeR']=shaded((2030,250),(1900,160,2138,400),192,behind=2042,side=-1)
for name,seed,bbox in (('bushL1',((70,525),(140,495)),(0,440,230,560)),('bushL2',(180,538),(100,480,260,560)),
                       ('bushH1',(560,530),(500,470,680,560)),('bushH2',((640,485),(690,525)),(580,410,730,560)),
                       ('bushM',(1420,520),(1350,460,1490,560)),('bushR',(2060,525),(1990,460,2138,560)),
                       ('plantL',(1600,515),(1530,480,1680,535)),('plantR',(1890,515),(1820,480,1975,535)),
                       ('pot',(335,505),(300,470,370,530))):
    S[name]=shaded(seed,bbox,168 if name.startswith('bush') else 175,wall=(lum<115)|(lum>213))
# clouds: outline is light blue, not navy
cl=(im[:,:,2]-im[:,:,0]>60)&(lum<235)
for name,seed,bbox in (('cloud1',(714,140),(580,55,860,175)),('cloud2',(1818,128),(1680,45,1960,165))):
    rg=region(seed,bbox,cl)
    S[name]={'outer':smooth_path(rg,grow=3,sigma=3,step=8)[:1],'dark':[]}
    # true-geometry version (Dec 11): top bumps and rounded ends as circles, a flat base line
    g=cv2.dilate(rg,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7)))
    ys,xs=np.nonzero(g); yb=int(ys.max()); row=xs[ys>=yb-4]
    lb=fit_circles(g,sigma=3,max_r=90,tol=1.2,margin=5)
    lb['base']=[int(row.min()),yb]+[int(row.max())]
    S[name]['lobes']=lb
json.dump(S,open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'shapes.json'),'w'))
for k,v in S.items(): print(k,len(v['outer']),len(v['dark']),[len(x) for x in v['outer']])
