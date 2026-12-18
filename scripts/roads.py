import json, math, sys
src,dst,tol,dec=sys.argv[1],sys.argv[2],float(sys.argv[3]),int(sys.argv[4])
L0,T0,K=129.6,34.0,400; C=math.cos(math.radians(33.2))
def dp(pts,eps):
    if len(pts)<3: return pts
    keep=[False]*len(pts); keep[0]=keep[-1]=True; st=[(0,len(pts)-1)]
    while st:
        a,b=st.pop(); ax,ay=pts[a]; bx,by=pts[b]; dx,dy=bx-ax,by-ay; n=math.hypot(dx,dy)
        m,mi=0,-1
        for i in range(a+1,b):
            px,py=pts[i]; d=abs(dy*(px-ax)-dx*(py-ay))/n if n else math.hypot(px-ax,py-ay)
            if d>m: m,mi=d,i
        if m>eps: keep[mi]=True; st+=[(a,mi),(mi,b)]
    return [p for p,k in zip(pts,keep) if k]
CL={'motorway':'mw','trunk':'mw','motorway_link':'mw','trunk_link':'mw','primary':'pr','secondary':'se','tertiary':'te'}
g=json.load(open(src,encoding='utf8'))
paths={}; f=f'{{:.{dec}f}}'
for w in g['elements']:
    if 'geometry' not in w: continue
    c=CL.get(w['tags'].get('highway'),'st')
    pts=[((p['lon']-L0)*K*C,(T0-p['lat'])*K) for p in w['geometry'] if p]
    pts=dp(pts,tol)
    if len(pts)<2: continue
    s='M'+' '.join(f.format(x)+' '+f.format(y) for x,y in pts)
    paths.setdefault(c,[]).append(s)
res={c:''.join(v) for c,v in paths.items()}
json.dump(res,open(dst,'w'),separators=(',',':'))
print(dst,{c:len(v) for c,v in res.items()})
