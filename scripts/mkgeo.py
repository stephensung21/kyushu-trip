import json, math, sys
src, out, tol = sys.argv[1], sys.argv[2], float(sys.argv[3])
L0,T0,K=129.6,34.0,400; C=math.cos(math.radians(33.2))
BB=(129.3,31.9,132.3,34.35)
def dp(pts,eps):
    if len(pts)<3: return pts
    keep=[False]*len(pts); keep[0]=keep[-1]=True; st=[(0,len(pts)-1)]
    while st:
        a,b=st.pop(); ax,ay=pts[a]; bx,by=pts[b]; dx,dy=bx-ax,by-ay; n=math.hypot(dx,dy) or 1e-12
        m,mi=0,-1
        for i in range(a+1,b):
            px,py=pts[i]; d=abs(dy*(px-ax)-dx*(py-ay))/n if (dx or dy) else math.hypot(px-ax,py-ay)
            if d>m: m,mi=d,i
        if m>eps: keep[mi]=True; st+= [(a,mi),(mi,b)]
    return [p for p,k in zip(pts,keep) if k]
g=json.load(open(src,encoding='utf8'))
paths=[];cnt=0
for f in g['features']:
    geom=f['geometry']; polys=geom['coordinates'] if geom['type']=='MultiPolygon' else [geom['coordinates']]
    for poly in polys:
        ring=poly[0]
        xs=[p[0] for p in ring]; ys=[p[1] for p in ring]
        if max(xs)<BB[0] or min(xs)>BB[2] or max(ys)<BB[1] or min(ys)>BB[3]: continue
        # drop tiny islets
        w=(max(xs)-min(xs))*(max(ys)-min(ys))
        if w<4e-6: continue
        pts=[((x-L0)*K*C,(T0-y)*K) for x,y in ring]
        pts=dp(pts,tol)
        if len(pts)<4: continue
        cnt+=len(pts)
        d='M'+' '.join(f'{x:.1f},{y:.1f}'.replace('.0,',',').rstrip('0').rstrip('.') if False else f'{x:.1f} {y:.1f}' for x,y in pts)+'Z'
        paths.append(d)
s=''.join(paths)
open(out,'w').write(s)
print(cnt,len(s))
