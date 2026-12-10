// Keeps the app working offline. Always tries the network first so people see the newest data.
const CACHE = "mhbw-v31";
const SHELL = ["./", "index.html", "policy-library.js?v=28", "legislative-roadmap.js?v=31", "policy_sources.json", "data.json", "manifest.webmanifest", "icons/icon-192.png", "icons/icon-512.png"];
self.addEventListener("install", e => { e.waitUntil(caches.open(CACHE).then(c => c.addAll(SHELL)).then(() => self.skipWaiting())); });
self.addEventListener("activate", e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim())); });
self.addEventListener("fetch", e => {
  const url = new URL(e.request.url);
  if (e.request.method !== "GET" || url.origin !== location.origin) return;
  e.respondWith(
    fetch(e.request).then(res => {
      if (!res.ok) return res;
      const copy = res.clone();
      const key = url.pathname.endsWith("data.json") ? "data.json" : e.request;
      caches.open(CACHE).then(c => c.put(key, copy));
      return res;
    }).catch(() => caches.match(url.pathname.endsWith("data.json") ? "data.json" : e.request).then(r => r || (e.request.mode === "navigate" ? caches.match("index.html") : Response.error())))
  );
});
