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
      document.querySelectorAll('.cat-sec').forEach(function(sec){
        var any=false;
        sec.querySelectorAll('.card').forEach(function(c){if(c.style.display!=='none')any=true;});
        sec.style.display=any?'':'none';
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

// Card spotlight hover (pointer-tracked glow)
document.addEventListener('DOMContentLoaded',function(){
  if(!window.matchMedia||!matchMedia('(hover:hover)').matches)return;
  document.querySelectorAll('a.card').forEach(function(c){
    c.addEventListener('pointermove',function(e){
      var r=c.getBoundingClientRect();
      c.style.setProperty('--mx',((e.clientX-r.left)/r.width*100)+'%');
      c.style.setProperty('--my',((e.clientY-r.top)/r.height*100)+'%');
    });
  });
});

// Command palette (Cmd/Ctrl+K or "/") — search all tools from any page
(function(){
  var tools=window.KT_TOOLS||[];
  var prefix=(document.body&&document.body.dataset.prefix)||'';
  var box,list,input,items=[],active=0,lastFocus=null;
  function lang(){try{return localStorage.getItem('kt-lang')||'en';}catch(e){return 'en';}}
  function tName(t){var d=window.KT_I18N&&window.KT_I18N[lang()];
    return (d&&d.tools&&d.tools[t.s])?d.tools[t.s][0]:t.n;}
  function tCat(t){var d=window.KT_I18N&&window.KT_I18N[lang()];
    return (d&&d.cats&&d.cats[t.c])?d.cats[t.c]:t.c;}
  function initials(name){return name.replace(/[^A-Za-z ]/g,'').split(' ')
    .filter(Boolean).slice(0,2).map(function(w){return w[0];}).join('').toUpperCase()||'K';}
  function render(q){
    q=(q||'').trim().toLowerCase();
    items=tools.filter(function(t){
      if(!q)return true;
      return (t.n+' '+t.d+' '+t.c+' '+tName(t)).toLowerCase().indexOf(q)>-1;
    }).slice(0,9);
    active=0;
    list.innerHTML='';
    if(!items.length){
      var li=document.createElement('li');li.className='palette-empty';
      li.textContent='No tools found';list.appendChild(li);return;
    }
    items.forEach(function(t,i){
      var li=document.createElement('li');
      li.className='cat-'+t.cc+(i===active?' active':'');
      li.setAttribute('role','option');
      var ico=document.createElement('span');ico.className='p-ico';ico.textContent=initials(t.n);
      var nm=document.createElement('span');nm.className='p-name';nm.textContent=tName(t);
      var ct=document.createElement('span');ct.className='p-cat';ct.textContent=tCat(t);
      li.appendChild(ico);li.appendChild(nm);li.appendChild(ct);
      li.addEventListener('click',function(){go(t);});
      li.addEventListener('pointermove',function(){setActive(i);});
      list.appendChild(li);
    });
  }
  function setActive(i){
    active=i;
    Array.prototype.forEach.call(list.children,function(li,j){
      li.classList.toggle('active',j===i);
      if(j===i&&li.scrollIntoView)li.scrollIntoView({block:'nearest'});
    });
  }
  function go(t){window.location.href=prefix+t.s+'/';}
  function open(){
    if(!box)return;
    lastFocus=document.activeElement;
    box.hidden=false;input.value='';render('');
    document.body.style.overflow='hidden';
    setTimeout(function(){input.focus();},30);
  }
  function close(){
    if(!box)return;
    box.hidden=true;document.body.style.overflow='';
    if(lastFocus&&lastFocus.focus)lastFocus.focus();
  }
  function isOpen(){return box&&!box.hidden;}
  document.addEventListener('DOMContentLoaded',function(){
    box=document.getElementById('palette');
    list=document.getElementById('paletteList');
    input=document.getElementById('paletteInput');
    if(!box||!list||!input)return;
    var btn=document.getElementById('paletteBtn');
    if(btn)btn.addEventListener('click',open);
    box.querySelector('[data-palette-close]').addEventListener('click',close);
    input.addEventListener('input',function(){render(input.value);});
    input.addEventListener('keydown',function(e){
      if(e.key==='ArrowDown'){e.preventDefault();if(items.length)setActive(Math.min(active+1,items.length-1));}
      else if(e.key==='ArrowUp'){e.preventDefault();if(items.length)setActive(Math.max(active-1,0));}
      else if(e.key==='Enter'){e.preventDefault();if(items[active])go(items[active]);}
      else if(e.key==='Escape'){close();}
    });
  });
  document.addEventListener('keydown',function(e){
    if((e.metaKey||e.ctrlKey)&&e.key.toLowerCase()==='k'){
      e.preventDefault();isOpen()?close():open();return;
    }
    if(e.key==='/'&&!isOpen()){
      var tag=(document.activeElement&&document.activeElement.tagName)||'';
      if(tag!=='INPUT'&&tag!=='TEXTAREA'&&tag!=='SELECT'&&!document.activeElement.isContentEditable){
        e.preventDefault();open();
      }
    }
    if(e.key==='Escape'&&isOpen())close();
  });
})();

// cookie consent banner (dismissible, remembered)
(function(){
  var bar=document.getElementById('cookieBar'); if(!bar)return;
  try{ if(localStorage.getItem('kt-consent')==='1') return; }catch(e){}
  bar.hidden=false;
  var ok=document.getElementById('cookieOk');
  if(ok)ok.addEventListener('click',function(){
    bar.hidden=true;
    try{localStorage.setItem('kt-consent','1');}catch(e){}
  });
})();
