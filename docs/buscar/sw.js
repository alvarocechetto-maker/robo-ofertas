// Achados do Garimpo — app do buscador. Páginas e listas: rede primeiro, cópia guardada se estiver sem internet.
const C="achados-v2";
self.addEventListener("install",e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(["/buscar/","/buscar/icone-192.png"])));self.skipWaiting()});
self.addEventListener("activate",e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==C).map(k=>caches.delete(k)))));self.clients.claim()});
self.addEventListener("fetch",e=>{
  const u=new URL(e.request.url);
  if(e.request.method!=="GET"||u.origin!==location.origin||!u.pathname.startsWith("/buscar/"))return;
  e.respondWith(fetch(e.request).then(r=>{if(r.ok){const cp=r.clone();caches.open(C).then(c=>c.put(e.request,cp))}return r})
    .catch(()=>caches.match(e.request,{ignoreSearch:true}).then(r=>r||caches.match("/buscar/"))));
});
// Alertas "me avise quando aparecer"
self.addEventListener("push",e=>{
  let d={};try{d=e.data.json()}catch(_){d={title:"Achados do Garimpo",body:e.data?e.data.text():""}}
  e.waitUntil(self.registration.showNotification(d.title||"Achados do Garimpo",{body:d.body||"",icon:"/buscar/icone-192.png",badge:"/buscar/icone-192.png",data:{url:d.url||"/buscar/"}}));
});
self.addEventListener("notificationclick",e=>{
  e.notification.close();
  const url=(e.notification.data&&e.notification.data.url)||"/buscar/";
  e.waitUntil(clients.matchAll({type:"window",includeUncontrolled:true}).then(ws=>{for(const w of ws){if(w.url.includes("/buscar/")&&"focus" in w){w.navigate(url);return w.focus()}}return clients.openWindow(url)}));
});
