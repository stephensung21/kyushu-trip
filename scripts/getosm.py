import json, sys, time, urllib.request, urllib.parse
out=sys.argv[1]; name=sys.argv[2]; bbox=sys.argv[3]; rx=sys.argv[4]
q=f'[out:json][timeout:300];way["highway"~"^({rx})$"]({bbox});out geom;'
req=urllib.request.Request('https://overpass-api.de/api/interpreter',data=urllib.parse.urlencode({'data':q}).encode(),headers={'User-Agent':'trip-map-builder/1.0'})
for i in range(3):
    try:
        d=urllib.request.urlopen(req,timeout=400).read();break
    except Exception as e:
        print('retry',e);time.sleep(20)
open(f'{out}/{name}.raw.json','wb').write(d); print(name,len(d))
