(function(){
  var saved=localStorage.getItem('kt-theme');
  if(saved)document.documentElement.setAttribute('data-theme',saved);
  else if(window.matchMedia&&matchMedia('(prefers-color-scheme: dark)').matches)document.documentElement.setAttribute('data-theme','dark');
  document.addEventListener('DOMContentLoaded',function(){
    var b=document.getElementById('themeBtn');
    if(b)b.onclick=function(){
      var cur=document.documentElement.getAttribute('data-theme')==='dark'?'light':'dark';
      document.documentElement.setAttribute('data-theme',cur);
      localStorage.setItem('kt-theme',cur);
    };
    var s=document.getElementById('toolSearch');
    if(s)s.addEventListener('input',function(){
      var q=s.value.toLowerCase();
      document.querySelectorAll('.card').forEach(function(c){
        c.style.display=c.textContent.toLowerCase().includes(q)?'':'none';
      });
      document.querySelectorAll('h2.cat').forEach(function(h){
        var g=h.nextElementSibling,any=false;
        if(g)g.querySelectorAll('.card').forEach(function(c){if(c.style.display!=='none')any=true;});
        h.style.display=any?'':'none'; if(g)g.style.display=any?'':'none';
      });
    });
  });
  window.ktCopy=function(text,btn){
    navigator.clipboard.writeText(text).then(function(){
      if(btn){var o=btn.textContent;btn.textContent='Copied ✓';setTimeout(function(){btn.textContent=o;},1500);}
    });
  };
  window.ktDownload=function(blob,name){
    var a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download=name;a.click();
    setTimeout(function(){URL.revokeObjectURL(a.href);},4000);
  };
  window.$=function(id){return document.getElementById(id);};
})();
// scroll reveal (appended; runs after DOMContentLoaded above registers)
document.addEventListener('DOMContentLoaded',function(){
  var els=document.querySelectorAll('.reveal');
  if(!('IntersectionObserver' in window)){els.forEach(function(e){e.classList.add('in');});return;}
  var io=new IntersectionObserver(function(entries){
    entries.forEach(function(en,i){
      if(en.isIntersecting){
        en.target.style.transitionDelay=Math.min(i*60,300)+'ms';
        en.target.classList.add('in');io.unobserve(en.target);
      }
    });
  },{threshold:0.08});
  els.forEach(function(e){io.observe(e);});
});

// PWA install prompt
(function(){
  var deferred=null;
  window.addEventListener('beforeinstallprompt',function(e){
    e.preventDefault(); deferred=e;
    var b=document.getElementById('installBtn');
    if(b&&!window.matchMedia('(display-mode: standalone)').matches) b.hidden=false;
  });
  document.addEventListener('DOMContentLoaded',function(){
    var b=document.getElementById('installBtn');
    if(!b)return;
    if(window.matchMedia('(display-mode: standalone)').matches||window.navigator.standalone){b.hidden=true;return;}
    b.addEventListener('click',function(){
      if(!deferred)return;
      deferred.prompt();
      deferred.userChoice.then(function(){deferred=null;b.hidden=true;});
    });
  });
  window.addEventListener('appinstalled',function(){
    var b=document.getElementById('installBtn'); if(b)b.hidden=true; deferred=null;
  });
})();
