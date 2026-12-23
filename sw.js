// Toolmint service worker: cache-first static, network-first HTML
var CACHE='toolmint-d0ee513fc1';
var PRECACHE=["./", "index.html", "404.html", "about/", "privacy/", "contact/", "terms/", "cookies/", "disclaimer/", "assets/style.css", "assets/app.js", "assets/i18n.js", "assets/palette.js", "assets/icon-192.png", "assets/icon-512.png", "favicon.svg", "manifest.webmanifest", "keyboard-tester/", "mouse-tester/", "mic-tester/", "webcam-tester/", "screen-test/", "speaker-test/", "internet-speed-test/", "typing-speed-test/", "reaction-time-test/", "spacebar-counter/", "base64/", "json-formatter/", "url-encode/", "password-generator/", "qr-code-generator/", "word-counter/", "case-converter/", "lorem-ipsum/", "color-picker/", "gradient-generator/", "hash-generator/", "uuid-generator/", "timestamp-converter/", "markdown-preview/", "html-entity/", "loan-calculator/", "discount-calculator/", "percentage-calculator/", "age-calculator/", "bmi-calculator/", "unit-converter/", "currency-converter/", "date-difference/", "stopwatch-timer/", "passport-photo/", "image-compressor/", "image-resizer/", "image-to-pdf/", "pdf-tools/", "emoji-picker/", "image-converter/"];
self.addEventListener('install',function(e){
  e.waitUntil(caches.open(CACHE).then(function(c){
    return Promise.all(PRECACHE.map(function(u){return c.add(u).catch(function(){});}));
  }).then(function(){return self.skipWaiting();}));
});
self.addEventListener('activate',function(e){
  e.waitUntil(caches.keys().then(function(keys){
    return Promise.all(keys.map(function(k){return k!==CACHE?caches.delete(k):null;}));
  }).then(function(){return self.clients.claim();}));
});
self.addEventListener('fetch',function(e){
  var req=e.request;
  if(req.method!=='GET')return;
  var url=new URL(req.url);
  if(url.origin!==location.origin)return;
  var isHTML=req.mode==='navigate'||(req.headers.get('accept')||'').indexOf('text/html')>-1;
  if(isHTML){
    e.respondWith(fetch(req).then(function(res){
      var copy=res.clone();
      caches.open(CACHE).then(function(c){c.put(req,copy);});
      return res;
    }).catch(function(){
      return caches.match(req,{ignoreSearch:true}).then(function(r){
        return r||caches.match('index.html');
      });
    }));
  }else{
    e.respondWith(caches.match(req,{ignoreSearch:true}).then(function(cached){
      var net=fetch(req).then(function(res){
        if(res.ok){var copy=res.clone();caches.open(CACHE).then(function(c){c.put(req,copy);});}
        return res;
      }).catch(function(){return cached;});
      return cached||net;
    }));
  }
});
