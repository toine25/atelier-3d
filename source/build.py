import json,os,shutil,re
S=os.path.dirname(os.path.abspath(__file__))
src=open(f'{S}/src.html').read()
font=open(f'{S}/font.json').read().replace('<','\\u003c')
import base64
def ff(name,file,wdth=False): return "@font-face{font-family:'%s';font-style:normal;font-display:swap;font-weight:200 800;src:url(data:font/woff2;base64,%s) format('woff2')}" % (name, base64.b64encode(open(f'{S}/fonts/{file}','rb').read()).decode())
fonts=ff('Bricolage Grotesque','bricolage.woff2')+ff('Onest','onest.woff2')
page=src.replace('/*FONT*/',font).replace('/*FONTS_CSS*/',fonts)
open(os.environ.get('ARTIFACT',f'{S}/atelier3d.html'),'w').write(page)          # artefact (CDN)
# PWA
P=os.path.abspath(os.environ.get('OUT',f'{S}/pwa')); shutil.rmtree(P+'/lib',ignore_errors=True); shutil.rmtree(P+'/icons',ignore_errors=True); os.makedirs(P+'/lib')
nm=f'{S}/node_modules' if os.path.isdir(f'{S}/node_modules') else f'{S}/vend/node_modules'
libs={'three.module.js':'three/build/three.module.js','three-mesh-bvh.js':'three-mesh-bvh/build/index.module.js','three-bvh-csg.js':'three-bvh-csg/build/index.module.js'}
for k,v in libs.items(): shutil.copy(f'{nm}/{v}',f'{P}/lib/{k}')
addons=['controls/OrbitControls.js','controls/TransformControls.js','loaders/STLLoader.js','loaders/OBJLoader.js','utils/BufferGeometryUtils.js','geometries/ConvexGeometry.js','math/ConvexHull.js','geometries/TextGeometry.js','loaders/FontLoader.js','environments/RoomEnvironment.js','modifiers/SimplifyModifier.js']
for a in addons:
    os.makedirs(os.path.dirname(f'{P}/lib/addons/{a}'),exist_ok=True); shutil.copy(f'{nm}/three/examples/jsm/{a}',f'{P}/lib/addons/{a}')
pw=page.replace('https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js','./lib/three.module.js').replace('https://cdn.jsdelivr.net/npm/three@0.160.0/examples/jsm/','./lib/addons/').replace('https://cdn.jsdelivr.net/npm/three-mesh-bvh@0.7.8/build/index.module.js','./lib/three-mesh-bvh.js').replace('https://cdn.jsdelivr.net/npm/three-bvh-csg@0.0.16/build/index.module.js','./lib/three-bvh-csg.js')
pw=re.sub(r'<link rel="preconnect"[^>]*>\n<link href="https://fonts[^>]*>\n','',pw)
head='''<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<link rel="manifest" href="manifest.webmanifest"><meta name="theme-color" content="#2f45ff"><link rel="icon" href="icons/icon-192.png"><link rel="apple-touch-icon" href="icons/icon-192.png">
</head><body>'''
open(f'{P}/index.html','w').write(head+pw+'</body></html>')
os.makedirs(P+'/icons'); 
for f in os.listdir(f'{S}/icons'): shutil.copy(f'{S}/icons/{f}',f'{P}/icons/{f}')
man={"name":"Atelier 3D","short_name":"Atelier 3D","description":"Modeleur 3D compact pour l'impression 3D","lang":"fr","start_url":"./","scope":"./","display":"standalone","background_color":"#ffffff","theme_color":"#2f45ff",
 "icons":[{"src":"icons/icon-192.png","sizes":"192x192","type":"image/png"},{"src":"icons/icon-512.png","sizes":"512x512","type":"image/png"},{"src":"icons/icon-512.png","sizes":"512x512","type":"image/png","purpose":"maskable"}],
 "file_handlers":[{"action":"./","accept":{"model/stl":[".stl"],"model/obj":[".obj"],"application/json":[".a3d"]}}]}
json.dump(man,open(f'{P}/manifest.webmanifest','w'),ensure_ascii=False,indent=1)
files=['./','index.html','aide.html','manifest.webmanifest','icons/icon-192.png','icons/icon-512.png']+['lib/'+k for k in libs]+['lib/addons/'+a for a in addons]
ver=str(abs(hash(pw))%10**8)
open(f'{P}/sw.js','w').write(f'''const C='atelier3d-{ver}', F={json.dumps(files)};
self.addEventListener('install',e=>{{e.waitUntil(caches.open(C).then(c=>c.addAll(F)));self.skipWaiting();}});
self.addEventListener('activate',e=>{{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==C).map(x=>caches.delete(x)))));self.clients.claim();}});
self.addEventListener('fetch',e=>{{if(e.request.method!=='GET')return;
 e.respondWith(fetch(e.request).then(r=>{{if(r.ok&&new URL(e.request.url).origin===location.origin){{const c=r.clone();caches.open(C).then(x=>x.put(e.request,c));}}return r;}}).catch(()=>caches.match(e.request,{{ignoreSearch:true}})));}});
''')
open(f'{P}/.nojekyll','w').write('')
print('ok', sum(os.path.getsize(os.path.join(d,f)) for d,_,fs in os.walk(P) for f in fs))
