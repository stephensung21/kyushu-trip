import json, math, time, urllib.request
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
fuk=(33.5897,130.4207); umi=(33.6586,130.3639); mei=(33.5855,130.3265); ito=(33.6445,130.1856)
bep=(33.3155,131.4800); yuf=(33.2660,131.3590); cho=(33.1250,131.2450); kur=(33.0790,131.1400)
dai=(32.9930,131.0525); kus=(32.8855,131.0610); cra=(32.8838,131.0955); tak=(32.7070,131.3080)
kum=(32.8060,130.7060); port=(32.7646,130.5640); shi=(32.7867,130.3735); unz=(32.7430,130.2630)
oba=(32.7275,130.2075); nag=(32.7503,129.8777)
# index = position in LEGS array of the page
LEGS={0:[fuk,umi],2:[fuk,mei],4:[fuk,ito],5:[fuk,bep],6:[bep,yuf],7:[yuf,cho,kur],8:[kur,dai,kus,cra,tak],
      9:[tak,kum,port],11:[shi,unz],12:[unz,oba,nag],13:[nag,fuk]}
out={}
for i,pts in LEGS.items():
    co=';'.join(f'{lo},{la}' for la,lo in pts)
    url=f'https://router.project-osrm.org/route/v1/driving/{co}?overview=full&geometries=geojson'
    req=urllib.request.Request(url,headers={'User-Agent':'trip-map-builder/1.0'})
    for t in range(3):
        try: d=json.load(urllib.request.urlopen(req,timeout=60));break
        except Exception as e: print('retry',i,e);time.sleep(3)
    r=d['routes'][0]; g=r['geometry']['coordinates']
    xy=[((lo-L0)*K*C,(T0-la)*K) for lo,la in g]
    s=dp(xy,0.12)
    out[i]=[[round(x,1),round(y,1)] for x,y in s]
    print(i,len(g),'->',len(s),round(r['distance']/1000),'km',round(r['duration']/60),'min')
    time.sleep(1.2)
json.dump(out,open('routes.json','w'),separators=(',',':'))
print(len(json.dumps(out,separators=(',',':'))))
