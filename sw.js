const V="bible-v4",SH=["./","./index.html","./manifest.json","./icon.svg","./icon-192.png","./icon-512.png"];
self.addEventListener("install",e=>{e.waitUntil(caches.open(V).then(async c=>{await c.addAll(SH);for(const f of ["./bible-en.json","./bible-lg.json","./bible-rn.json"])try{await c.add(f)}catch(_){}}));self.skipWaiting()});
self.addEventListener("activate",e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!=V&&x!="bible-text").map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener("fetch",e=>{const r=e.request;if(r.method!="GET")return;const u=new URL(r.url);
if(u.origin==location.origin){e.respondWith(caches.match(r,{ignoreSearch:true}).then(h=>{const n=fetch(r).then(x=>{if(x.ok)caches.open(V).then(c=>c.put(r,x.clone()));return x}).catch(()=>h||caches.match("./index.html"));return h||n}))}
else e.respondWith(caches.open("bible-text").then(async c=>{const h=await c.match(r);if(h)return h;try{const x=await fetch(r);if(x.ok)c.put(r,x.clone());return x}catch(_){return new Response("",{status:503})}}))});
