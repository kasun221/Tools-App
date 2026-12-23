#!/usr/bin/env python3
"""Generate Kasun Tools static site. Run: python3 build.py"""
import os, html, datetime
ROOT = os.path.dirname(os.path.abspath(__file__))
DOMAIN = "https://kasun221.github.io/Tools-App"  # change after deploy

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
 """var sentences=['The quick brown fox jumps over the lazy dog near the river bank.','Sri Lanka is a beautiful island with green hills and golden beaches.','Practice typing every day and your speed will grow faster than you think.','A good keyboard and correct finger position make typing easy and fun.'];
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
 '<div class="tool"><label>JSON</label><textarea id="inp" placeholder=\'{"name":"Kasun","tools":40}\'></textarea><div class="row"><button onclick="fmt(2)">Format</button><button onclick="fmt(0)">Minify</button><button class="ghost" onclick="ktCopy($(\'out\').value,this)">Copy</button></div><p class="result" id="msg"></p><label>Result</label><textarea id="out" readonly></textarea></div>',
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
 '<div class="tool"><label>Text or link</label><input id="inp" value="https://kasun221.github.io/Tools-App"><label>Size</label><select id="size"><option>256</option><option selected>384</option><option>512</option></select><div class="row"><button onclick="makeQr()">Generate QR</button><button class="ghost" onclick="dlQr()">Download PNG</button></div><div id="qr" style="text-align:center;margin-top:18px"></div></div>',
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
 '<div class="tool"><label>Markdown</label><textarea id="inp"># Hello Kasun Tools\n\nWrite **bold**, *italic*, and [links](https://example.com).\n\n- Item one\n- Item two\n\n`code` here.</textarea><label>Preview</label><div class="result" id="out" style="white-space:normal"></div></div>',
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
 "Calculate monthly loan payment (EMI), total interest and total payment. Works for bank loans in Sri Lanka (LKR).",
 '<div class="tool"><label>Loan amount (Rs.)</label><input type="number" id="amt" value="1000000"><label>Annual interest rate (%)</label><input type="number" id="rate" value="12" step="0.1"><label>Period (years)</label><input type="number" id="yrs" value="5" step="0.5"><div class="row"><button onclick="calc()">Calculate</button></div><p class="result" id="out"></p></div>',
 """function money(n){return 'Rs. '+n.toLocaleString('en-LK',{maximumFractionDigits:2});}
function calc(){var P=+$('amt').value,r=+$('rate').value/1200,n=+$('yrs').value*12;
 if(!P||!n){$('out').textContent='Enter amount and period';return;}
 var emi=r===0?P/n:P*r*Math.pow(1+r,n)/(Math.pow(1+r,n)-1);
 $('out').textContent='Monthly payment (EMI): '+money(emi)+'\\nTotal payment: '+money(emi*n)+'\\nTotal interest: '+money(emi*n-P);}
calc();""")

tool("discount-calculator","🏷️","Discount Calculator","Calculators",
 "Calculate sale price after discount, how much you save, and reverse discount (original price).",
 '<div class="tool"><label>Original price (Rs.)</label><input type="number" id="price" value="5000"><label>Discount (%)</label><input type="number" id="pct" value="20"><div class="row"><button onclick="calc()">Calculate</button></div><p class="result" id="out"></p></div>',
 """function calc(){var p=+$('price').value,d=+$('pct').value;
 var save=p*d/100,final=p-save;
 $('out').textContent='You pay: Rs. '+final.toLocaleString()+'\\nYou save: Rs. '+save.toLocaleString()+' ('+d+'% off)';}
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
 '<div class="tool"><p class="muted">Enter today\'s rate from your bank / Google (e.g. 1 USD = 300 LKR). Rates change daily, so we don\'t fake a live rate.</p><label>Amount</label><input type="number" id="amt" value="100"><div class="row"><div><label>From</label><select id="from"><option>USD</option><option>EUR</option><option>GBP</option><option>AUD</option><option>LKR</option></select></div><div><label>To</label><select id="to"><option>LKR</option><option>USD</option><option>EUR</option><option>GBP</option><option>AUD</option></select></div></div><label>Rate: 1 <span id="rf">USD</span> = <input type="number" id="rate" value="300" style="width:130px;display:inline-block"> <span id="rt">LKR</span></label><div class="row"><button onclick="calc()">Convert</button></div><p class="result" id="out"></p></div>',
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

# ---------- SRI LANKA & IMAGES ----------
tool("nic-checker","🇱🇰","NIC to Date of Birth Checker (Sri Lanka)","Images & Documents",
 "Find date of birth and gender from a Sri Lankan NIC number — old 9-digit and new 12-digit formats.",
 '<div class="tool"><label>NIC number</label><input id="nic" placeholder="e.g. 198415602345 or 841560234V" style="text-transform:uppercase"><div class="row"><button onclick="check()">Check NIC</button></div><p class="result" id="out">Your NIC is checked only in your browser — it is never sent anywhere.</p></div>',
 """function check(){var nic=$('nic').value.trim().toUpperCase(),year,dayCode,serial='';
 if(/^\\d{12}$/.test(nic)){year=+nic.slice(0,4);dayCode=+nic.slice(4,7);serial=nic.slice(7,11);}
 else if(/^\\d{9}[VX]$/.test(nic)){year=1900+ +nic.slice(0,2);dayCode=+nic.slice(2,5);serial=nic.slice(5,9);}
 else{$('out').textContent='Invalid NIC format. Enter 12 digits, or 9 digits + V/X.';return;}
 var gender='Male';
 if(dayCode>500){gender='Female';dayCode-=500;}
 if(dayCode<1||dayCode>366){$('out').textContent='Invalid day code in NIC.';return;}
 var leap=(year%4===0&&year%100!==0)||year%400===0;
 var d=new Date(year,0,1);
 var offset=dayCode-1;
 if(!leap&&dayCode>59)offset-=1; // NIC day code counts Feb 29 every year
 d.setDate(d.getDate()+offset);
 var age=Math.floor((Date.now()-d)/31557600000);
 $('out').textContent='Date of birth: '+d.toLocaleDateString('en-GB',{day:'numeric',month:'long',year:'numeric'})+'\\nGender: '+gender+'\\nAge today: '+age+' years\\nBirth year: '+year+' | Day of year code: '+(gender==='Female'?dayCode+500:dayCode);}""")

tool("passport-photo","🪪","Passport Photo Maker (35×45 mm)","Images & Documents",
 "Make a 35x45mm passport / ID photo from your picture and download it. For Sri Lanka passport, NIC and visa photos.",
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
CAT_SI = {"Testers":"","Developer & Text":"","Calculators":"","Images & Documents":""}

def layout(title, desc, path, body, head="", depth=0):
    p = "../"*depth
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{DOMAIN}{path}">
<link rel="icon" href="{p}favicon.svg" type="image/svg+xml">
<link rel="manifest" href="{p}manifest.webmanifest">
<meta name="theme-color" content="#7c3aed">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="apple-mobile-web-app-title" content="Kasun Tools">
<link rel="apple-touch-icon" href="{p}assets/icon-192.png">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:type" content="website">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Unbounded:wght@500;700;900&family=Sora:wght@400;600;700;800&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{p}assets/style.css">
{head}
</head>
<body>
<header class="site"><div class="wrap nav">
<a class="logo" href="{p}index.html"><span class="mark">K</span> Kasun&nbsp;Tools</a>
<span class="sp"></span>
<a href="{p}index.html" data-i18n="all_tools">All Tools</a>
<a href="{p}about/" data-i18n="about">About</a>
<select id="langSel" class="langsel" aria-label="Language / Idioma / Langue">
<option value="en">🌐 English</option><option value="es">Español</option><option value="fr">Français</option><option value="de">Deutsch</option><option value="pt">Português</option><option value="hi">हिन्दी</option><option value="ar">العربية</option><option value="ja">日本語</option>
</select>
<button id="installBtn" class="ghost small" data-i18n="install" hidden>📲 Install App</button>
<button id="themeBtn" class="ghost small" aria-label="Toggle dark mode">🌓</button>
</div></header>
{body}
<footer class="site"><div class="wrap">
<p><strong>Kasun Tools</strong> — <span data-i18n="footer_text">free online tools that run in your browser. Your files and text never leave your device.</span></p>
<p><a href="{p}index.html" data-i18n="home">Home</a> · <a href="{p}about/" data-i18n="about">About</a> · <a href="{p}privacy/" data-i18n="privacy">Privacy</a></p>
<p>© {datetime.date.today().year} Kasun Tools · <span data-i18n="made">Made in Sri Lanka</span> 🇱🇰</p>
</div></footer>
<script src="{p}assets/app.js"></script>
<script src="{p}assets/i18n.js"></script>
<script>if('serviceWorker' in navigator){{window.addEventListener('load',function(){{navigator.serviceWorker.register('{p}sw.js').catch(function(){{}});}});}}</script>
</body>
</html>"""

def faq(t):
    return f"""<section class="faq">
<h2 data-i18n="faq_how" data-name-slug="{t['slug']}">How to use {html.escape(t['name'])}</h2>
<p data-i18n="faq_how_p">Open this page, use the tool above, and get your result instantly. No sign-up, no installation and nothing to pay.</p>
<h2 data-i18n="faq_free">Is it free and private?</h2>
<p data-i18n="faq_free_p" data-name-slug="{t['slug']}">Yes. {html.escape(t['name'])} is completely free and runs 100% in your browser. Your text, photos and files are never uploaded to a server, so your private information stays on your device.</p>
<h2 data-i18n="faq_phone">Does it work on my phone?</h2>
<p data-i18n="faq_phone_p">Yes, this tool is mobile-friendly and works on Android, iPhone, tablets and computers in any modern browser.</p>
</section>"""

# tool pages
for t in TOOLS:
    related = [x for x in TOOLS if x["cat"]==t["cat"] and x["slug"]!=t["slug"]][:4]
    rel_html = "".join(f'<a class="card reveal" href="../{r["slug"]}/"><div class="ico">{r["icon"]}</div><h3 data-tool="{r["slug"]}" data-part="name">{html.escape(r["name"])}</h3><p data-tool="{r["slug"]}" data-part="desc">{html.escape(r["desc"])}</p></a>' for r in related)
    body = f"""<main class="wrap">
<p class="crumbs"><a href="../index.html" data-i18n="home">Home</a> › <span data-i18n-cat="{html.escape(t['cat'])}">{html.escape(t['cat'])}</span> › <span data-tool="{t['slug']}" data-part="name">{html.escape(t['name'])}</span></p>
<h1>{t['icon']} <span data-tool="{t['slug']}" data-part="name">{html.escape(t['name'])}</span></h1>
<p class="muted" data-tool="{t['slug']}" data-part="desc">{html.escape(t['desc'])}</p>
{t['body']}
{faq(t)}
<h2 data-i18n="related">Related tools</h2>
<div class="grid">{rel_html}</div>
</main>
<script>
{t['js']}
</script>"""
    d = os.path.join(ROOT, t["slug"]); os.makedirs(d, exist_ok=True)
    with open(os.path.join(d,"index.html"),"w",encoding="utf-8") as f:
        f.write(layout(f"{t['name']} — Free Online Tool | Kasun Tools", t["desc"],
                       f"/{t['slug']}/", body, head=t["head"], depth=1))

# homepage
sections = ""
for cat in CATS:
    cards = "".join(
        f'<a class="card reveal" href="{t["slug"]}/"><div class="ico">{t["icon"]}</div><h3 data-tool="{t["slug"]}" data-part="name">{html.escape(t["name"])}</h3><p data-tool="{t["slug"]}" data-part="desc">{html.escape(t["desc"])}</p></a>'
        for t in TOOLS if t["cat"]==cat)
    sections += f'<h2 class="cat" data-i18n-cat="{cat}">{cat}</h2><div class="grid">{cards}</div>'

home_body = f"""<div class="hero">
<div class="aurora"></div>
<div class="hero-in wrap">
<p class="pill" data-i18n="pill" data-count="{len(TOOLS)}">✨ {len(TOOLS)} free tools · No sign-up · 100% private</p>
<h1><span data-i18n="hero1">Free Online Tools,</span><br><span class="grad" data-i18n="hero2">Beautifully Simple.</span></h1>
<p data-i18n="hero_p">Keyboard &amp; mic testers, calculators, image &amp; PDF tools, developer utilities and everyday tools — all free, all in your browser. Your files are never uploaded.</p>
<div class="search"><input id="toolSearch" type="search" data-i18n-ph="search_ph" placeholder="🔍 Search tools… (e.g. keyboard, NIC, PDF, loan)" aria-label="Search tools"></div>
<div class="chips">
<a class="chip" href="keyboard-tester/"><span data-tool="keyboard-tester" data-part="name">⌨️ Keyboard Tester</span></a>
<a class="chip" href="nic-checker/"><span data-tool="nic-checker" data-part="name">🇱🇰 NIC Checker</span></a>
<a class="chip" href="image-compressor/"><span data-tool="image-compressor" data-part="name">🗜️ Compress Image</span></a>
<a class="chip" href="loan-calculator/"><span data-tool="loan-calculator" data-part="name">🏦 Loan Calculator</span></a>
<a class="chip" href="qr-code-generator/"><span data-tool="qr-code-generator" data-part="name">📱 QR Generator</span></a>
</div>
</div></div>
<main class="wrap">{sections}
<section class="why reveal">
<h2 data-i18n="why">Why Kasun Tools?</h2>
<div class="grid">
<div class="card"><div class="ico">🔒</div><h3 data-i18n="why1t">Private by design</h3><p data-i18n="why1p">Everything runs on your device. Photos, PDFs and text never leave your phone or computer.</p></div>
<div class="card"><div class="ico">⚡</div><h3 data-i18n="why2t">Fast &amp; free</h3><p data-i18n="why2p">No sign-up, no waiting, no payment. Open a tool and use it in seconds.</p></div>
<div class="card"><div class="ico">🌍</div><h3 data-i18n="why3t">For everyone, worldwide</h3><p data-i18n="why3p">Testers, calculators, image and PDF tools that work on any phone or computer, anywhere.</p></div>
</div></section>
</main>"""

with open(os.path.join(ROOT,"index.html"),"w",encoding="utf-8") as f:
    f.write(layout("Kasun Tools — Free Online Tools | Testers, Calculators, PDF & Image Tools",
        f"{len(TOOLS)} free online tools: keyboard tester, mic tester, loan calculator, NIC checker, image compressor, PDF merge, QR generator and more. No sign-up, private, mobile-friendly.",
        "/", home_body))

# about / privacy / 404
for slug,title,desc,content in [
 ("about","About Kasun Tools","About Kasun Tools — free, private online tools made in Sri Lanka.",
  f"""<main class="wrap"><h1>About Kasun Tools</h1>
  <p>Kasun Tools is a free collection of {len(TOOLS)} everyday online tools — device testers, calculators, developer utilities, image &amp; PDF tools, and special tools such as the NIC date-of-birth checker.</p>
  <p>Every tool runs directly in your browser. That means it is fast, it works without sign-up, and your files and text stay private on your own device.</p>
  <p>Made with ❤️ in Sri Lanka.</p></main>"""),
 ("privacy","Privacy Policy | Kasun Tools","Kasun Tools privacy policy — tools run in your browser, files are never uploaded.",
  """<main class="wrap"><h1>Privacy Policy</h1>
  <p><strong>Your data stays on your device.</strong> All tools on Kasun Tools run locally in your web browser using JavaScript. Text you type, photos you open and PDF files you process are never uploaded to our servers.</p>
  <h2>Cookies &amp; local storage</h2>
  <p>We store only your dark/light theme preference in your browser's local storage. We do not use tracking cookies.</p>
  <h2>Third-party services</h2>
  <p>Some pages load open-source libraries (for QR codes and PDF processing) and fonts from public CDNs. If advertising or analytics are added in future, this policy will be updated before they are enabled.</p>
  <h2>Contact</h2><p>Questions about privacy? Contact the site owner through the About page.</p></main>"""),
]:
    d=os.path.join(ROOT,slug);os.makedirs(d,exist_ok=True)
    with open(os.path.join(d,"index.html"),"w",encoding="utf-8") as f:
        f.write(layout(title,desc,f"/{slug}/",content,depth=1))

with open(os.path.join(ROOT,"404.html"),"w",encoding="utf-8") as f:
    f.write(layout("Page Not Found | Kasun Tools","This page does not exist.","/404",
      '<main class="wrap" style="text-align:center;padding:60px 16px"><h1 style="font-size:4rem">404</h1><p>Sorry, this page does not exist.</p><p><a class="btn" href="/index.html">← Back to all tools</a></p></main>'))

# sitemap / robots / favicon / vercel / speedtest file
today = datetime.date.today().isoformat()
urls = ["/","/about/","/privacy/"] + [f"/{t['slug']}/" for t in TOOLS]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
for u in urls:
    sm += f"<url><loc>{DOMAIN}{u}</loc><lastmod>{today}</lastmod></url>\n"
sm += "</urlset>\n"
open(os.path.join(ROOT,"sitemap.xml"),"w").write(sm)
open(os.path.join(ROOT,"robots.txt"),"w").write(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")
open(os.path.join(ROOT,"favicon.svg"),"w").write(
 '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2563eb"/><stop offset="1" stop-color="#9333ea"/></linearGradient></defs><rect width="100" height="100" rx="22" fill="url(#g)"/><text x="50" y="70" font-size="58" font-family="Arial" font-weight="bold" fill="#fff" text-anchor="middle">K</text></svg>')
open(os.path.join(ROOT,"vercel.json"),"w").write(
 '{\n  "cleanUrls": true,\n  "trailingSlash": true,\n  "headers": [{"source": "/(.*)", "headers": [{"key": "X-Content-Type-Options", "value": "nosniff"}]}]\n}\n')
# ~2MB test file for speed test (repeating pattern, compresses on wire if gzip; still a rough guide)
with open(os.path.join(ROOT,"assets","speedtest.txt"),"w") as f:
    f.write("0123456789abcdef"*131072)


# PWA: manifest + service worker (relative paths; works under /Tools-App/ subpath)
import json as _json, hashlib as _hashlib
manifest = {
  "name": "Kasun Tools", "short_name": "Kasun Tools",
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
precache = ["./","index.html","404.html","about/","privacy/","assets/style.css","assets/app.js",
            "assets/i18n.js","assets/icon-192.png","assets/icon-512.png","favicon.svg",
            "manifest.webmanifest"] + [t["slug"]+"/" for t in TOOLS]
ver = _hashlib.md5((",".join(precache)+today).encode()).hexdigest()[:10]
sw = """// Kasun Tools service worker: cache-first static, network-first HTML
var CACHE='kasun-tools-__VER__';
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

print(f"Built {len(TOOLS)} tools + home/about/privacy/404")
for t in TOOLS: print(" -", t["slug"])
