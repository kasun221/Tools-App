#!/usr/bin/env python3
"""Generate Toolmint static site. Run: python3 build.py"""
import os, html, datetime
ROOT = os.path.dirname(os.path.abspath(__file__))
DOMAIN = "https://toolmint.web.app"  # change after deploy
# TODO(owner): replace with your real contact email before AdSense application
OWNER_EMAIL = "contact@toolmint.example"

TOOLS = []
def tool(slug, icon, name, cat, desc, body, js="", head=""):
    TOOLS.append(dict(slug=slug, icon=icon, name=name, cat=cat, desc=desc, body=body, js=js, head=head))

# ---------- TESTERS ----------
tool("keyboard-tester","⌨️","Keyboard Tester","Testers",
 "Test every key on your keyboard online. Press any key and see it light up — check for dead or stuck keys free.",
 '<div class="tool"><p class="muted">Click here, then press keys on your keyboard. Tested keys turn green.</p><div class="big" id="last">Press a key…</div><div class="keys" id="keys"></div><div class="row"><button class="ghost" onclick="location.reload()">Reset</button></div><p class="result" id="count">0 keys tested</p></div>',
 """var tested={};
['Esc','F1','F2','F3','F4','F5','F6','F7','F8','F9','F10','F11','F12','`','1','2','3','4','5','6','7','8','9','0','-','=','Backspace','Tab','Q','W','E','R','T','Y','U','I','O','P','[',']','\\\\','CapsLock','A','S','D','F','G','H','J','K','L',';','Enter','Shift','Z','X','C','V','B','N','M',',','.','/','Control','Alt',' ','ArrowLeft','ArrowUp','ArrowDown','ArrowRight'].forEach(function(k){
 var d=document.createElement('div');d.className='key';d.id='k-'+k.replace(/[^a-zA-Z0-9]/g,'_');d.textContent=k===' '?'Space':k;$('keys').appendChild(d);});
document.addEventListener('keydown',function(e){
 var k=e.key.length===1?e.key.toUpperCase():e.key;
 $('last').textContent='Key: '+k+'  (code: '+e.code+')';
 var el=$('k-'+k.replace(/[^a-zA-Z0-9]/g,'_'));
 if(el&&!tested[k]){tested[k]=1;el.classList.add('hit');}
 $('count').textContent=Object.keys(tested).length+' keys tested';
 if([' ','Tab','ArrowUp','ArrowDown'].includes(e.key))e.preventDefault();
});""")

tool("mouse-tester","🖱️","Mouse Tester & CPS Test","Testers",
 "Test mouse buttons, scroll wheel and click speed (CPS) online free. Check double-click problems.",
 '<div class="tool"><div id="pad" style="height:220px;border:2px dashed var(--border);border-radius:12px;display:flex;align-items:center;justify-content:center;font-size:1.3rem;user-select:none;cursor:pointer">Click here as fast as you can!</div><div class="row"><button onclick="startCps()">Start 5s CPS Test</button><button class="ghost" onclick="resetMouse()">Reset</button></div><p class="result" id="out">Left / right / middle clicks and scroll will show here.</p></div>',
 """var clicks={0:0,1:0,2:0},scrolls=0,cpsOn=false,cpsCount=0,cpsStart=0;
var names=['Left','Middle','Right'];
$('pad').addEventListener('mousedown',function(e){clicks[e.button]++;if(cpsOn)cpsCount++;show();});
$('pad').addEventListener('contextmenu',function(e){e.preventDefault();});
$('pad').addEventListener('wheel',function(e){scrolls++;show();});
function show(){$('out').textContent='Left: '+clicks[0]+'  Middle: '+clicks[1]+'  Right: '+clicks[2]+'  Scroll events: '+scrolls;}
function resetMouse(){clicks={0:0,1:0,2:0};scrolls=0;show();}
function startCps(){cpsOn=true;cpsCount=0;cpsStart=Date.now();$('pad').textContent='CLICK! 5 seconds…';
 setTimeout(function(){cpsOn=false;$('pad').textContent='Done!';$('out').textContent='CPS result: '+cpsCount+' clicks in 5s = '+(cpsCount/5).toFixed(1)+' clicks per second';},5000);}""")

tool("mic-tester","🎤","Microphone Tester","Testers",
 "Test your microphone online. See live volume level and record/play back your voice. Nothing is uploaded.",
 '<div class="tool"><div class="row"><button onclick="startMic()">Start Microphone</button><button class="ghost" onclick="stopMic()">Stop</button></div><label>Volume level</label><div style="height:26px;background:var(--bg);border:1px solid var(--border);border-radius:8px;overflow:hidden"><div id="lvl" style="height:100%;width:0;background:var(--ok)"></div></div><p class="result" id="out">Press Start and allow microphone access. Audio stays on your device.</p></div>',
 """var stream,raf;
async function startMic(){try{
 stream=await navigator.mediaDevices.getUserMedia({audio:true});
 var ctx=new AudioContext(),src=ctx.createMediaStreamSource(stream),an=ctx.createAnalyser();an.fftSize=512;src.connect(an);
 var data=new Uint8Array(an.frequencyBinCount);
 $('out').textContent='Microphone is working — speak now.';
 (function loop(){an.getByteTimeDomainData(data);var peak=0;
  data.forEach(function(v){peak=Math.max(peak,Math.abs(v-128));});
  $('lvl').style.width=Math.min(100,peak/128*160)+'%';raf=requestAnimationFrame(loop);})();
}catch(e){$('out').textContent='Could not access microphone: '+e.message;}}
function stopMic(){if(stream)stream.getTracks().forEach(function(t){t.stop();});cancelAnimationFrame(raf);$('lvl').style.width='0';$('out').textContent='Stopped.';}""")

tool("webcam-tester","📷","Webcam Tester","Testers",
 "Test your webcam / camera online free. Check video quality and take a snapshot. Nothing is uploaded.",
 '<div class="tool"><video id="vid" autoplay playsinline style="width:100%;background:#000"></video><div class="row"><button onclick="startCam()">Start Camera</button><button class="ghost" onclick="snap()">Take Snapshot</button><button class="ghost" onclick="stopCam()">Stop</button></div><p class="result" id="out">Press Start and allow camera access.</p><img id="shot" class="preview" alt=""></div>',
 """var stream;
async function startCam(){try{
 stream=await navigator.mediaDevices.getUserMedia({video:true});
 $('vid').srcObject=stream;
 $('vid').onloadedmetadata=function(){$('out').textContent='Camera working: '+$('vid').videoWidth+' x '+$('vid').videoHeight+' px';};
}catch(e){$('out').textContent='Could not access camera: '+e.message;}}
function snap(){var c=document.createElement('canvas');c.width=$('vid').videoWidth;c.height=$('vid').videoHeight;
 c.getContext('2d').drawImage($('vid'),0,0);$('shot').src=c.toDataURL('image/png');
 c.toBlob(function(b){ktDownload(b,'webcam-snapshot.png');});}
function stopCam(){if(stream)stream.getTracks().forEach(function(t){t.stop();});$('vid').srcObject=null;$('out').textContent='Stopped.';}""")

tool("screen-test","🖥️","Screen Dead Pixel & Colour Test","Testers",
 "Check your screen for dead pixels, stuck pixels and backlight bleed with full-screen colours.",
 '<div class="tool"><p class="muted">Pick a colour, go full screen, and look closely for pixels that stay black, white or a wrong colour. Press Esc to exit.</p><div class="row" id="btns"></div></div>',
 """['#000000','#ffffff','#ff0000','#00ff00','#0000ff','#808080','#ffff00','#00ffff','#ff00ff'].forEach(function(c){
 var b=document.createElement('button');b.textContent=c;b.style.background=c;b.style.color=(c==='#ffffff'||c==='#ffff00'||c==='#00ffff')?'#000':'#fff';
 b.onclick=function(){var d=document.createElement('div');d.style.cssText='position:fixed;inset:0;background:'+c+';z-index:99;cursor:pointer';
  d.title='Click to exit';d.onclick=function(){d.remove();};document.body.appendChild(d);
  if(d.requestFullscreen)d.requestFullscreen().catch(function(){});};
 $('btns').appendChild(b);});""")

tool("speaker-test","🔊","Speaker & Headphone Test","Testers",
 "Test left and right speakers or headphones with tones. Check stereo channels and volume.",
 '<div class="tool"><label>Frequency (Hz): <span id="fv">440</span></label><input type="range" id="freq" min="50" max="4000" value="440" oninput="$(\'fv\').textContent=this.value"><div class="row"><button onclick="tone(-1)">◀ Left</button><button onclick="tone(0)">Both</button><button onclick="tone(1)">Right ▶</button><button class="ghost" onclick="stopTone()">Stop</button></div><p class="result">Start with low volume. If sound comes from the wrong side, your channels are swapped.</p></div>',
 """var ctx,osc,gain;
function tone(pan){stopTone();ctx=new AudioContext();osc=ctx.createOscillator();gain=ctx.createGain();
 osc.frequency.value=+$('freq').value;gain.gain.value=0.15;
 var p=ctx.createStereoPanner();p.pan.value=pan;
 osc.connect(gain);gain.connect(p);p.connect(ctx.destination);osc.start();}
function stopTone(){if(osc){try{osc.stop();}catch(e){}osc=null;}}""")

tool("internet-speed-test","🌐","Internet Speed & Ping Test","Testers",
 "Quick ping/latency and download speed test in your browser. No app needed.",
 '<div class="tool"><div class="row"><button onclick="runSpeed()">Start Test</button></div><p class="result" id="out">Measures latency to this site and download speed using a test file from this site. For a full result use your ISP speed test too.</p></div>',
 """async function runSpeed(){$('out').textContent='Testing ping…';
 var pings=[];
 for(var i=0;i<5;i++){var t=performance.now();
  await fetch('../assets/style.css?x='+Math.random(),{cache:'no-store'});
  pings.push(performance.now()-t);}
 pings.sort(function(a,b){return a-b;});
 var ping=pings[Math.floor(pings.length/2)];
 $('out').textContent='Ping (median): '+ping.toFixed(0)+' ms\\nTesting download…';
 var start=performance.now(),bytes=0;
 var res=await fetch('../assets/speedtest.txt?x='+Math.random(),{cache:'no-store'});
 var reader=res.body.getReader();
 while(true){var r=await reader.read();if(r.done)break;bytes+=r.value.length;}
 var secs=(performance.now()-start)/1000;
 var mbps=bytes*8/secs/1e6;
 $('out').textContent='Ping (median): '+ping.toFixed(0)+' ms\\nDownload: '+mbps.toFixed(2)+' Mbps ('+(bytes/1048576).toFixed(1)+' MB in '+secs.toFixed(1)+'s)\\nNote: limited by this site hosting; treat as a rough guide.';}""")

tool("typing-speed-test","⌨️","Typing Speed Test (WPM)","Testers",
 "Test your typing speed in words per minute (WPM) and accuracy. English typing test free.",
 '<div class="tool"><p class="result" id="text"></p><label>Type here:</label><input id="inp" autocomplete="off" placeholder="Start typing…"><div class="row"><button class="ghost" onclick="newTest()">New Text</button></div><p class="result" id="out">Timer starts on your first key.</p></div>',
 """var sentences=['The quick brown fox jumps over the lazy dog near the river bank.','Good tools make everyday tasks faster, easier and more enjoyable for everyone.','Practice typing every day and your speed will grow faster than you think.','A good keyboard and correct finger position make typing easy and fun.'];
var target='',startT=0;
function newTest(){target=sentences[Math.floor(Math.random()*sentences.length)];$('text').textContent=target;$('inp').value='';startT=0;$('out').textContent='Timer starts on your first key.';$('inp').focus();}
$('inp').addEventListener('input',function(){
 if(!startT)startT=Date.now();
 var v=$('inp').value,correct=0;
 for(var i=0;i<v.length;i++)if(v[i]===target[i])correct++;
 var mins=(Date.now()-startT)/60000;
 var wpm=mins>0?(correct/5)/mins:0;
 var acc=v.length?correct/v.length*100:100;
 $('out').textContent='WPM: '+wpm.toFixed(0)+'   Accuracy: '+acc.toFixed(0)+'%   Progress: '+v.length+'/'+target.length;
 if(v.length>=target.length)$('out').textContent+='\\nFinished! Final WPM: '+wpm.toFixed(0)+', accuracy '+acc.toFixed(0)+'%';});
newTest();""")

tool("reaction-time-test","⚡","Reaction Time Test","Testers",
 "Test your reaction speed in milliseconds. Wait for green, then click as fast as you can.",
 '<div class="tool"><div id="box" style="height:260px;border-radius:12px;background:var(--accent);color:#fff;display:flex;align-items:center;justify-content:center;font-size:1.4rem;cursor:pointer;user-select:none;text-align:center;padding:16px">Click to start</div><p class="result" id="out">Average human reaction time is about 250 ms.</p></div>',
 """var state='idle',timer,t0,best=null,tries=[];
$('box').onclick=function(){
 if(state==='idle'||state==='done'){state='wait';$('box').style.background='#dc2626';$('box').textContent='Wait for green…';
  timer=setTimeout(function(){state='go';t0=performance.now();$('box').style.background='#16a34a';$('box').textContent='CLICK!';},1200+Math.random()*3000);}
 else if(state==='wait'){clearTimeout(timer);state='idle';$('box').style.background='var(--accent)';$('box').textContent='Too soon! Click to try again';}
 else if(state==='go'){var ms=Math.round(performance.now()-t0);tries.push(ms);best=best===null?ms:Math.min(best,ms);
  state='done';$('box').style.background='var(--accent)';$('box').textContent=ms+' ms — click to go again';
  var avg=Math.round(tries.reduce(function(a,b){return a+b;},0)/tries.length);
  $('out').textContent='Last: '+ms+' ms | Best: '+best+' ms | Average of '+tries.length+': '+avg+' ms';}};""")

tool("spacebar-counter","␣","Spacebar Counter & CPS","Testers",
 "Count spacebar presses and measure spacebar clicks per second. Fun speed challenge.",
 '<div class="tool"><div class="big" id="n">0</div><p style="text-align:center" class="muted">Press SPACE (or tap the button)</p><div class="row"><button onclick="hit()">Press</button><button class="ghost" onclick="startTimed()">10s Challenge</button><button class="ghost" onclick="n=0;show()">Reset</button></div><p class="result" id="out"></p></div>',
 """var n=0,timed=false,tn=0;
function show(){$('n').textContent=n;}
function hit(){n++;if(timed)tn++;show();}
document.addEventListener('keydown',function(e){if(e.code==='Space'){e.preventDefault();if(!e.repeat)hit();}});
function startTimed(){timed=true;tn=0;$('out').textContent='Go! 10 seconds…';
 setTimeout(function(){timed=false;$('out').textContent='Result: '+tn+' presses in 10s = '+(tn/10).toFixed(1)+' per second';},10000);}""")

# ---------- DEVELOPER / TEXT ----------
tool("base64","🔐","Base64 Encode / Decode","Developer & Text",
 "Encode text to Base64 or decode Base64 to text online. Supports Unicode text.",
 '<div class="tool"><label>Text</label><textarea id="inp" placeholder="Type or paste text…"></textarea><div class="row"><button onclick="enc()">Encode →</button><button onclick="dec()">← Decode</button><button class="ghost" onclick="ktCopy($(\'out\').value,this)">Copy Result</button></div><label>Result</label><textarea id="out" readonly></textarea></div>',
 """function enc(){try{$('out').value=btoa(unescape(encodeURIComponent($('inp').value)));}catch(e){$('out').value='Error: '+e.message;}}
function dec(){try{$('out').value=decodeURIComponent(escape(atob($('inp').value.trim())));}catch(e){$('out').value='Invalid Base64';}}""")

tool("json-formatter","🧾","JSON Formatter & Validator","Developer & Text",
 "Format, beautify, minify and validate JSON online free.",
 '<div class="tool"><label>JSON</label><textarea id="inp" placeholder=\'{"name":"Toolmint","tools":41}\'></textarea><div class="row"><button onclick="fmt(2)">Format</button><button onclick="fmt(0)">Minify</button><button class="ghost" onclick="ktCopy($(\'out\').value,this)">Copy</button></div><p class="result" id="msg"></p><label>Result</label><textarea id="out" readonly></textarea></div>',
 """function fmt(sp){try{var o=JSON.parse($('inp').value);$('out').value=JSON.stringify(o,null,sp||undefined);
 $('msg').innerHTML='<span class="ok">✓ Valid JSON</span>';}
 catch(e){$('msg').innerHTML='<span class="bad">✗ Invalid: '+e.message+'</span>';$('out').value='';}}""")

tool("url-encode","🔗","URL Encode / Decode","Developer & Text",
 "Encode or decode URLs and query strings online (percent-encoding).",
 '<div class="tool"><label>Text / URL</label><textarea id="inp"></textarea><div class="row"><button onclick="run(1)">Encode</button><button onclick="run(0)">Decode</button><button class="ghost" onclick="ktCopy($(\'out\').value,this)">Copy</button></div><label>Result</label><textarea id="out" readonly></textarea></div>',
 """function run(enc){try{$('out').value=enc?encodeURIComponent($('inp').value):decodeURIComponent($('inp').value);}
 catch(e){$('out').value='Error: '+e.message;}}""")

tool("password-generator","🔑","Strong Password Generator","Developer & Text",
 "Generate strong random passwords with letters, numbers and symbols. Created on your device only.",
 '<div class="tool"><label>Length: <span id="lv">16</span></label><input type="range" id="len" min="6" max="64" value="16" oninput="$(\'lv\').textContent=this.value"><label><input type="checkbox" id="sym" checked style="width:auto"> Include symbols (!@#$…)</label><label><input type="checkbox" id="num" checked style="width:auto"> Include numbers</label><div class="row"><button onclick="gen()">Generate</button><button class="ghost" onclick="ktCopy($(\'out\').textContent,this)">Copy</button></div><p class="result" id="out" style="font-size:1.2rem;text-align:center"></p><p class="result" id="str"></p></div>',
 """function gen(){var chars='abcdefghjkmnpqrstuvwxyzABCDEFGHJKMNPQRSTUVWXYZ';
 if($('num').checked)chars+='23456789';
 if($('sym').checked)chars+='!@#$%^&*()-_=+[]{}';
 var len=+$('len').value,pw='',arr=new Uint32Array(len);crypto.getRandomValues(arr);
 for(var i=0;i<len;i++)pw+=chars[arr[i]%chars.length];
 $('out').textContent=pw;
 var bits=Math.round(len*Math.log2(chars.length));
 $('str').textContent='Strength: ~'+bits+' bits — '+(bits>100?'Excellent':bits>70?'Strong':bits>50?'Good':'Weak, make it longer');}
gen();""")

tool("qr-code-generator","📱","QR Code Generator","Developer & Text",
 "Create QR codes for links, text, Wi-Fi and phone numbers. Download as PNG, free.",
 '<div class="tool"><label>Text or link</label><input id="inp" value="https://toolmint.web.app"><label>Size</label><select id="size"><option>256</option><option selected>384</option><option>512</option></select><div class="row"><button onclick="makeQr()">Generate QR</button><button class="ghost" onclick="dlQr()">Download PNG</button></div><div id="qr" style="text-align:center;margin-top:18px"></div></div>',
 """var qrObj=null;
function makeQr(){$('qr').innerHTML='';qrObj=new QRCode($('qr'),{text:$('inp').value,width:+$('size').value,height:+$('size').value,correctLevel:QRCode.CorrectLevel.M});}
function dlQr(){var img=$('qr').querySelector('img'),cv=$('qr').querySelector('canvas');
 if(cv)cv.toBlob(function(b){ktDownload(b,'qr-code.png');});
 else if(img)fetch(img.src).then(function(r){return r.blob();}).then(function(b){ktDownload(b,'qr-code.png');});}
window.addEventListener('load',makeQr);""",
 head='<script src="https://cdnjs.cloudflare.com/ajax/libs/qrcodejs/1.0.0/qrcode.min.js"></script>')

tool("word-counter","🔤","Word & Character Counter","Developer & Text",
 "Count words, characters, sentences and paragraphs. Works with any language.",
 '<div class="tool"><label>Your text</label><textarea id="inp" placeholder="Paste or type text…"></textarea><p class="result" id="out">0 words</p></div>',
 """$('inp').addEventListener('input',function(){var t=$('inp').value;
 var words=t.trim()?t.trim().split(/\\s+/).length:0;
 var chars=t.length,charsNo=t.replace(/\\s/g,'').length;
 var sentences=(t.match(/[.!?।]+/g)||[]).length;
 var paras=t.trim()?t.trim().split(/\\n\\s*\\n/).length:0;
 $('out').textContent='Words: '+words+'\\nCharacters: '+chars+' (without spaces: '+charsNo+')\\nSentences: '+sentences+'\\nParagraphs: '+paras+'\\nReading time: ~'+Math.max(1,Math.round(words/200))+' min';});""")

tool("case-converter","Aa","Case Converter","Developer & Text",
 "Convert text to UPPERCASE, lowercase, Title Case, Sentence case and more.",
 '<div class="tool"><label>Text</label><textarea id="inp"></textarea><div class="row"><button onclick="conv(\'upper\')">UPPER</button><button onclick="conv(\'lower\')">lower</button><button onclick="conv(\'title\')">Title Case</button><button onclick="conv(\'sentence\')">Sentence case</button><button onclick="conv(\'alt\')">aLtErNaTiNg</button><button class="ghost" onclick="ktCopy($(\'out\').value,this)">Copy</button></div><label>Result</label><textarea id="out" readonly></textarea></div>',
 """function conv(m){var t=$('inp').value;
 if(m==='upper')t=t.toUpperCase();else if(m==='lower')t=t.toLowerCase();
 else if(m==='title')t=t.toLowerCase().replace(/\\b\\w/g,function(c){return c.toUpperCase();});
 else if(m==='sentence')t=t.toLowerCase().replace(/(^\\s*\\w|[.!?]\\s*\\w)/g,function(c){return c.toUpperCase();});
 else if(m==='alt')t=t.split('').map(function(c,i){return i%2?c.toUpperCase():c.toLowerCase();}).join('');
 $('out').value=t;}""")

tool("lorem-ipsum","📄","Lorem Ipsum Generator","Developer & Text",
 "Generate placeholder Lorem Ipsum text — paragraphs, sentences or words.",
 '<div class="tool"><div class="row"><div><label>Amount</label><input type="number" id="n" value="3" min="1" max="50"></div><div><label>Type</label><select id="type"><option value="p">Paragraphs</option><option value="s">Sentences</option><option value="w">Words</option></select></div></div><div class="row"><button onclick="gen()">Generate</button><button class="ghost" onclick="ktCopy($(\'out\').value,this)">Copy</button></div><label>Result</label><textarea id="out" readonly style="min-height:180px"></textarea></div>',
 """var W='lorem ipsum dolor sit amet consectetur adipiscing elit sed do eiusmod tempor incididunt ut labore et dolore magna aliqua enim ad minim veniam quis nostrud exercitation ullamco laboris nisi aliquip ex ea commodo consequat'.split(' ');
function rnd(a){return a[Math.floor(Math.random()*a.length)];}
function sent(){var n=6+Math.floor(Math.random()*10),s=[];for(var i=0;i<n;i++)s.push(rnd(W));
 s=s.join(' ');return s[0].toUpperCase()+s.slice(1)+'.';}
function gen(){var n=+$('n').value,t=$('type').value,out=[];
 if(t==='w'){for(var i=0;i<n;i++)out.push(rnd(W));$('out').value=out.join(' ');}
 else if(t==='s'){for(var i=0;i<n;i++)out.push(sent());$('out').value=out.join(' ');}
 else{for(var i=0;i<n;i++){var p=[];for(var j=0;j<5;j++)p.push(sent());out.push(p.join(' '));}$('out').value=out.join('\\n\\n');}}
gen();""")

tool("color-picker","🎨","Color Picker & Converter","Developer & Text",
 "Pick colours and convert between HEX, RGB and HSL. Copy codes for CSS.",
 '<div class="tool"><label>Pick a colour</label><input type="color" id="c" value="#2563eb" style="height:60px;padding:4px"><div class="swatch" id="sw" style="margin-top:14px"></div><p class="result" id="out"></p><div class="row"><button class="ghost" onclick="ktCopy(hex,this)">Copy HEX</button><button class="ghost" onclick="ktCopy(rgb,this)">Copy RGB</button></div></div>',
 """var hex='',rgb='';
function upd(){hex=$('c').value;var r=parseInt(hex.slice(1,3),16),g=parseInt(hex.slice(3,5),16),b=parseInt(hex.slice(5,7),16);
 rgb='rgb('+r+', '+g+', '+b+')';
 var mx=Math.max(r,g,b)/255,mn=Math.min(r,g,b)/255,l=(mx+mn)/2;
 $('sw').style.background=hex;
 $('out').textContent='HEX: '+hex.toUpperCase()+'\\nRGB: '+rgb+'\\nLightness: '+Math.round(l*100)+'%\\nCSS: color: '+hex+';';}
$('c').addEventListener('input',upd);upd();""")

tool("gradient-generator","🌈","CSS Gradient Generator","Developer & Text",
 "Create beautiful CSS gradients and copy the code. Random gradient button included.",
 '<div class="tool"><div class="row"><div><label>Colour 1</label><input type="color" id="c1" value="#2563eb" style="height:52px;padding:4px"></div><div><label>Colour 2</label><input type="color" id="c2" value="#7c3aed" style="height:52px;padding:4px"></div><div><label>Angle</label><input type="range" id="ang" min="0" max="360" value="135"></div></div><div class="swatch" id="sw" style="height:150px;margin-top:16px"></div><p class="result" id="out"></p><div class="row"><button onclick="rand()">🎲 Random</button><button class="ghost" onclick="ktCopy(css,this)">Copy CSS</button></div></div>',
 """var css='';
function upd(){css='background: linear-gradient('+$('ang').value+'deg, '+$('c1').value+', '+$('c2').value+');';
 $('sw').style.background='linear-gradient('+$('ang').value+'deg,'+$('c1').value+','+$('c2').value+')';
 $('out').textContent=css;}
function rand(){function rc(){return '#'+Math.floor(Math.random()*16777215).toString(16).padStart(6,'0');}
 $('c1').value=rc();$('c2').value=rc();$('ang').value=Math.floor(Math.random()*360);upd();}
['c1','c2','ang'].forEach(function(id){$(id).addEventListener('input',upd);});upd();""")

tool("hash-generator","#️⃣","Hash Generator (SHA-256)","Developer & Text",
 "Generate SHA-1, SHA-256, SHA-384 and SHA-512 hashes of any text in your browser.",
 '<div class="tool"><label>Text</label><textarea id="inp"></textarea><div class="row"><button onclick="hash()">Generate Hashes</button></div><p class="result" id="out"></p></div>',
 """async function digest(algo,text){var buf=await crypto.subtle.digest(algo,new TextEncoder().encode(text));
 return Array.from(new Uint8Array(buf)).map(function(b){return b.toString(16).padStart(2,'0');}).join('');}
async function hash(){var t=$('inp').value,out=[];
 for(var a of ['SHA-1','SHA-256','SHA-384','SHA-512'])out.push(a+':\\n'+await digest(a,t));
 $('out').textContent=out.join('\\n\\n');}""")

tool("uuid-generator","🆔","UUID Generator","Developer & Text",
 "Generate random UUID v4 identifiers, one or many, copy instantly.",
 '<div class="tool"><label>How many?</label><input type="number" id="n" value="5" min="1" max="500"><div class="row"><button onclick="gen()">Generate</button><button class="ghost" onclick="ktCopy($(\'out\').value,this)">Copy All</button></div><label>UUIDs</label><textarea id="out" readonly></textarea></div>',
 """function gen(){var n=Math.min(500,Math.max(1,+$('n').value)),a=[];
 for(var i=0;i<n;i++)a.push(crypto.randomUUID());
 $('out').value=a.join('\\n');}
gen();""")

tool("timestamp-converter","⏱️","Timestamp Converter","Developer & Text",
 "Convert Unix timestamps to dates and dates to Unix timestamps (seconds & milliseconds).",
 '<div class="tool"><label>Unix timestamp</label><input id="ts" placeholder="e.g. 1767225600"><div class="row"><button onclick="fromTs()">Timestamp → Date</button><button class="ghost" onclick="nowTs()">Now</button></div><label>Date & time</label><input type="datetime-local" id="dt"><div class="row"><button onclick="toTs()">Date → Timestamp</button></div><p class="result" id="out"></p></div>',
 """function fromTs(){var v=+$('ts').value;if(!v){$('out').textContent='Enter a timestamp';return;}
 var ms=v>1e12?v:v*1000,d=new Date(ms);
 $('out').textContent='Local: '+d.toLocaleString()+'\\nUTC: '+d.toUTCString()+'\\nISO: '+d.toISOString();}
function nowTs(){$('ts').value=Math.floor(Date.now()/1000);fromTs();}
function toTs(){var d=new Date($('dt').value);if(isNaN(d)){$('out').textContent='Pick a date';return;}
 $('out').textContent='Seconds: '+Math.floor(d.getTime()/1000)+'\\nMilliseconds: '+d.getTime();}
nowTs();""")

tool("markdown-preview","✍️","Markdown Preview","Developer & Text",
 "Write Markdown and see a live HTML preview. Headings, bold, lists, links and code.",
 '<div class="tool"><label>Markdown</label><textarea id="inp"># Hello Toolmint\n\nWrite **bold**, *italic*, and [links](https://example.com).\n\n- Item one\n- Item two\n\n`code` here.</textarea><label>Preview</label><div class="result" id="out" style="white-space:normal"></div></div>',
 """function md(t){
 t=t.replace(/&/g,'&amp;').replace(/</g,'&lt;');
 t=t.replace(/^### (.*)$/gm,'<h3>$1</h3>').replace(/^## (.*)$/gm,'<h2>$1</h2>').replace(/^# (.*)$/gm,'<h1>$1</h1>');
 t=t.replace(/\\*\\*(.+?)\\*\\*/g,'<strong>$1</strong>').replace(/\\*(.+?)\\*/g,'<em>$1</em>');
 t=t.replace(/`(.+?)`/g,'<code>$1</code>');
 t=t.replace(/\\[(.+?)\\]\\((https?:[^)\\s]+)\\)/g,'<a href="$2" target="_blank" rel="noopener">$1</a>');
 t=t.replace(/^- (.*)$/gm,'<li>$1</li>');
 t=t.replace(/(<li>.*<\\/li>)/gs,'<ul>$1</ul>');
 t=t.split(/\\n\\n+/).map(function(p){return /^<(h\\d|ul)/.test(p.trim())?p:'<p>'+p.replace(/\\n/g,'<br>')+'</p>';}).join('');
 return t;}
function upd(){$('out').innerHTML=md($('inp').value);}
$('inp').addEventListener('input',upd);upd();""")

tool("html-entity","&amp;","HTML Entity Encoder","Developer & Text",
 "Encode special characters to HTML entities and decode them back.",
 '<div class="tool"><label>Text / HTML</label><textarea id="inp" placeholder="e.g. <p>Tom & Jerry</p>"></textarea><div class="row"><button onclick="run(1)">Encode</button><button onclick="run(0)">Decode</button><button class="ghost" onclick="ktCopy($(\'out\').value,this)">Copy</button></div><label>Result</label><textarea id="out" readonly></textarea></div>',
 """function run(enc){var t=$('inp').value;
 if(enc){var d=document.createElement('div');d.textContent=t;$('out').value=d.innerHTML;}
 else{var d=document.createElement('textarea');d.innerHTML=t;$('out').value=d.value;}}""")

# ---------- CALCULATORS ----------
tool("loan-calculator","🏦","Loan / EMI Calculator","Calculators",
 "Calculate monthly loan payment (EMI), total interest and total payment. Works for home, car and personal bank loans in any currency.",
 '<div class="tool"><label>Loan amount ($)</label><input type="number" id="amt" value="1000000"><label>Annual interest rate (%)</label><input type="number" id="rate" value="12" step="0.1"><label>Period (years)</label><input type="number" id="yrs" value="5" step="0.5"><div class="row"><button onclick="calc()">Calculate</button></div><p class="result" id="out"></p></div>',
 """function money(n){return '$'+n.toLocaleString('en-US',{maximumFractionDigits:2});}
function calc(){var P=+$('amt').value,r=+$('rate').value/1200,n=+$('yrs').value*12;
 if(!P||!n){$('out').textContent='Enter amount and period';return;}
 var emi=r===0?P/n:P*r*Math.pow(1+r,n)/(Math.pow(1+r,n)-1);
 $('out').textContent='Monthly payment (EMI): '+money(emi)+'\\nTotal payment: '+money(emi*n)+'\\nTotal interest: '+money(emi*n-P);}
calc();""")

tool("discount-calculator","🏷️","Discount Calculator","Calculators",
 "Calculate sale price after discount, how much you save, and reverse discount (original price).",
 '<div class="tool"><label>Original price ($)</label><input type="number" id="price" value="5000"><label>Discount (%)</label><input type="number" id="pct" value="20"><div class="row"><button onclick="calc()">Calculate</button></div><p class="result" id="out"></p></div>',
 """function calc(){var p=+$('price').value,d=+$('pct').value;
 var save=p*d/100,final=p-save;
 $('out').textContent='You pay: $'+final.toLocaleString()+'\\nYou save: $'+save.toLocaleString()+' ('+d+'% off)';}
calc();""")

tool("percentage-calculator","%","Percentage Calculator","Calculators",
 "Percentage of a number, percentage increase/decrease, and what percent one number is of another.",
 '<div class="tool"><label>What is <input type="number" id="a" value="20" style="width:90px;display:inline-block"> % of <input type="number" id="b" value="5000" style="width:130px;display:inline-block"> ?</label><label><input type="number" id="c" value="250" style="width:130px;display:inline-block"> is what % of <input type="number" id="d" value="5000" style="width:130px;display:inline-block"> ?</label><label>Change from <input type="number" id="e" value="4000" style="width:130px;display:inline-block"> to <input type="number" id="f" value="5000" style="width:130px;display:inline-block"></label><div class="row"><button onclick="calc()">Calculate</button></div><p class="result" id="out"></p></div>',
 """function calc(){var a=+$('a').value,b=+$('b').value,c=+$('c').value,d=+$('d').value,e=+$('e').value,f=+$('f').value;
 $('out').textContent=a+'% of '+b+' = '+(a/100*b).toLocaleString()+'\\n'+c+' is '+(d?(c/d*100).toFixed(2):'-')+'% of '+d+'\\nChange '+e+' → '+f+': '+(e?(((f-e)/e*100).toFixed(2)):'-')+'% ('+(f>=e?'increase':'decrease')+')';}
calc();""")

tool("age-calculator","🎂","Age Calculator","Calculators",
 "Calculate exact age in years, months and days from date of birth.",
 '<div class="tool"><label>Date of birth</label><input type="date" id="dob"><label>Age at date</label><input type="date" id="at"><div class="row"><button onclick="calc()">Calculate Age</button></div><p class="result" id="out"></p></div>',
 """$('at').value=new Date().toISOString().slice(0,10);
function calc(){var dob=new Date($('dob').value),at=new Date($('at').value);
 if(isNaN(dob)){$('out').textContent='Select date of birth';return;}
 var y=at.getFullYear()-dob.getFullYear(),m=at.getMonth()-dob.getMonth(),d=at.getDate()-dob.getDate();
 if(d<0){m--;d+=new Date(at.getFullYear(),at.getMonth(),0).getDate();}
 if(m<0){y--;m+=12;}
 var days=Math.floor((at-dob)/86400000);
 $('out').textContent='Age: '+y+' years, '+m+' months, '+d+' days\\nTotal days lived: '+days.toLocaleString()+'\\nNext birthday in: '+((function(){var nb=new Date(at.getFullYear(),dob.getMonth(),dob.getDate());if(nb<at)nb.setFullYear(nb.getFullYear()+1);return Math.ceil((nb-at)/86400000);})())+' days';}""")

tool("bmi-calculator","⚖️","BMI Calculator","Calculators",
 "Calculate Body Mass Index (BMI) from height and weight, with health category.",
 '<div class="tool"><label>Height (cm)</label><input type="number" id="h" value="170"><label>Weight (kg)</label><input type="number" id="w" value="65"><div class="row"><button onclick="calc()">Calculate BMI</button></div><p class="result" id="out"></p></div>',
 """function calc(){var h=+$('h').value/100,w=+$('w').value;
 if(!h||!w){$('out').textContent='Enter height and weight';return;}
 var bmi=w/(h*h),cat=bmi<18.5?'Underweight':bmi<25?'Normal weight':bmi<30?'Overweight':'Obese';
 $('out').textContent='BMI: '+bmi.toFixed(1)+' — '+cat+'\\nHealthy weight for your height: '+(18.5*h*h).toFixed(1)+' – '+(24.9*h*h).toFixed(1)+' kg';}
calc();""")

tool("unit-converter","📐","Unit Converter","Calculators",
 "Convert length, weight and temperature units: metres, feet, inches, kg, pounds, Celsius, Fahrenheit.",
 '<div class="tool"><label>Value</label><input type="number" id="v" value="1"><div class="row"><div><label>From</label><select id="from"></select></div><div><label>To</label><select id="to"></select></div></div><div class="row"><button onclick="calc()">Convert</button></div><p class="result" id="out"></p></div>',
 """var units={'Length':{m:1,cm:0.01,mm:0.001,km:1000,inch:0.0254,feet:0.3048,yard:0.9144,mile:1609.34},
'Weight':{kg:1,g:0.001,mg:0.000001,lb:0.453592,oz:0.0283495,tonne:1000},
'Temperature':{'°C':'C','°F':'F','K':'K'}};
function fill(){var html='';
 for(var g in units){html+='<optgroup label="'+g+'">';
  for(var u in units[g])html+='<option value="'+g+':'+u+'">'+u+'</option>';
  html+='</optgroup>';}
 $('from').innerHTML=html;$('to').innerHTML=html;$('to').value='Length:feet';}
function toBase(g,u,v){if(g==='Temperature')return u==='°C'?v:u==='°F'?(v-32)*5/9:v-273.15;return v*units[g][u];}
function fromBase(g,u,v){if(g==='Temperature')return u==='°C'?v:u==='°F'?v*9/5+32:v+273.15;return v/units[g][u];}
function calc(){var f=$('from').value.split(':'),t=$('to').value.split(':'),v=+$('v').value;
 if(f[0]!==t[0]){$('out').textContent='Choose units of the same type (e.g. length to length).';return;}
 var r=fromBase(t[0],t[1],toBase(f[0],f[1],v));
 $('out').textContent=v+' '+f[1]+' = '+parseFloat(r.toPrecision(8))+' '+t[1];}
fill();calc();""")

tool("currency-converter","💱","Currency Converter","Calculators",
 "Convert currencies with your own exchange rate — check today rate from your bank and enter it. No sign-up.",
 '<div class="tool"><p class="muted">Enter today\'s rate from your bank / Google (e.g. 1 USD = 0.92 EUR). Rates change daily, so we don\'t fake a live rate.</p><label>Amount</label><input type="number" id="amt" value="100"><div class="row"><div><label>From</label><select id="from"><option>USD</option><option>EUR</option><option>GBP</option><option>AUD</option><option>JPY</option><option>CAD</option><option>CHF</option></select></div><div><label>To</label><select id="to"><option>EUR</option><option>USD</option><option>GBP</option><option>AUD</option><option>JPY</option><option>CAD</option><option>CHF</option></select></div></div><label>Rate: 1 <span id="rf">USD</span> = <input type="number" id="rate" value="0.92" step="0.0001" style="width:130px;display:inline-block"> <span id="rt">EUR</span></label><div class="row"><button onclick="calc()">Convert</button></div><p class="result" id="out"></p></div>',
 """function sync(){$('rf').textContent=$('from').value;$('rt').textContent=$('to').value;}
$('from').onchange=sync;$('to').onchange=sync;
function calc(){sync();var a=+$('amt').value,r=+$('rate').value;
 $('out').textContent=a.toLocaleString()+' '+$('from').value+' = '+(a*r).toLocaleString(undefined,{maximumFractionDigits:2})+' '+$('to').value;}
calc();""")

tool("date-difference","📅","Date Difference Calculator","Calculators",
 "How many days between two dates? Calculate days, weeks and months between dates.",
 '<div class="tool"><label>Start date</label><input type="date" id="a"><label>End date</label><input type="date" id="b"><div class="row"><button onclick="calc()">Calculate</button></div><p class="result" id="out"></p></div>',
 """$('a').value=new Date().toISOString().slice(0,10);
function calc(){var a=new Date($('a').value),b=new Date($('b').value);
 if(isNaN(a)||isNaN(b)){$('out').textContent='Select both dates';return;}
 var days=Math.round((b-a)/86400000);
 $('out').textContent='Difference: '+Math.abs(days).toLocaleString()+' days'+(days<0?' (end is before start)':'')+'\\n= '+(Math.abs(days)/7).toFixed(1)+' weeks\\n= ~'+(Math.abs(days)/30.44).toFixed(1)+' months\\nWorking days (Mon-Fri): '+(function(){var c=0,d=new Date(Math.min(a,b)),end=new Date(Math.max(a,b));while(d<end){d.setDate(d.getDate()+1);if(d.getDay()>0&&d.getDay()<6)c++;}return c;})();}""")

# ---------- IMAGES & DOCUMENTS ----------
tool("stopwatch-timer","⏱️","Stopwatch & Timer","Calculators",
 "Online stopwatch with lap times and a countdown timer with alarm. Accurate to hundredths of a second, free in your browser.",
 '<div class="tool"><p class="result" id="disp" style="font-size:2.6rem;font-variant-numeric:tabular-nums;text-align:center">00:00.00</p><div class="row" style="justify-content:center"><button id="startBtn" onclick="toggle()">Start</button><button class="ghost" onclick="lap()">Lap</button><button class="ghost" onclick="resetSw()">Reset</button></div><p class="result" id="laps"></p><label>Countdown timer (minutes)</label><input type="number" id="mins" value="5" min="0" step="0.5"><div class="row"><button onclick="startTimer()">Start Timer</button><button class="ghost" onclick="stopTimer()">Stop</button></div><p class="result" id="tout"></p></div>',
 """var t0=0,elapsed=0,raf=0,running=false,lapN=0,lastLap=0;
function fmt(ms){var m=Math.floor(ms/60000),sec=Math.floor(ms%60000/1000),cs=Math.floor(ms%1000/10);
 return String(m).padStart(2,'0')+':'+String(sec).padStart(2,'0')+'.'+String(cs).padStart(2,'0');}
function tick(){var now=elapsed+(running?Date.now()-t0:0);$('disp').textContent=fmt(now);
 if(running)raf=requestAnimationFrame(tick);}
function toggle(){if(running){elapsed+=Date.now()-t0;running=false;cancelAnimationFrame(raf);
  $('startBtn').textContent='Start';tick();}
 else{t0=Date.now();running=true;$('startBtn').textContent='Pause';tick();}}
function lap(){var now=elapsed+(running?Date.now()-t0:0);if(!now)return;lapN++;
 $('laps').textContent+='Lap '+lapN+': '+fmt(now)+'  (+'+fmt(now-lastLap)+')\\n';lastLap=now;}
function resetSw(){running=false;elapsed=0;lapN=0;lastLap=0;cancelAnimationFrame(raf);
 $('startBtn').textContent='Start';$('disp').textContent='00:00.00';$('laps').textContent='';}
var timerInt=0,timerEnd=0;
function beep(){try{var ctx=new (window.AudioContext||window.webkitAudioContext)();
 for(var i=0;i<3;i++){(function(i){var o=ctx.createOscillator(),g=ctx.createGain();
  o.connect(g);g.connect(ctx.destination);o.frequency.value=880;
  var t=ctx.currentTime+i*0.35;g.gain.setValueAtTime(0.25,t);
  g.gain.exponentialRampToValueAtTime(0.001,t+0.3);o.start(t);o.stop(t+0.32);})(i);}}catch(e){}}
function startTimer(){stopTimer();var mins=+$('mins').value;if(!mins)return;
 timerEnd=Date.now()+mins*60000;
 timerInt=setInterval(function(){var left=timerEnd-Date.now();
  if(left<=0){stopTimer();$('tout').textContent='Time up!';beep();return;}
  $('tout').textContent='Remaining: '+fmt(left);},100);
 $('tout').textContent='Remaining: '+fmt(mins*60000);}
function stopTimer(){clearInterval(timerInt);timerInt=0;}""")

tool("passport-photo","🪪","Passport Photo Maker (35×45 mm)","Images & Documents",
 "Make a 35x45mm passport / ID photo from your picture and download it. For passport, ID card and visa photos worldwide.",
 '<div class="tool"><label>Choose photo</label><input type="file" id="file" accept="image/*"><label>Zoom</label><input type="range" id="zoom" min="50" max="300" value="100"><div class="row"><button onclick="draw()">Preview</button><button class="ghost" onclick="dl()">Download 35×45mm JPG</button></div><canvas id="cv" width="413" height="531" style="border:1px solid var(--border);margin-top:16px;max-width:280px"></canvas><p class="muted">413×531 px = 35×45 mm at 300 DPI. Drag zoom until face fills the frame correctly.</p></div>',
 """var img=null;
$('file').onchange=function(){var f=this.files[0];if(!f)return;
 img=new Image();img.onload=draw;img.src=URL.createObjectURL(f);};
$('zoom').oninput=draw;
function draw(){var c=$('cv'),x=c.getContext('2d');x.fillStyle='#fff';x.fillRect(0,0,413,531);
 if(!img)return;
 var scale=Math.max(413/img.width,531/img.height)*($('zoom').value/100);
 var w=img.width*scale,h=img.height*scale;
 x.drawImage(img,(413-w)/2,(531-h)/2,w,h);}
function dl(){$('cv').toBlob(function(b){ktDownload(b,'passport-photo-35x45.jpg');},'image/jpeg',0.95);}
draw();""")

tool("image-compressor","🗜️","Image Compressor","Images & Documents",
 "Compress JPG/PNG images to smaller file size online, free, without uploading. Reduce photo size for forms and WhatsApp.",
 '<div class="tool"><label>Choose image</label><input type="file" id="file" accept="image/*"><label>Quality: <span id="qv">70</span>%</label><input type="range" id="q" min="10" max="95" value="70" oninput="$(\'qv\').textContent=this.value"><label>Max width (px, 0 = original)</label><input type="number" id="mw" value="1600"><div class="row"><button onclick="comp()">Compress & Download</button></div><p class="result" id="out"></p><img id="prev" class="preview" alt=""></div>',
 """var file=null;
$('file').onchange=function(){file=this.files[0];
 if(file)$('out').textContent='Original: '+(file.size/1024).toFixed(0)+' KB';};
function comp(){if(!file){$('out').textContent='Choose an image first';return;}
 var img=new Image();img.onload=function(){
  var mw=+$('mw').value||img.width,scale=Math.min(1,mw/img.width);
  var c=document.createElement('canvas');c.width=Math.round(img.width*scale);c.height=Math.round(img.height*scale);
  c.getContext('2d').drawImage(img,0,0,c.width,c.height);
  c.toBlob(function(b){$('prev').src=URL.createObjectURL(b);
   $('out').textContent='Original: '+(file.size/1024).toFixed(0)+' KB → Compressed: '+(b.size/1024).toFixed(0)+' KB ('+Math.round((1-b.size/file.size)*100)+'% smaller)';
   ktDownload(b,'compressed.jpg');},'image/jpeg',+$('q').value/100);};
 img.src=URL.createObjectURL(file);}""")

tool("image-resizer","↔️","Image Resizer","Images & Documents",
 "Resize images to exact width and height in pixels, download as JPG or PNG. Free and private.",
 '<div class="tool"><label>Choose image</label><input type="file" id="file" accept="image/*"><div class="row"><div><label>Width (px)</label><input type="number" id="w"></div><div><label>Height (px)</label><input type="number" id="h"></div><div><label>Format</label><select id="fmt"><option value="image/jpeg">JPG</option><option value="image/png">PNG</option><option value="image/webp">WebP</option></select></div></div><label><input type="checkbox" id="keep" checked style="width:auto"> Keep aspect ratio</label><div class="row"><button onclick="resize()">Resize & Download</button></div><p class="result" id="out"></p></div>',
 """var img=null;
$('file').onchange=function(){var f=this.files[0];if(!f)return;
 img=new Image();img.onload=function(){$('w').value=img.width;$('h').value=img.height;
  $('out').textContent='Original size: '+img.width+' x '+img.height+' px';};
 img.src=URL.createObjectURL(f);};
function resize(){if(!img){$('out').textContent='Choose an image first';return;}
 var w=+$('w').value,h=+$('h').value;
 if($('keep').checked&&w)h=Math.round(img.height*w/img.width);
 var c=document.createElement('canvas');c.width=w;c.height=h;
 var x=c.getContext('2d');if($('fmt').value==='image/jpeg'){x.fillStyle='#fff';x.fillRect(0,0,w,h);}
 x.drawImage(img,0,0,w,h);
 c.toBlob(function(b){ktDownload(b,'resized-'+w+'x'+h+'.'+$('fmt').value.split('/')[1].replace('jpeg','jpg'));
  $('out').textContent='Downloaded '+w+' x '+h+' px';},$('fmt').value,0.92);}""")

tool("image-to-pdf","🖼️","Image to PDF Converter","Images & Documents",
 "Convert JPG/PNG images to a PDF file online free. Add many photos, one per page. No upload.",
 '<div class="tool"><label>Choose images</label><input type="file" id="file" accept="image/*" multiple><div class="row"><button onclick="make()">Make PDF</button></div><p class="result" id="out">Select one or more images.</p></div>',
 """async function make(){var files=$('file').files;
 if(!files.length){$('out').textContent='Choose images first';return;}
 $('out').textContent='Making PDF…';
 var doc=new window.jspdf.jsPDF({unit:'mm',format:'a4'});
 for(var i=0;i<files.length;i++){
  var url=await new Promise(function(res){var r=new FileReader();r.onload=function(){res(r.result);};r.readAsDataURL(files[i]);});
  var img=await new Promise(function(res){var im=new Image();im.onload=function(){res(im);};im.src=url;});
  if(i>0)doc.addPage();
  var scale=Math.min(190/img.width,277/img.height);
  var w=img.width*scale,h=img.height*scale;
  doc.addImage(url,'JPEG',(210-w)/2,(297-h)/2,w,h);}
 doc.save('images.pdf');
 $('out').textContent='Done — PDF with '+files.length+' page(s) downloaded.';}""",
 head='<script src="https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js"></script>')

tool("pdf-tools","📕","PDF Merge & Split","Images & Documents",
 "Merge PDF files into one, or extract pages from a PDF. Works in your browser — files never leave your device.",
 '<div class="tool"><label>Merge: choose 2+ PDF files</label><input type="file" id="mergeFiles" accept="application/pdf" multiple><div class="row"><button onclick="merge()">Merge PDFs</button></div><hr style="border-color:var(--border)"><label>Split: choose 1 PDF</label><input type="file" id="splitFile" accept="application/pdf"><label>Pages to extract (e.g. 1,3,5-7 — empty = all pages as separate files is not supported, use range)</label><input id="pages" placeholder="1-3"><div class="row"><button onclick="split()">Extract Pages</button></div><p class="result" id="out"></p></div>',
 """async function merge(){var files=$('mergeFiles').files;
 if(files.length<2){$('out').textContent='Choose at least 2 PDF files';return;}
 $('out').textContent='Merging…';
 var out=await PDFLib.PDFDocument.create();
 for(var f of files){var doc=await PDFLib.PDFDocument.load(await f.arrayBuffer());
  var copied=await out.copyPages(doc,doc.getPageIndices());
  copied.forEach(function(p){out.addPage(p);});}
 var bytes=await out.save();
 ktDownload(new Blob([bytes],{type:'application/pdf'}),'merged.pdf');
 $('out').textContent='Done — merged '+files.length+' files, '+out.getPageCount()+' pages.';}
async function split(){var f=$('splitFile').files[0];
 if(!f){$('out').textContent='Choose a PDF file';return;}
 var doc=await PDFLib.PDFDocument.load(await f.arrayBuffer());
 var total=doc.getPageCount(),idx=[];
 var spec=$('pages').value.trim();
 if(!spec)idx=doc.getPageIndices();
 else spec.split(',').forEach(function(part){part=part.trim();
  if(part.includes('-')){var ab=part.split('-'),a=+ab[0],b=+ab[1];
   for(var i=a;i<=b;i++)if(i>=1&&i<=total)idx.push(i-1);}
  else if(+part>=1&&+part<=total)idx.push(+part-1);});
 if(!idx.length){$('out').textContent='No valid pages. This PDF has '+total+' pages.';return;}
 var out=await PDFLib.PDFDocument.create();
 var copied=await out.copyPages(doc,idx);
 copied.forEach(function(p){out.addPage(p);});
 var bytes=await out.save();
 ktDownload(new Blob([bytes],{type:'application/pdf'}),'extracted-pages.pdf');
 $('out').textContent='Done — extracted '+idx.length+' of '+total+' pages.';}""",
 head='<script src="https://cdnjs.cloudflare.com/ajax/libs/pdf-lib/1.17.1/pdf-lib.min.js"></script>')

tool("emoji-picker","😀","Emoji Picker & Copy","Developer & Text",
 "Pick emojis and copy them instantly — smileys, hearts, animals, food, travel and symbols.",
 '<div class="tool"><label>Your emojis</label><textarea id="out" placeholder="Click emojis to add them..."></textarea><div class="row"><button class="ghost" onclick="ktCopy($(\'out\').value,this)">Copy Emojis</button><button class="ghost" onclick="back()">⌫ Backspace</button><button class="ghost" onclick="$(\'out\').value=\'\'">Clear</button></div><div id="board" style="margin-top:16px"></div></div>',
 """var rows=['😀 😁 😂 🤣 😊 😍 😘 😎 🤩 🥳 😴 🤔 🙄 😬 😭 😡 🥺 😇 🤯 🥰',
'❤️ 🧡 💛 💚 💙 💜 🖤 🤍 💔 💯 ✨ ⭐ 🔥 🎉 🎁 🏆 👍 👎 👏 🙏',
'🐶 🐱 🐭 🐹 🐰 🦊 🐻 🐼 🐨 🐯 🦁 🐮 🐷 🐸 🐵 🐔 🐧 🐦 🦋 🐢',
'🍎 🍌 🍇 🍓 🍕 🍔 🍟 🌮 🍣 🍩 🍰 ☕ 🍺 🥤 🍦 🍫 🍿 🧀 🥑 🍉',
'🚗 ✈️ 🚀 🚢 🚲 🏠 🌍 🌙 ☀️ ⛈️ 🌈 ⚽ 🏀 🎸 🎮 📱 💻 📷 🎧 📚'];
rows.forEach(function(r){var d=document.createElement('div');d.className='keys';
 r.split(' ').forEach(function(ch){var b=document.createElement('button');b.className='ghost';b.textContent=ch;
  b.style.fontSize='1.3rem';b.onclick=function(){$('out').value+=ch;$('out').focus();};d.appendChild(b);});
 $('board').appendChild(d);});
function back(){var v=$('out').value;$('out').value=v.slice(0,-2);}""")

tool("image-converter","🔄","Image Format Converter","Images & Documents",
 "Convert images between JPG, PNG and WebP formats online free, without uploading.",
 '<div class="tool"><label>Choose image</label><input type="file" id="file" accept="image/*"><label>Convert to</label><select id="fmt"><option value="image/png">PNG</option><option value="image/jpeg">JPG</option><option value="image/webp">WebP</option></select><div class="row"><button onclick="conv()">Convert & Download</button></div><p class="result" id="out"></p></div>',
 """var file=null;
$('file').onchange=function(){file=this.files[0];if(file)$('out').textContent=file.name+' ('+(file.size/1024).toFixed(0)+' KB)';};
function conv(){if(!file){$('out').textContent='Choose an image first';return;}
 var img=new Image();img.onload=function(){
  var c=document.createElement('canvas');c.width=img.width;c.height=img.height;
  var x=c.getContext('2d');
  if($('fmt').value==='image/jpeg'){x.fillStyle='#fff';x.fillRect(0,0,c.width,c.height);}
  x.drawImage(img,0,0);
  var ext=$('fmt').value.split('/')[1].replace('jpeg','jpg');
  c.toBlob(function(b){ktDownload(b,'converted.'+ext);
   $('out').textContent='Converted to '+ext.toUpperCase()+' ('+(b.size/1024).toFixed(0)+' KB)';},$('fmt').value,0.92);};
 img.src=URL.createObjectURL(file);}""")

# ---------- RENDER ----------
CATS = ["Testers","Developer & Text","Calculators","Images & Documents"]
CAT_CLASS = {"Testers":"testers","Developer & Text":"dev","Calculators":"calc","Images & Documents":"img"}
CAT_DESC_KEY = {"Testers":"catdesc_testers","Developer & Text":"catdesc_dev",
                "Calculators":"catdesc_calc","Images & Documents":"catdesc_img"}
CAT_DESC = {
 "Testers":"Check your keyboard, mouse, mic, camera, screen and speakers in seconds.",
 "Developer & Text":"Encode, format, generate and convert — the utilities developers reach for daily.",
 "Calculators":"Loans, discounts, age, BMI and more, calculated instantly as you type.",
 "Images & Documents":"Compress, resize and convert images and PDFs — without uploading a thing.",
}
POPULAR = ["keyboard-tester","mic-tester","image-compressor","pdf-tools","qr-code-generator","loan-calculator"]

# Inline SVG line icons (24x24, stroke=currentColor) — one per tool
ICON_PATHS = {
 "keyboard-tester":'<rect x="2" y="6" width="20" height="12" rx="2"/><path d="M6 10h.01M10 10h.01M14 10h.01M18 10h.01M6 14h.01M18 14h.01M9 14h6"/>',
 "mouse-tester":'<rect x="7" y="2.5" width="10" height="19" rx="5"/><path d="M12 6v3.5"/>',
 "mic-tester":'<rect x="9" y="2.5" width="6" height="11" rx="3"/><path d="M5.5 11a6.5 6.5 0 0 0 13 0M12 17.5V21M8.5 21h7"/>',
 "webcam-tester":'<path d="M23 19a2 2 0 0 1-2 2H3a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h4l2-3h6l2 3h4a2 2 0 0 1 2 2z"/><circle cx="12" cy="13" r="4"/>',
 "screen-test":'<rect x="2.5" y="4" width="19" height="13" rx="2"/><path d="M8 21h8M12 17v4"/>',
 "speaker-test":'<path d="M11 5 6 9H3v6h3l5 4zM15.5 8.5a5 5 0 0 1 0 7M18.5 5.5a9.4 9.4 0 0 1 0 13"/>',
 "internet-speed-test":'<path d="m12 14 4-4"/><path d="M3.34 19a10 10 0 1 1 17.32 0"/>',
 "typing-speed-test":'<path d="M5 7h14M5 12h9M5 17h6"/><path d="M17.5 14.5 21 18l-3.5 3.5"/>',
 "reaction-time-test":'<path d="M13 2 4.5 13.5H11L9.5 22 19 10h-6.5z"/>',
 "spacebar-counter":'<rect x="2" y="8" width="20" height="8" rx="2"/><path d="M6 16v1.5M18 16v1.5M6 12h12"/>',
 "base64":'<rect x="4" y="10" width="16" height="10" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3M12 15v2"/>',
 "json-formatter":'<path d="M8 3H7a2 2 0 0 0-2 2v4a2 2 0 0 1-2 2 2 2 0 0 1 2 2v4a2 2 0 0 0 2 2h1M16 3h1a2 2 0 0 1 2 2v4a2 2 0 0 0 2 2 2 2 0 0 0-2 2v4a2 2 0 0 1-2 2h-1"/>',
 "url-encode":'<path d="M10 13a5 5 0 0 0 7.5.5l3-3a5 5 0 0 0-7-7l-1.7 1.7"/><path d="M14 11a5 5 0 0 0-7.5-.5l-3 3a5 5 0 0 0 7 7l1.7-1.7"/>',
 "password-generator":'<circle cx="8" cy="15.5" r="4.5"/><path d="m11.2 12.3 8.3-8.3M16 6l3 3M13.5 8.5l2.5 2.5"/>',
 "qr-code-generator":'<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><path d="M14 14h3v3h-3zM21 14v.01M14 21v.01M18 18h3v3h-3z"/>',
 "word-counter":'<path d="M4 7V5h16v2M12 5v14M9 19h6"/>',
 "case-converter":'<path d="m4 18 4.5-11L13 18M5.8 14h5.4M15.5 12.5a2.8 2.8 0 1 1 5.4 1c-.3 2.3-2.7 2-2.7 4.5"/>',
 "lorem-ipsum":'<path d="M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z"/><path d="M14 3v6h6M9 13h6M9 17h6"/>',
 "color-picker":'<path d="m12 3-9.5 9.5a2.1 2.1 0 0 0 0 3L7 20a2.1 2.1 0 0 0 3 0L19.5 10.5a2.1 2.1 0 0 0 0-3z"/><path d="m14.5 5.5 4 4M5 21c1.5-1 4-1 4-3.5"/>',
 "gradient-generator":'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 15c4-6 7-8 10-8 3.5 0 5.5 2 8 2"/>',
 "hash-generator":'<path d="M9 3 7 21M17 3l-2 18M4 8h17M3 16h17"/>',
 "uuid-generator":'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M7 10h.01M11 10h.01M15 10h.01M7 14h6M17 14h.01"/>',
 "timestamp-converter":'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.5 2"/>',
 "markdown-preview":'<rect x="2.5" y="5" width="19" height="14" rx="2"/><path d="M6 15V9l3 3 3-3v6M16 9v6M13.8 12.8 16 15l2.2-2.2"/>',
 "html-entity":'<path d="m8 7-5 5 5 5M16 7l5 5-5 5M13.5 4l-3 16"/>',
 "loan-calculator":'<path d="M3 21h18M5 21v-8M9.5 21v-8M14.5 21v-8M19 21v-8M2.5 10.5 12 3l9.5 7.5z"/>',
 "discount-calculator":'<path d="M12.6 2.6 21.4 11.4a2 2 0 0 1 0 2.8l-7.2 7.2a2 2 0 0 1-2.8 0L2.6 12.6A2 2 0 0 1 2 11.2V4a2 2 0 0 1 2-2h7.2a2 2 0 0 1 1.4.6z"/><circle cx="7.5" cy="7.5" r="1.3"/>',
 "percentage-calculator":'<path d="M19 5 5 19"/><circle cx="6.5" cy="6.5" r="2.5"/><circle cx="17.5" cy="17.5" r="2.5"/>',
 "age-calculator":'<path d="M4 21h16M5 21v-4.5A2.5 2.5 0 0 1 7.5 14h9A2.5 2.5 0 0 1 19 16.5V21M12 14V9M12 9a1.8 1.8 0 1 0-1.8-1.8M12 9a1.8 1.8 0 1 1 1.8-1.8"/>',
 "bmi-calculator":'<path d="M12 20.5S3.5 15.4 3.5 9.6A4.6 4.6 0 0 1 12 6.7a4.6 4.6 0 0 1 8.5 2.9c0 5.8-8.5 10.9-8.5 10.9z"/><path d="M6 12h4l1.5-3 2 5L15 12h3"/>',
 "unit-converter":'<path d="M4 7h13M13.5 3.5 17 7l-3.5 3.5M20 17H7M10.5 13.5 7 17l3.5 3.5"/>',
 "currency-converter":'<circle cx="12" cy="12" r="9"/><path d="M12 6v12M15 8.2c-.7-1-1.8-1.4-3-1.4-1.7 0-3 .9-3 2.2 0 3 6 1.6 6 4 0 1.3-1.3 2.2-3 2.2-1.3 0-2.5-.5-3.2-1.6"/>',
 "date-difference":'<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4M8 15h4"/>',
 "stopwatch-timer":'<circle cx="12" cy="13.5" r="7.5"/><path d="M12 9.5v4l2.8 1.8M9.5 2.5h5M12 2.5V6"/>',
 "passport-photo":'<circle cx="12" cy="8" r="3.5"/><path d="M5 20c1.2-3.2 3.8-4.8 7-4.8s5.8 1.6 7 4.8"/>',
 "image-compressor":'<path d="M8 3v4a1 1 0 0 1-1 1H3M16 3v4a1 1 0 0 0 1 1h4M8 21v-4a1 1 0 0 0-1-1H3M16 21v-4a1 1 0 0 1 1-1h4"/><rect x="8" y="8" width="8" height="8" rx="1.5"/>',
 "image-resizer":'<path d="M15 3h6v6M9 21H3v-6M21 3l-7 7M3 21l7-7"/>',
 "image-to-pdf":'<rect x="3" y="4" width="18" height="16" rx="2"/><circle cx="9" cy="10" r="1.8"/><path d="m4.5 18 5-5 3.5 3.5L16.5 13l3 3.5"/>',
 "pdf-tools":'<path d="M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z"/><path d="M14 3v6h6M8.5 16.5v-4h1.6a1.6 1.6 0 0 1 0 3.2H8.5M13.5 16.5v-4h1.8M17 16.5v-4"/>',
 "emoji-picker":'<circle cx="12" cy="12" r="9"/><path d="M8.5 14.5a4.5 4.5 0 0 0 7 0M9 9.5h.01M15 9.5h.01"/>',
 "image-converter":'<path d="M4 8h13M13.5 4.5 17 8l-3.5 3.5M20 16H7M10.5 12.5 7 16l3.5 3.5"/>',
}
def icon_svg(slug, cls="ic"):
    paths = ICON_PATHS.get(slug, '<circle cx="12" cy="12" r="9"/>')
    return (f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{paths}</svg>')

UI_ICONS = {
 "shield":'<path d="M12 3l7 2.5V11c0 4.8-3 8.2-7 10-4-1.8-7-5.2-7-10V5.5z"/><path d="m9 11.5 2.2 2.2L15.5 9.5"/>',
 "zap":'<path d="M13 2 4.5 13.5H11L9.5 22 19 10h-6.5z"/>',
 "globe":'<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.7 2.6 4 5.6 4 9s-1.3 6.4-4 9c-2.7-2.6-4-5.6-4-9s1.3-6.4 4-9z"/>',
 "search":'<circle cx="11" cy="11" r="7"/><path d="m20.5 20.5-4.6-4.6"/>',
 "sun":'<circle cx="12" cy="12" r="4"/><path d="M12 2.5v2M12 19.5v2M4.6 4.6l1.4 1.4M18 18l1.4 1.4M2.5 12h2M19.5 12h2M4.6 19.4 6 18M18 6l1.4-1.4"/>',
 "moon":'<path d="M20.5 14.5A8.5 8.5 0 1 1 9.5 3.5a7 7 0 0 0 11 11z"/>',
 "wifioff":'<path d="m3 3 18 18M8.5 16.5a5 5 0 0 1 7 0M5 12.9a10 10 0 0 1 3.6-2.2M12 20h.01M1.4 9a15 15 0 0 1 5-2.8M22.6 9a15 15 0 0 0-8.5-3.4"/>',
 "arrow":'<path d="M5 12h14M13.5 6l6 6-6 6"/>',
 "check":'<path d="m4.5 12.5 5 5 10-11"/>',
 "spark":'<path d="M12 3v3M12 18v3M3 12h3M18 12h3M5.6 5.6l2.1 2.1M16.3 16.3l2.1 2.1M18.4 5.6l-2.1 2.1M7.7 16.3l-2.1 2.1"/><circle cx="12" cy="12" r="3.2"/>',
}
def ui_icon(name, cls="ic"):
    return (f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{UI_ICONS[name]}</svg>')

def card_html(t, prefix=""):
    return (f'<a class="card reveal cat-{CAT_CLASS[t["cat"]]}" href="{prefix}{t["slug"]}/">'
            f'<span class="ico">{icon_svg(t["slug"])}</span>'
            f'<span class="card-arrow">{ui_icon("arrow","ic ic-sm")}</span>'
            f'<h3 data-tool="{t["slug"]}" data-part="name">{html.escape(t["name"])}</h3>'
            f'<p data-tool="{t["slug"]}" data-part="desc">{html.escape(t["desc"])}</p></a>')

def layout(title, desc, path, body, head="", depth=0):
    p = "../"*depth
    foot_cats = "".join(
        f'<li><a href="{p}index.html#cat-{CAT_CLASS[c]}" data-i18n-cat="{html.escape(c)}">{html.escape(c)}</a></li>'
        for c in CATS)
    by_slug = {t["slug"]: t for t in TOOLS}
    foot_pop = "".join(
        f'<li><a href="{p}{s}/" data-tool="{s}" data-part="name">{html.escape(by_slug[s]["name"])}</a></li>'
        for s in POPULAR)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="robots" content="index, follow">
<link rel="canonical" href="{DOMAIN}{path}">
<link rel="icon" href="{p}favicon.svg" type="image/svg+xml">
<link rel="manifest" href="{p}manifest.webmanifest">
<meta name="theme-color" content="#7c3aed">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="apple-mobile-web-app-title" content="Toolmint">
<link rel="apple-touch-icon" href="{p}assets/icon-192.png">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{DOMAIN}{path}">
<meta property="og:image" content="{DOMAIN}/assets/icon-512.png">
<meta name="twitter:card" content="summary">
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"WebSite","name":"Toolmint","url":"{DOMAIN}/","description":"Free online tools that run in your browser: testers, calculators, image and PDF tools, developer utilities.","inLanguage":["en","es","fr","de","pt","hi","ar","ja"],"publisher":{{"@type":"Organization","name":"Toolmint","url":"{DOMAIN}/","logo":"{DOMAIN}/assets/icon-512.png"}}}}</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Unbounded:wght@600;800&family=Sora:wght@500;600;700;800&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{p}assets/style.css">
{head}
</head>
<body data-prefix="{p}">
<a class="skip" href="#main">Skip to content</a>
<header class="site"><div class="wrap nav">
<a class="logo" href="{p}index.html" aria-label="Toolmint home"><span class="mark">T</span><span class="logo-text">Toolmint</span></a>
<span class="sp"></span>
<nav class="nav-links" aria-label="Main">
<a href="{p}index.html" data-i18n="all_tools">All Tools</a>
<a href="{p}about/" data-i18n="about">About</a>
</nav>
<button id="paletteBtn" class="search-btn" type="button" aria-label="Search tools (Ctrl+K)">{ui_icon("search","ic ic-sm")}<span data-i18n="search_btn">Search</span><kbd>⌘K</kbd></button>
<select id="langSel" class="langsel" aria-label="Language / Idioma / Langue">
<option value="en">English</option><option value="es">Español</option><option value="fr">Français</option><option value="de">Deutsch</option><option value="pt">Português</option><option value="hi">हिन्दी</option><option value="ar">العربية</option><option value="ja">日本語</option>
</select>
<button id="installBtn" class="ghost small" data-i18n="install" hidden>Install App</button>
<button id="themeBtn" class="icon-btn" type="button" aria-label="Toggle dark mode">{ui_icon("moon","ic ic-sm icon-moon")}{ui_icon("sun","ic ic-sm icon-sun")}</button>
</div></header>
{body}
<footer class="site"><div class="wrap">
<div class="foot-grid">
<div class="foot-brand">
<a class="logo" href="{p}index.html"><span class="mark">T</span><span class="logo-text">Toolmint</span></a>
<p><span data-i18n="footer_text">free online tools that run in your browser. Your files and text never leave your device.</span></p>
<p class="foot-badges"><span class="badge">{ui_icon("shield","ic ic-xs")}<span data-i18n="trust_noup">No uploads</span></span><span class="badge">{ui_icon("zap","ic ic-xs")}<span data-i18n="trust_instant">Instant results</span></span></p>
</div>
<nav aria-label="Categories"><h4 data-i18n="foot_cats">Categories</h4><ul>{foot_cats}</ul></nav>
<nav aria-label="Popular tools"><h4 data-i18n="foot_popular">Popular tools</h4><ul>{foot_pop}</ul></nav>
<nav aria-label="Company"><h4 data-i18n="foot_company">Company</h4><ul>
<li><a href="{p}index.html" data-i18n="home">Home</a></li>
<li><a href="{p}about/" data-i18n="about">About</a></li>
<li><a href="{p}privacy/" data-i18n="privacy">Privacy</a></li>
<li><a href="{p}contact/" data-i18n="contact">Contact</a></li>
<li><a href="{p}terms/" data-i18n="terms">Terms</a></li>
<li><a href="{p}cookies/" data-i18n="cookies">Cookies</a></li>
<li><a href="{p}disclaimer/" data-i18n="disclaimer">Disclaimer</a></li>
</ul></nav>
</div>
<div class="foot-bar"><span>© {datetime.date.today().year} Toolmint</span><span data-i18n="made">Made for everyone</span></div>
</div></footer>
<div id="cookieBar" class="cookie-bar" role="region" aria-label="Cookie consent" hidden>
<p><span data-i18n="consent_text">We use cookies to improve your experience and, if ads are enabled, to show relevant advertising. By using Toolmint you agree to our</span> <a href="{p}cookies/" data-i18n="cookies">Cookies</a> <span data-i18n="consent_and">and</span> <a href="{p}privacy/" data-i18n="privacy">Privacy</a> <span data-i18n="consent_policy">policies.</span></p>
<button id="cookieOk" type="button" data-i18n="consent_ok">Got it</button>
</div>
<div id="palette" class="palette" hidden role="dialog" aria-modal="true" aria-label="Search tools">
<div class="palette-backdrop" data-palette-close></div>
<div class="palette-box">
<div class="palette-input">{ui_icon("search","ic")}<input id="paletteInput" type="text" data-i18n-ph="palette_ph" placeholder="Search 41 tools…" autocomplete="off" aria-label="Search tools"><kbd>esc</kbd></div>
<ul id="paletteList" class="palette-list" role="listbox"></ul>
<div class="palette-foot"><span data-i18n="palette_hint">↑↓ to navigate · Enter to open</span><span>{len(TOOLS)} tools</span></div>
</div></div>
<script src="{p}assets/palette.js"></script>
<script src="{p}assets/app.js"></script>
<script src="{p}assets/i18n.js"></script>
<script>if('serviceWorker' in navigator){{window.addEventListener('load',function(){{navigator.serviceWorker.register('{p}sw.js').catch(function(){{}});}});}}</script>
</body>
</html>"""

def faq(t):
    return f"""<section class="faq">
<details open><summary data-i18n="faq_how" data-name-slug="{t['slug']}">How to use {html.escape(t['name'])}</summary>
<p data-i18n="faq_how_p">Open this page, use the tool above, and get your result instantly. No sign-up, no installation and nothing to pay.</p></details>
<details><summary data-i18n="faq_free">Is it free and private?</summary>
<p data-i18n="faq_free_p" data-name-slug="{t['slug']}">Yes. {html.escape(t['name'])} is completely free and runs 100% in your browser. Your text, photos and files are never uploaded to a server, so your private information stays on your device.</p></details>
<details><summary data-i18n="faq_phone">Does it work on my phone?</summary>
<p data-i18n="faq_phone_p">Yes, this tool is mobile-friendly and works on Android, iPhone, tablets and computers in any modern browser.</p></details>
</section>"""

# tool pages
for t in TOOLS:
    related = [x for x in TOOLS if x["cat"]==t["cat"] and x["slug"]!=t["slug"]][:4]
    rel_html = "".join(card_html(r, "../") for r in related)
    body = f"""<main class="wrap" id="main">
<p class="crumbs"><a href="../index.html" data-i18n="home">Home</a><span aria-hidden="true">›</span><a href="../index.html#cat-{CAT_CLASS[t['cat']]}" data-i18n-cat="{html.escape(t['cat'])}">{html.escape(t['cat'])}</a><span aria-hidden="true">›</span><span aria-current="page" data-tool="{t['slug']}" data-part="name">{html.escape(t['name'])}</span></p>
<div class="tool-head cat-{CAT_CLASS[t['cat']]}">
<span class="ico ico-lg">{icon_svg(t['slug'],"ic ic-lg")}</span>
<div><h1 data-tool="{t['slug']}" data-part="name">{html.escape(t['name'])}</h1>
<p class="muted" data-tool="{t['slug']}" data-part="desc">{html.escape(t['desc'])}</p>
<p class="badges"><span class="badge">{ui_icon("check","ic ic-xs")}<span data-i18n="badge_free">Free forever</span></span><span class="badge">{ui_icon("shield","ic ic-xs")}<span data-i18n="badge_private">100% private — no uploads</span></span><span class="badge">{ui_icon("zap","ic ic-xs")}<span data-i18n="badge_nosignup">No sign-up</span></span></p>
</div></div>
{t['body']}
{faq(t)}
<h2 class="related-h" data-i18n="related">Related tools</h2>
<div class="grid">{rel_html}</div>
</main>
<script>
{t['js']}
</script>"""
    d = os.path.join(ROOT, t["slug"]); os.makedirs(d, exist_ok=True)
    with open(os.path.join(d,"index.html"),"w",encoding="utf-8") as f:
        import json as _j
        _ld = {"@context":"https://schema.org","@graph":[
          {"@type":"WebApplication","name":t["name"],"url":DOMAIN+f"/{t['slug']}/",
           "description":t["desc"],"applicationCategory":"UtilitiesApplication",
           "operatingSystem":"Any (web browser)","browserRequirements":"Requires JavaScript",
           "offers":{"@type":"Offer","price":"0","priceCurrency":"USD"},
           "isPartOf":{"@type":"WebSite","name":"Toolmint","url":DOMAIN+"/"}},
          {"@type":"FAQPage","mainEntity":[
            {"@type":"Question","name":f"How do I use {t['name']}?",
             "acceptedAnswer":{"@type":"Answer","text":"Open this page, use the tool above, and get your result instantly. No sign-up, no installation and nothing to pay."}},
            {"@type":"Question","name":f"Is {t['name']} free and private?",
             "acceptedAnswer":{"@type":"Answer","text":"Yes. It is completely free and runs 100% in your browser. Your text, photos and files are never uploaded to a server."}},
            {"@type":"Question","name":f"Does {t['name']} work on my phone?",
             "acceptedAnswer":{"@type":"Answer","text":"Yes, it is mobile-friendly and works on Android, iPhone, tablets and computers in any modern browser."}}]}]}
        _head = t["head"] + '<script type="application/ld+json">' + _j.dumps(_ld,ensure_ascii=False) + '</script>'
        f.write(layout(f"{t['name']} — Free Online Tool | Toolmint", t["desc"],
                       f"/{t['slug']}/", body, head=_head, depth=1))

# homepage
sections = ""
for cat in CATS:
    tools_in = [t for t in TOOLS if t["cat"]==cat]
    cards = "".join(card_html(t) for t in tools_in)
    sections += f"""<section class="cat-sec" id="cat-{CAT_CLASS[cat]}">
<div class="cat-head"><h2 class="cat" data-i18n-cat="{cat}">{cat}</h2><span class="cat-count">{len(tools_in)}</span></div>
<p class="cat-desc" data-i18n="{CAT_DESC_KEY[cat]}">{CAT_DESC[cat]}</p>
<div class="grid">{cards}</div></section>"""

by_slug = {t["slug"]: t for t in TOOLS}
chips = "".join(
    f'<a class="chip" href="{s}/">{icon_svg(s,"ic ic-sm")}<span data-tool="{s}" data-part="name">{html.escape(by_slug[s]["name"])}</span></a>'
    for s in POPULAR[:5])

home_body = f"""<div class="hero">
<div class="aurora"></div><div class="hero-grid" aria-hidden="true"></div>
<div class="hero-in wrap">
<p class="pill">{ui_icon("spark","ic ic-sm")}<span data-i18n="pill" data-count="{len(TOOLS)}">{len(TOOLS)} free tools · No sign-up · 100% private</span></p>
<h1><span data-i18n="hero1">Free Online Tools,</span><br><span class="grad" data-i18n="hero2">Beautifully Simple.</span></h1>
<p class="hero-sub" data-i18n="hero_p">Keyboard &amp; mic testers, calculators, image &amp; PDF tools, developer utilities and everyday tools — all free, all in your browser. Your files are never uploaded.</p>
<div class="search">{ui_icon("search","ic search-ic")}<input id="toolSearch" type="search" data-i18n-ph="search_ph" placeholder="Search tools… (e.g. keyboard, PDF, loan)" aria-label="Search tools"><kbd class="search-kbd">⌘K</kbd></div>
<p class="trust-row"><span>{ui_icon("shield","ic ic-sm")}<span data-i18n="trust_noup">No uploads</span></span><span>{ui_icon("zap","ic ic-sm")}<span data-i18n="trust_instant">Instant results</span></span><span>{ui_icon("wifioff","ic ic-sm")}<span data-i18n="trust_offline">Works offline</span></span><span>{ui_icon("globe","ic ic-sm")}<span data-i18n="stat_lang">8 languages</span></span></p>
<div class="popular"><span class="popular-label" data-i18n="popular">Popular</span><div class="chips">{chips}</div></div>
</div></div>
<main class="wrap" id="main">{sections}
<section class="why reveal">
<h2 data-i18n="why">Why Toolmint?</h2>
<div class="grid why-grid">
<div class="card why-card"><span class="ico">{ui_icon("shield")}</span><h3 data-i18n="why1t">Private by design</h3><p data-i18n="why1p">Everything runs on your device. Photos, PDFs and text never leave your phone or computer.</p></div>
<div class="card why-card"><span class="ico">{ui_icon("zap")}</span><h3 data-i18n="why2t">Fast &amp; free</h3><p data-i18n="why2p">No sign-up, no waiting, no payment. Open a tool and use it in seconds.</p></div>
<div class="card why-card"><span class="ico">{ui_icon("globe")}</span><h3 data-i18n="why3t">For everyone, worldwide</h3><p data-i18n="why3p">Testers, calculators, image and PDF tools that work on any phone or computer, anywhere.</p></div>
</div></section>
</main>"""

with open(os.path.join(ROOT,"index.html"),"w",encoding="utf-8") as f:
    f.write(layout("Toolmint — Free Online Tools | Testers, Calculators, PDF & Image Tools",
        f"{len(TOOLS)} free online tools: keyboard tester, mic tester, loan calculator, stopwatch, image compressor, PDF merge, QR generator and more. No sign-up, private, mobile-friendly.",
        "/", home_body))

# about / privacy / contact / terms / cookies / disclaimer / 404
LEGAL_UPDATED = datetime.date.today().strftime("%B %d, %Y")
PAGES = [
 ("about","About Toolmint","About Toolmint — 41 free, private online tools for everyone, worldwide. No sign-up, no uploads.",
  f"""<main class="wrap prose" id="main"><h1>About Toolmint</h1>
  <p><strong>Toolmint</strong> is a free collection of {len(TOOLS)} everyday online tools that run directly in your web browser — device testers (keyboard, mouse, microphone, webcam, screen and speakers), calculators (loan, discount, age, BMI, currency and more), developer utilities (Base64, JSON formatter, QR code generator, password generator, hash and UUID generators), and image &amp; PDF tools (compressor, resizer, format converter, image-to-PDF, PDF merge &amp; split, passport photo maker).</p>
  <h2>Who is Toolmint for?</h2>
  <p>Everyone. Students checking a keyboard before an exam, office workers converting a PDF, developers formatting JSON, shoppers working out a discount, travellers converting currency — if you need a quick tool, Toolmint opens instantly on any phone, tablet or computer, in 8 languages, with no sign-up and nothing to install. You can also install Toolmint as an app and use it offline.</p>
  <h2>Private by design</h2>
  <p>Every tool runs locally in your browser using JavaScript. Text you type, photos you open and PDF files you process are <strong>never uploaded</strong> to our servers — we could not see them even if we wanted to. That makes Toolmint fast and genuinely private.</p>
  <h2>Free forever</h2>
  <p>All tools are completely free. To keep the site running, Toolmint may show advertising in the future; ads never change how the tools work and your files stay on your device either way.</p>
  <h2>Contact</h2>
  <p>Questions, feedback or a tool request? Visit our <a href="../contact/">Contact page</a> or email <a href="mailto:{OWNER_EMAIL}">{OWNER_EMAIL}</a>.</p>
  <p>Made for everyone, everywhere in the world.</p></main>"""),
 ("privacy","Privacy Policy | Toolmint","Toolmint privacy policy: tools run in your browser, files are never uploaded. Cookies, Google AdSense advertising cookies, and your choices explained.",
  f"""<main class="wrap prose" id="main"><h1>Privacy Policy</h1>
  <p><em>Last updated: {LEGAL_UPDATED}</em></p>
  <p>This Privacy Policy explains what information Toolmint ("we", "us") collects when you use this website, why, and the choices you have.</p>
  <h2>1. Your files and text stay on your device</h2>
  <p><strong>All tools run locally in your web browser.</strong> Text you type, photos you open, and PDF or image files you process are never uploaded to our servers and are never seen, stored or shared by us. When you close the tab, that data is gone.</p>
  <h2>2. Information we collect automatically</h2>
  <p>Like most websites, our hosting provider may automatically log standard technical information when you visit: your IP address, browser type and version, device type, the pages you visit, and the date and time of your visit. This is used only to operate, secure and improve the website. We do not use this information to identify you personally.</p>
  <h2>3. Cookies and local storage</h2>
  <p>Toolmint itself stores only small preferences in your browser's local storage — your dark/light theme, your chosen language, and whether you dismissed the cookie notice. These never leave your device. See our <a href="../cookies/">Cookie Policy</a> for details.</p>
  <h2>4. Advertising — Google AdSense</h2>
  <p>Toolmint may display advertising served by <strong>Google AdSense</strong>. Third-party vendors, including Google, use cookies to serve ads based on your prior visits to this website and/or other websites. Google's use of advertising cookies (including the DoubleClick DART cookie) enables it and its partners to serve ads to you based on your visit to this site and/or other sites on the Internet.</p>
  <p>You may opt out of personalised advertising by visiting <a href="https://www.google.com/settings/ads" rel="noopener" target="_blank">Google Ads Settings</a>. You can also opt out of some third-party vendors' use of cookies for personalised advertising at <a href="https://www.aboutads.info/choices/" rel="noopener" target="_blank">aboutads.info/choices</a>. For more information about how Google uses data, see <a href="https://policies.google.com/technologies/partner-sites" rel="noopener" target="_blank">How Google uses information from sites or apps that use our services</a>.</p>
  <h2>5. Third-party services</h2>
  <p>Some pages load open-source libraries (for QR codes and PDF processing) and fonts from public content-delivery networks (CDNs). Those providers may receive your IP address as part of delivering the files, under their own privacy policies.</p>
  <h2>6. Children's privacy</h2>
  <p>Toolmint is a general-audience website and is not directed at children under 13. We do not knowingly collect personal information from children.</p>
  <h2>7. Your rights and choices</h2>
  <p>You can block or delete cookies in your browser settings at any time; the tools will still work. Depending on where you live (for example the EEA/UK under GDPR, or California under CCPA/CPRA), you may have rights to access, correct or delete personal data held about you, and to object to certain processing. Because our tools process everything on your device, we hold almost no personal data; for anything else, contact us and we will help.</p>
  <h2>8. Changes to this policy</h2>
  <p>We may update this Privacy Policy from time to time. Changes take effect when posted on this page, with the "Last updated" date revised above.</p>
  <h2>9. Contact us</h2>
  <p>Questions about this Privacy Policy? Email <a href="mailto:{OWNER_EMAIL}">{OWNER_EMAIL}</a> or use our <a href="../contact/">Contact page</a>.</p></main>"""),
 ("contact","Contact Toolmint","Contact Toolmint — questions, feedback, bug reports and tool requests. We reply by email.",
  f"""<main class="wrap prose" id="main"><h1>Contact Us</h1>
  <p>We would love to hear from you — questions, feedback, bug reports, advertising enquiries, or a request for a new tool.</p>
  <p><strong>Email:</strong> <a href="mailto:{OWNER_EMAIL}">{OWNER_EMAIL}</a></p>
  <h2>Send a message</h2>
  <p>Fill in the form below and your email app will open with the message ready to send. Nothing is submitted to our servers.</p>
  <form id="contactForm" class="tool" aria-label="Contact form">
  <label for="cName">Your name</label><input id="cName" type="text" autocomplete="name" required>
  <label for="cEmail">Your email</label><input id="cEmail" type="email" autocomplete="email" required>
  <label for="cSubject">Subject</label>
  <select id="cSubject"><option>General question</option><option>Bug report</option><option>New tool request</option><option>Advertising</option><option>Privacy</option><option>Other</option></select>
  <label for="cMsg">Message</label><textarea id="cMsg" rows="6" required></textarea>
  <div class="row"><button type="submit">Send via Email</button></div>
  </form>
  <script>
  document.getElementById('contactForm').addEventListener('submit',function(e){{e.preventDefault();
   var subject='[Toolmint] '+document.getElementById('cSubject').value;
   var NL=String.fromCharCode(10);var body='Name: '+document.getElementById('cName').value+NL+'Email: '+document.getElementById('cEmail').value+NL+NL+document.getElementById('cMsg').value;
   window.location.href='mailto:{OWNER_EMAIL}?subject='+encodeURIComponent(subject)+'&body='+encodeURIComponent(body);}});
  </script></main>"""),
 ("terms","Terms of Service | Toolmint","Toolmint terms of service — free online tools provided as-is. Acceptable use, intellectual property and liability.",
  f"""<main class="wrap prose" id="main"><h1>Terms of Service</h1>
  <p><em>Last updated: {LEGAL_UPDATED}</em></p>
  <p>By accessing or using Toolmint (the "Service"), you agree to these Terms of Service. If you do not agree, please do not use the Service.</p>
  <h2>1. The Service</h2>
  <p>Toolmint provides free online utility tools that run in your web browser. No account or sign-up is required. We may add, change or remove tools at any time without notice.</p>
  <h2>2. Acceptable use</h2>
  <p>You agree not to misuse the Service, including: attempting to disrupt or overload the website; using automated tools to scrape or attack the site; using the tools for unlawful purposes; or infringing the rights of others with content you process. You are responsible for the files and text you process with the tools.</p>
  <h2>3. Your content</h2>
  <p>Files and text you process stay on your device and remain entirely yours. We claim no ownership over anything you create with the tools, including converted images, PDFs, QR codes and generated passwords.</p>
  <h2>4. Intellectual property</h2>
  <p>The Toolmint name, design, text and code are owned by the site operator or its licensors and are protected by copyright and trademark law. You may not copy, redistribute or create a competing service from the site's content or code without permission. Open-source libraries used by some tools remain under their own licences.</p>
  <h2>5. Advertising</h2>
  <p>The Service may display third-party advertising (for example Google AdSense). We are not responsible for the content of third-party ads or for products and services offered by advertisers.</p>
  <h2>6. Disclaimer of warranties</h2>
  <p>The Service is provided <strong>"as is" and "as available"</strong>, without warranties of any kind, express or implied, including accuracy, fitness for a particular purpose, or uninterrupted availability. Calculator and converter results are estimates — always verify important figures independently.</p>
  <h2>7. Limitation of liability</h2>
  <p>To the maximum extent permitted by law, Toolmint and its operator shall not be liable for any indirect, incidental or consequential damages arising from your use of the Service.</p>
  <h2>8. Changes</h2>
  <p>We may update these Terms from time to time. Continued use of the Service after changes are posted means you accept the updated Terms.</p>
  <h2>9. Contact</h2>
  <p>Questions about these Terms? Email <a href="mailto:{OWNER_EMAIL}">{OWNER_EMAIL}</a>.</p></main>"""),
 ("cookies","Cookie Policy | Toolmint","Toolmint cookie policy — what cookies and local storage we use, advertising cookies, and how to control them.",
  f"""<main class="wrap prose" id="main"><h1>Cookie Policy</h1>
  <p><em>Last updated: {LEGAL_UPDATED}</em></p>
  <p>This Cookie Policy explains how Toolmint uses cookies and similar technologies, and how you can control them.</p>
  <h2>What are cookies?</h2>
  <p>Cookies are small text files stored on your device by websites you visit. Local storage is a similar browser feature that stores small amounts of data on your device.</p>
  <h2>Cookies and storage we use</h2>
  <p><strong>Essential preferences (local storage, set by Toolmint):</strong> your dark/light theme, your chosen language, and your cookie-notice dismissal. These are required for the site to remember your choices and contain no personal information.</p>
  <p><strong>Advertising cookies (third-party):</strong> if advertising is enabled, Google AdSense and its partners may set cookies (including the DoubleClick DART cookie) to serve and measure ads, limit how often you see an ad, and personalise advertising based on your visits to this and other websites.</p>
  <p><strong>Third-party content:</strong> fonts and open-source libraries loaded from public CDNs may set their own cookies or receive technical data under their own policies.</p>
  <h2>How to control cookies</h2>
  <p>You can block or delete cookies in your browser settings at any time — Toolmint's tools will continue to work. To opt out of personalised Google advertising, visit <a href="https://www.google.com/settings/ads" rel="noopener" target="_blank">Google Ads Settings</a>; for other vendors, see <a href="https://www.aboutads.info/choices/" rel="noopener" target="_blank">aboutads.info/choices</a> and, in Europe, <a href="https://www.youronlinechoices.eu/" rel="noopener" target="_blank">youronlinechoices.eu</a>.</p>
  <h2>More information</h2>
  <p>See our <a href="../privacy/">Privacy Policy</a> for how we handle data generally, or contact <a href="mailto:{OWNER_EMAIL}">{OWNER_EMAIL}</a>.</p></main>"""),
 ("disclaimer","Disclaimer | Toolmint","Toolmint disclaimer — tools are provided as-is, results are estimates, verify important figures independently.",
  f"""<main class="wrap prose" id="main"><h1>Disclaimer</h1>
  <p><em>Last updated: {LEGAL_UPDATED}</em></p>
  <p>The tools and information on Toolmint are provided free of charge, <strong>"as is"</strong>, for general informational and utility purposes only.</p>
  <h2>Accuracy of results</h2>
  <p>Calculators, converters and testers produce estimates based on the values you enter and the capabilities of your device and browser. Loan, discount, BMI, age, currency and unit-conversion results, device test results (keyboard, microphone, screen, speed and similar), and generated files may contain errors. <strong>Always verify important figures and decisions independently</strong> — Toolmint results are not financial, medical, legal or professional advice.</p>
  <h2>External links and advertising</h2>
  <p>Toolmint may link to third-party websites and may display third-party advertising. We do not control and are not responsible for the content, products or practices of third parties.</p>
  <h2>Availability</h2>
  <p>We aim to keep every tool working, but we do not guarantee uninterrupted availability or that results will be error-free. Tools may be changed or removed at any time.</p>
  <h2>Contact</h2>
  <p>Spotted an error? Please tell us via the <a href="../contact/">Contact page</a> or <a href="mailto:{OWNER_EMAIL}">{OWNER_EMAIL}</a> so we can fix it.</p></main>"""),
]
for slug,title,desc,content in PAGES:
    d=os.path.join(ROOT,slug);os.makedirs(d,exist_ok=True)
    with open(os.path.join(d,"index.html"),"w",encoding="utf-8") as f:
        f.write(layout(title,desc,f"/{slug}/",content,depth=1))

with open(os.path.join(ROOT,"404.html"),"w",encoding="utf-8") as f:
    f.write(layout("Page Not Found | Toolmint","This page does not exist.","/404",
      '<main class="wrap" id="main" style="text-align:center;padding:80px 16px"><h1 class="grad" style="font-size:4.5rem;margin:0">404</h1><p class="muted">Sorry, this page does not exist or may have moved.</p><p><a class="btn" href="index.html">Back to all tools</a></p><p class="muted">Popular: <a href="keyboard-tester/">Keyboard Tester</a> · <a href="image-compressor/">Image Compressor</a> · <a href="pdf-tools/">PDF Merge &amp; Split</a> · <a href="qr-code-generator/">QR Code Generator</a> · <a href="stopwatch-timer/">Stopwatch &amp; Timer</a></p></main>'))

# sitemap / robots / favicon / vercel / speedtest file
today = datetime.date.today().isoformat()
urls = ["/","/about/","/privacy/","/contact/","/terms/","/cookies/","/disclaimer/"] + [f"/{t['slug']}/" for t in TOOLS]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
for u in urls:
    sm += f"<url><loc>{DOMAIN}{u}</loc><lastmod>{today}</lastmod></url>\n"
sm += "</urlset>\n"
open(os.path.join(ROOT,"sitemap.xml"),"w").write(sm)
open(os.path.join(ROOT,"robots.txt"),"w").write(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")
# ads.txt — TODO(owner): after AdSense approval, uncomment and replace pub-XXXXXXXXXXXXXXXX with your real publisher ID
open(os.path.join(ROOT,"ads.txt"),"w").write(
 "# Toolmint ads.txt\n"
 "# TODO(owner): after Google AdSense approval, remove the leading '# ' on the next line\n"
 "# and replace pub-XXXXXXXXXXXXXXXX with your real AdSense publisher ID.\n"
 "# google.com, pub-XXXXXXXXXXXXXXXX, DIRECT, f08c47fec0942fa0\n")
open(os.path.join(ROOT,"humans.txt"),"w",encoding="utf-8").write(
 "/* TEAM */\nSite: Toolmint — free online tools for everyone\nContact: "+OWNER_EMAIL+"\n\n"
 "/* SITE */\nStandards: HTML5, CSS3, JavaScript (no framework)\n"
 "Languages: English, Spanish, French, German, Portuguese, Hindi, Arabic, Japanese\n"
 "Privacy: all tools run locally in your browser; files are never uploaded.\n")
open(os.path.join(ROOT,"favicon.svg"),"w").write(
 '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2563eb"/><stop offset="1" stop-color="#9333ea"/></linearGradient></defs><rect width="100" height="100" rx="22" fill="url(#g)"/><text x="50" y="70" font-size="58" font-family="Arial" font-weight="bold" fill="#fff" text-anchor="middle">T</text></svg>')
open(os.path.join(ROOT,"vercel.json"),"w").write(
 '{\n  "cleanUrls": true,\n  "trailingSlash": true,\n  "headers": [{"source": "/(.*)", "headers": [{"key": "X-Content-Type-Options", "value": "nosniff"}]}]\n}\n')
# ~2MB test file for speed test (repeating pattern, compresses on wire if gzip; still a rough guide)
with open(os.path.join(ROOT,"assets","speedtest.txt"),"w") as f:
    f.write("0123456789abcdef"*131072)



# command-palette index (all tools, for Cmd+K search on every page)
import json as _json
_palette = [{"s":t["slug"],"n":t["name"],"d":t["desc"],"c":t["cat"],"cc":CAT_CLASS[t["cat"]]} for t in TOOLS]
open(os.path.join(ROOT,"assets","palette.js"),"w",encoding="utf-8").write(
    "window.KT_TOOLS="+_json.dumps(_palette,ensure_ascii=False)+";\n")

# PWA: manifest + service worker (relative paths; works under /Tools-App/ subpath)
import json as _json, hashlib as _hashlib
manifest = {
  "name": "Toolmint", "short_name": "Toolmint",
  "description": f"{len(TOOLS)} free online tools: testers, calculators, image & PDF tools, developer utilities. Private, no sign-up.",
  "lang": "en", "start_url": ".", "scope": ".", "display": "standalone",
  "background_color": "#0b1020", "theme_color": "#7c3aed",
  "icons": [
    {"src": "assets/icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"},
    {"src": "assets/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"},
    {"src": "assets/icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}
  ]
}
open(os.path.join(ROOT,"manifest.webmanifest"),"w").write(_json.dumps(manifest,indent=2))
precache = ["./","index.html","404.html","about/","privacy/","contact/","terms/","cookies/","disclaimer/","assets/style.css","assets/app.js",
            "assets/i18n.js","assets/palette.js","assets/icon-192.png","assets/icon-512.png","favicon.svg",
            "manifest.webmanifest"] + [t["slug"]+"/" for t in TOOLS]
ver = _hashlib.md5((",".join(precache)+today+"".join(open(os.path.join(ROOT,"assets",f),encoding="utf-8",errors="ignore").read() for f in ["style.css","app.js","i18n.js","palette.js"])).encode()).hexdigest()[:10]
sw = """// Toolmint service worker: cache-first static, network-first HTML
var CACHE='toolmint-__VER__';
var PRECACHE=__LIST__;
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
""".replace("__VER__",ver).replace("__LIST__",_json.dumps(precache))
open(os.path.join(ROOT,"sw.js"),"w").write(sw)

print(f"Built {len(TOOLS)} tools + home/legal pages/404")
for t in TOOLS: print(" -", t["slug"])
