import io

engine = io.open('/downloads/muarib2/engine.js', encoding='utf-8').read()

tpl = r"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>مُعْرِب — اسأل أي سؤال</title>
<style>
  :root{
    --bg:#f6f2ea; --card:#ffffff; --ink:#1f2a37; --muted:#6b7280;
    --line:#e6dfd2; --brand:#0f6b5c; --brand2:#c9a227; --chip:#efe9dc;
  }
  body.dark{
    --bg:#0f1720; --card:#16202b; --ink:#e8eef4; --muted:#93a1b0;
    --line:#24313f; --brand:#3fb59f; --brand2:#e0bd4a; --chip:#1d2937;
  }
  *{box-sizing:border-box; -webkit-tap-highlight-color:transparent}
  html,body{margin:0;padding:0;background:var(--bg);color:var(--ink);
    font-family:"Segoe UI","Noto Naskh Arabic","Amiri",Tahoma,sans-serif;}
  .wrap{max-width:720px;margin:0 auto;padding:18px 16px 90px}
  header{display:flex;align-items:center;gap:10px;margin-bottom:14px}
  .logo{width:44px;height:44px;border-radius:14px;background:linear-gradient(145deg,var(--brand),#0a4a40);
    color:#fff;display:flex;align-items:center;justify-content:center;font-size:24px;font-weight:700;box-shadow:0 4px 12px rgba(15,107,92,.28)}
  h1{font-size:22px;margin:0;letter-spacing:.2px}
  .sub{font-size:13px;color:var(--muted);margin-top:2px}
  .toggle{margin-inline-start:auto;border:1px solid var(--line);background:var(--card);color:var(--ink);
    border-radius:12px;padding:8px 12px;font-size:13px;cursor:pointer}
  .ask{display:flex;gap:8px;margin:6px 0 8px}
  input{flex:1;min-width:0;padding:14px 16px;border-radius:16px;border:1px solid var(--line);background:var(--card);
    color:var(--ink);font-size:16px;font-family:inherit;outline:none}
  input:focus{border-color:var(--brand);box-shadow:0 0 0 3px rgba(15,107,92,.12)}
  .go{border:0;border-radius:16px;padding:0 18px;background:var(--brand);color:#fff;font-size:16px;
    font-family:inherit;cursor:pointer;font-weight:600;flex:0 0 auto}
  .mic{border:1px solid var(--line);background:var(--card);color:var(--ink);border-radius:16px;
    font-size:15px;padding:0 14px;cursor:pointer;flex:0 0 auto;font-family:inherit}
  .mic.live{background:var(--brand);color:#fff;border-color:var(--brand)}
  .hint{font-size:12px;color:var(--muted);margin:0 0 12px;line-height:1.7}
  .chips{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:16px}
  .chip{background:var(--chip);border:1px solid var(--line);color:var(--ink);border-radius:999px;
    padding:8px 12px;font-size:13px;cursor:pointer}
  .card{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:16px 16px 8px;
    box-shadow:0 6px 18px rgba(31,42,55,.06);margin-bottom:12px}
  .cardhead{display:flex;align-items:center;gap:8px;margin-bottom:10px}
  .card h2{font-size:15px;margin:0;color:var(--brand);font-weight:700;flex:1}
  .spk{border:1px solid var(--line);background:transparent;color:var(--brand);border-radius:10px;
    font-size:13px;padding:5px 10px;cursor:pointer;font-family:inherit}
  .row{display:flex;gap:10px;padding:9px 0;border-top:1px dashed var(--line);font-size:15px;line-height:1.6}
  .row:first-of-type{border-top:0}
  .row .a{font-weight:700;min-width:88px;color:var(--ink)}
  .row .b{color:var(--brand2);min-width:74px;font-weight:600}
  .row .c{color:var(--muted);flex:1}
  .kv{display:flex;gap:10px;padding:7px 0;border-top:1px dashed var(--line);font-size:15px}
  .kv:first-of-type{border-top:0}
  .kv .k{min-width:64px;color:var(--muted);font-size:13px;padding-top:3px}
  .kv .v{flex:1;line-height:1.7}
  .wtitle{font-size:20px;font-weight:800;margin:2px 0 8px}
  .li{padding:10px 0;border-top:1px dashed var(--line)}
  .li:first-of-type{border-top:0}
  .li .lw{font-weight:800;font-size:16px;margin-bottom:2px}
  .li .lm{font-size:14px;color:var(--ink);opacity:.85;line-height:1.6}
  .li .lc{font-size:13px;color:var(--brand2);line-height:1.6;margin-top:2px}
  .li .lwhy{font-size:13px;color:var(--muted);line-height:1.7;margin-top:5px;padding-inline-start:8px;border-inline-start:2px solid var(--line)}
  .txt{font-size:15px;line-height:1.8;color:var(--ink);padding:4px 0 10px}
  .ans{font-size:19px;font-weight:800;color:var(--brand);padding:2px 0 6px}
  .ansub{font-size:13px;color:var(--muted);padding-bottom:10px}
  footer{position:fixed;inset-inline:0;bottom:0;text-align:center;font-size:12px;color:var(--muted);
    padding:10px;background:linear-gradient(to top,var(--bg) 60%,transparent)}

  .callbtn{width:100%;margin:10px 0 4px;border:1px solid var(--brand);background:transparent;color:var(--brand);
    border-radius:14px;padding:12px;font-family:inherit;font-size:15px;font-weight:700;cursor:pointer}
  .callscreen{position:fixed;inset:0;z-index:60;display:flex;flex-direction:column;align-items:center;
    justify-content:center;gap:10px;padding:26px 20px;background:#0b1512;color:#f2f7f5;text-align:center}
  .callscreen[hidden]{display:none}
  .calltop{font-size:13px;letter-spacing:1px;color:#9fc4ba}
  .avatar{width:96px;height:96px;border-radius:50%;background:#14574a;color:#fff;display:flex;
    align-items:center;justify-content:center;font-size:44px;font-weight:800;border:2px solid #2c7d6c;margin-top:6px}
  .callname{font-size:24px;font-weight:800}
  .callstatus{font-size:15px;color:#b9d6ce}
  .callbody{margin-top:6px;width:100%;max-width:320px}
  .callbody[hidden]{display:none}
  .callmic{border:1px solid #2c7d6c;background:#123f36;color:#eaf5f1;border-radius:999px;padding:14px 26px;
    font-family:inherit;font-size:16px;font-weight:700;cursor:pointer}
  .calltext{font-size:14px;line-height:1.8;color:#cfe3dd;margin:10px 0 0}
  .callnote{font-size:12px;line-height:1.7;color:#8fb3a9;max-width:320px;margin:8px 0}
  .callbtns{display:flex;gap:14px;margin-top:6px}
  .answer,.decline{border:0;border-radius:999px;padding:15px 30px;font-family:inherit;font-size:16px;
    font-weight:800;cursor:pointer;color:#fff}
  .answer{background:#1f9d55}
  .answer[hidden]{display:none}
  .decline{background:#b43b3b}

  .prep{background:#fff;color:#111;border:1px solid #bbb;border-radius:8px;padding:10px;margin:10px 0;font-size:13px}
  .prep .ptitle{font-size:17px;font-weight:700;text-align:center;margin-bottom:8px}
  .prep table.pt{width:100%;border-collapse:collapse;margin-bottom:8px;table-layout:fixed}
  .prep table.pt th,.prep table.pt td{border:1px solid #888;padding:5px 6px;vertical-align:top;word-wrap:break-word}
  .prep th.pk{background:#eef3ff;width:90px;font-size:12px}
  .prep table.grid th{background:#e8f0fe;font-size:11.5px}
  .prep table.grid td{font-size:11.5px}
  .prep .pul{margin:0;padding-inline-start:16px}
  .prep .pul li{margin-bottom:2px}
  .prep .psub{font-weight:700;margin:6px 0 3px}
  .prep .pav{margin-bottom:4px;line-height:1.9;direction:rtl}
  .prep .pnum{display:inline-block;background:#f1f1f1;border-radius:10px;padding:0 6px;font-size:10.5px;color:#555}
  .prep table.pmini{width:100%;border-collapse:collapse}
  .prep table.pmini td{border:1px solid #bbb;padding:3px 5px;font-size:11.5px}
  .prep td.pmk{width:90px;font-weight:700;background:#fafafa}
  .prep .pfoot{margin-top:6px;font-size:10.5px;color:#666;text-align:left}
  .pactions{display:flex;gap:8px;margin:6px 0 10px}
  .pbtn{background:#1f6feb;color:#fff;border:0;border-radius:8px;padding:10px 14px;font-size:14px;font-family:inherit}
  .pbtn.ghost{background:#eee;color:#222}
  .pnote{font-size:11.5px;color:#777;margin-bottom:10px}
  .tplbox{background:#fff;border:1px solid #bbb;border-radius:8px;padding:10px;margin-bottom:12px}
  .ptitle2{font-weight:700;margin-bottom:6px}
  .pl{display:block;font-size:12px;color:#555;margin:8px 0 3px}
  .ptx{width:100%;min-height:52px;border:1px solid #bbb;border-radius:6px;padding:6px;font-family:inherit;font-size:13px;direction:rtl}

  .gstack{display:none}
  .gstack .gs{border:1px solid #bbb;border-radius:6px;margin-bottom:6px;overflow:hidden}
  .gstack .gsl{background:#e8f0fe;padding:4px 8px;font-size:12px;font-weight:700}
  .gstack .gsv{padding:6px 8px;font-size:12.5px}
  @media screen and (max-width:700px){
    .prep table.gridtable{display:none}
    .gstack{display:block}
    .prep th.pk{width:52px;font-size:10.5px;padding:3px 2px}
    .prep table.pt td.pv{font-size:11.5px;padding:3px 4px}
    .prep{font-size:12px;padding:8px}
  }
  @media print{
    body>*:not(#out), .chips, .qbar, .cardhead, .pactions, .pnote, .tplbox, header, footer{display:none !important}
    .prep{border:0;padding:0;font-size:11px}
    .gstack{display:none !important}
    .prep table.gridtable{display:table !important}
    .card{border:0;padding:0;margin:0}
    @page{size:A4;margin:8mm}
  }

</style>
</head>
<body>
<div class="wrap">
  <header>
    <div class="logo">ع</div>
    <div>
      <h1>مُعْرِب</h1>
      <div class="sub">اسأل بأي طريقة: إعراب جملة، معنى، جمع، مفرد، بحث في كل الكلمات، تصحيح إملائي، حروف الجر والعطف والضمائر، تحويل الخبر لشبه جملة، المبني للمجهول (اكتب جملتك وهو يبنيها)، التصغير، الوزن الصرفي، قواعد نحو وصرف وبلاغة، أدب ونصوص، تجويد، وأبيات شعر. كل ده بدون إنترنت.</div>
    </div>
    <button class="toggle" id="tg">داكن</button>
  </header>

  <div class="ask">
    <input id="q" placeholder="اكتب سؤالك… مثال: جمع كتاب" autocomplete="off">
    <button class="mic" id="mic" title="اسأل بصوتك">صوت</button>
    <button class="go" id="go">اسأل</button>
  </div>
  <button class="callbtn" id="callbtn">اتصل بمُعْرِب</button>
  <div class="hint" id="micnote">الإدخال بالصوت محتاج Chrome وإنترنت. الرد الصوتي بيشتغل من غير إنترنت لو صوت عربي متثبت في الموبايل.</div>

  <div class="chips" id="chips"></div>
  <div id="out"></div>
</div>
<div class="callscreen" id="callscreen" hidden>
  <div class="calltop" id="calltop">مكالمة واردة</div>
  <div class="avatar">ع</div>
  <div class="callname">مُعْرِب</div>
  <div class="callstatus" id="callstatus">بيتصل بيك…</div>
  <div class="callbody" id="callbody" hidden>
    <button class="callmic" id="callmic">اتكلم</button>
    <p class="calltext" id="calltext">اسألني أي حاجة في النحو… «جمع كتاب» مثلًا.</p>
  </div>
  <p class="callnote">الرن والرد والكلام بصوت مُعْرِب بيشتغلوا بدون إنترنت. إنما سؤالك بصوتك محتاج إنترنت في المتصفح.</p>
  <div class="callbtns">
    <button class="answer" id="answerbtn">رد</button>
    <button class="decline" id="declinebtn">رفض</button>
  </div>
</div>
<footer>© جمال أيمن — ٠١٠٩٠٢٠١٥١٣</footer>

<script>
__ENGINE__
</script>
<script>
var CHIPS = ['جمع كتاب','معنى عنكبوت','كلمات فيها علم','كلمات حرف الكاف','حروف الجر','حروف العطف','الضمائر','حول الخبر لشبه جملة','المبني للمجهول','حول للمجهول: كتب الطالب الدرس','التصغير','صغر: رجل','الوزن الصرفي','تحضير درس','سورة الإخلاص','أركان الإسلام','العلوم الشرعية','كلمات ملهاش جمع',
             'كلمات منهج ٣','كلمات منهج ٦',
             'قواعد النحو','قواعد الصرف','البلاغة','أدب ونصوص','التجويد','أبيات شعر',
             'إعراب: حضر الطالبان','إعراب: لم يذهب علي',
             'معنى التاء المربوطة','مراجعة','مراجعة التجويد'];
var chips = document.getElementById('chips');
(function(){
  var b = document.createElement('button');
  b.className = 'chip'; b.textContent = 'مسح';
  b.onclick = function(){
    document.getElementById('q').value = '';
    document.getElementById('out').innerHTML = '';
    lastResult = null;
    document.getElementById('q').focus();
  };
  chips.appendChild(b);
})();
loadPack();
CHIPS.forEach(function(c){
  var b = document.createElement('button');
  b.className = 'chip'; b.textContent = c;
  b.onclick = function(){ document.getElementById('q').value = c; run(); };
  chips.appendChild(b);
});

function esc(s){ return String(s==null?'':s).replace(/[&<>]/g, function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;'}[c];}); }

var lastResult = null;

function plain(r){
  var parts = [];
  if(r.title) parts.push(r.title);
  r.sections.forEach(function(sec){
    if(sec.h) parts.push(sec.h);
    sec.items.forEach(function(it){
      if(it.type === 'card'){
        parts.push(it.word);
        it.lines.forEach(function(l){ parts.push(l.k + ': ' + l.v); });
      } else if(it.type === 'row'){ parts.push(it.a + '، ' + it.b + '، ' + it.c); }
      else if(it.type === 'li'){ parts.push(it.a + '، ' + it.b + '، ' + it.c); }
      else if(it.type === 'answer'){ parts.push(it.a + ': ' + it.b + (it.c ? '، ' + it.c : '')); }
      else { parts.push(it.text); }
    });
  });
  return parts.join('. ');
}

function speak(){
  if(!('speechSynthesis' in window)){ setNote('القراءة الصوتية مش مدعومة في المتصفح ده.'); return; }
  var t = lastResult ? plain(lastResult) : '';
  if(!t) return;
  window.speechSynthesis.cancel();
  var u = new SpeechSynthesisUtterance(t);
  u.lang = 'ar-EG'; u.rate = 0.95;
  var vs = window.speechSynthesis.getVoices().filter(function(v){ return /ar/i.test(v.lang); });
  if(vs.length) u.voice = vs[0];
  window.speechSynthesis.speak(u);
}

function stopSpeak(){ if('speechSynthesis' in window) window.speechSynthesis.cancel(); }

function setNote(t){ document.getElementById('micnote').textContent = t; }

function render(r){
  lastResult = r;
  var h = '';
  r.sections.forEach(function(sec){
    h += '<div class="card">';
    h += '<div class="cardhead"><h2>' + esc(r.title) + '</h2>' +
         '<button class="spk" onclick="speak()">اسمع</button>' +
         '<button class="spk" onclick="stopSpeak()">وقف</button></div>';
    if(sec.h) h += '<div class="hint" style="margin:0 0 8px">' + esc(sec.h) + '</div>';
    sec.items.forEach(function(it){
      if(it.type === 'card'){
        h += '<div class="wtitle">' + esc(it.word) + '</div>';
        it.lines.forEach(function(l){
          h += '<div class="kv"><div class="k">' + esc(l.k) + '</div><div class="v">' + esc(l.v) + '</div></div>';
        });
      } else if(it.type === 'row'){
        h += '<div class="row"><div class="a">' + esc(it.a) + '</div><div class="b">' + esc(it.b) + '</div><div class="c">' + esc(it.c) + '</div></div>';
      } else if(it.type === 'li'){
        h += '<div class="li"><div class="lw">' + esc(it.a) + '</div><div class="lm">' + esc(it.b) + '</div><div class="lc">' + esc(it.c) + '</div>' +
             (it.why ? '<div class="lwhy">ليه؟ ' + esc(it.why) + '</div>' : '') + '</div>';
      } else if(it.type === 'answer'){
        h += '<div class="ans">' + esc(it.b) + '</div>';
        h += '<div class="ansub">' + esc(it.a) + (it.c ? ' — ' + esc(it.c) : '') + '</div>';
      } else if(it.type === 'html'){
        h += it.html;
      } else {
        h += '<div class="txt">' + esc(it.text) + '</div>';
      }
    });
    h += '</div>';
  });
  document.getElementById('out').innerHTML = h;
}

function run(){
  var q = document.getElementById('q').value;
  render(answer(q));
  var out = document.getElementById('out');
  if(out && out.scrollIntoView) try{ out.scrollIntoView({behavior:'smooth', block:'start'}); }catch(e){}
}

document.getElementById('go').onclick = run;
document.getElementById('q').addEventListener('keydown', function(e){ if(e.key === 'Enter') run(); });

document.getElementById('tg').onclick = function(){
  document.body.classList.toggle('dark');
  this.textContent = document.body.classList.contains('dark') ? 'فاتح' : 'داكن';
};

// إدخال صوتي: متصفح كروم، ومحتاج إنترنت
(function(){
  var mic = document.getElementById('mic');
  var NV = window.MuaribVoice;
  if(NV && typeof NV.start === 'function'){
    window.__muaribVoice = function(said){
      mic.classList.remove('live');
      document.getElementById('q').value = said;
      run();
      setNote('الصوت شغال بدون إنترنت على الموبايل. الرد الصوتي كمان بدون إنترنت لو صوت عربي متثبت.');
    };
    window.__muaribVoiceState = function(st){ if(st === 'listening'){ mic.classList.add('live'); setNote('بسمعك…'); } };
    window.__muaribVoiceErr = function(code){
      mic.classList.remove('live');
      setNote('مش قدرت أسمع (' + code + '). لو الموبايل مفيهوش حزمة عربي للتعرف على الكلام بدون إنترنت، نزّلها من إعدادات جوجل ← الصوت.');
    };
    var note = document.getElementById('micnote');
    if(note) note.textContent = 'الصوت شغال من غير إنترنت لو الموبايل فيه حزمة عربي للتعرف على الكلام. الرد الصوتي شغال بدون إنترنت لو صوت عربي متثبت.';
  }
  mic.onclick = function(){
    if(NV && typeof NV.start === 'function'){
      mic.classList.add('live');
      setNote('بسمعك…');
      try { NV.start(); } catch(e){ mic.classList.remove('live'); setNote('الصوت مش شغال على الجهاز ده.'); }
      return;
    }
    var SR = window.SpeechRecognition || window.webkitSpeechRecognition;
    if(!SR){ setNote('الإدخال بالصوت مش متاح في المتصفح ده. استخدم Chrome، وهو محتاج إنترنت كمان.'); return; }
    try{
      var r = new SR();
      r.lang = 'ar-EG'; r.interimResults = false; r.maxAlternatives = 1;
      mic.classList.add('live');
      setNote('بسمعك… (الإدخال بالصوت محتاج إنترنت)');
      r.onresult = function(e){
        mic.classList.remove('live');
        document.getElementById('q').value = e.results[0][0].transcript;
        run();
        setNote('الإدخال بالصوت محتاج إنترنت. الرد الصوتي بيشتغل من غير إنترنت.');
      };
      r.onerror = function(){ mic.classList.remove('live'); setNote('مش قدرت أسمع. الإدخال بالصوت محتاج إنترنت وميكروفون مسموح له.'); };
      r.onend = function(){ mic.classList.remove('live'); };
      r.start();
    }catch(err){
      mic.classList.remove('live');
      setNote('الإدخال بالصوت مش شغال هنا. جرّب تفتح الملف في Chrome.');
    }
  };
})();

// للاختبار السريع: #q=...&dark
(function(){
  var h = decodeURIComponent(location.hash.slice(1));
  if(h.indexOf('call') >= 0){ setTimeout(function(){ var cb=document.getElementById('callbtn'); if(cb && cb.onclick) cb.onclick(); }, 30); }
  if(h.indexOf('dark') >= 0){ document.body.classList.add('dark'); document.getElementById('tg').textContent = 'فاتح'; }
  var m = h.match(/q=([^&]*)/);
  if(m){ document.getElementById('q').value = m[1]; run(); }
})();

function speakText(t){
  if(!('speechSynthesis' in window) || !t) return;
  window.speechSynthesis.cancel();
  var u = new SpeechSynthesisUtterance(t);
  u.lang = 'ar-EG'; u.rate = 0.95;
  var vs = window.speechSynthesis.getVoices().filter(function(v){ return /ar/i.test(v.lang); });
  if(vs.length) u.voice = vs[0];
  window.speechSynthesis.speak(u);
}

// مكالمة داخل الصفحة: رن + اهتزاز + رد + عداد + كلام بصوت
(function(){
  var scr=document.getElementById('callscreen'), st=document.getElementById('callstatus');
  var ac=null, ringT=null, vibT=null, tick=null, secs=0;
  function mmss(n){ return ('0'+Math.floor(n/60)).slice(-2)+':'+('0'+(n%60)).slice(-2); }
  function stopRing(){
    if(ringT){ clearInterval(ringT); ringT=null; }
    if(vibT){ clearInterval(vibT); vibT=null; }
    if(navigator.vibrate) navigator.vibrate(0);
    if(ac){ try{ ac.close(); }catch(e){} ac=null; }
  }
  function ring(){
    try{
      var C=window.AudioContext||window.webkitAudioContext; ac=new C();
      var burst=function(){
        [0,0.45].forEach(function(off,i){
          var o=ac.createOscillator(), g=ac.createGain();
          o.type='sine'; o.frequency.value = i ? 480 : 440;
          o.connect(g); g.connect(ac.destination);
          var t=ac.currentTime+off;
          g.gain.setValueAtTime(0.0001,t);
          g.gain.exponentialRampToValueAtTime(0.22,t+0.03);
          g.gain.exponentialRampToValueAtTime(0.0001,t+0.38);
          o.start(t); o.stop(t+0.4);
        });
      };
      burst(); ringT=setInterval(burst,1800);
    }catch(e){}
    if(navigator.vibrate){
      var b=function(){ navigator.vibrate([500,400,500]); };
      b(); vibT=setInterval(b,1800);
    }
  }
  document.getElementById('callbtn').onclick=function(){
    scr.hidden=false; secs=0;
    document.getElementById('calltop').textContent='مكالمة واردة';
    document.getElementById('callbody').hidden=true;
    document.getElementById('answerbtn').hidden=false;
    document.getElementById('declinebtn').textContent='رفض';
    st.textContent='بيتصل بيك…';
    ring();
  };
  document.getElementById('answerbtn').onclick=function(){
    stopRing();
    document.getElementById('calltop').textContent='مكالمة جارية';
    document.getElementById('callbody').hidden=false;
    document.getElementById('answerbtn').hidden=true;
    document.getElementById('declinebtn').textContent='اقفل';
    secs=0; st.textContent='00:00';
    tick=setInterval(function(){ secs++; st.textContent=mmss(secs); },1000);
    speakText('ألو، معاك مُعْرِب. اسأل وأنا أجاوبك.');
  };
  document.getElementById('declinebtn').onclick=function(){
    stopRing();
    if(tick){ clearInterval(tick); tick=null; }
    if('speechSynthesis' in window) window.speechSynthesis.cancel();
    scr.hidden=true;
  };
  document.getElementById('callmic').onclick=function(){
    var SR = window.SpeechRecognition || window.webkitSpeechRecognition;
    if(!SR){ document.getElementById('calltext').textContent='الإدخال بالصوت مش متاح هنا. محتاج Chrome وإنترنت.'; return; }
    try{
      var r=new SR(); r.lang='ar-EG'; r.interimResults=false; r.maxAlternatives=1;
      document.getElementById('calltext').textContent='بسمعك… (محتاج إنترنت)';
      r.onresult=function(e){
        var said=e.results[0][0].transcript;
        var out=answer(said);
        document.getElementById('calltext').textContent=said+' → '+plain(out).slice(0,140);
        speakText(plain(out));
      };
      r.onerror=function(){ document.getElementById('calltext').textContent='مش قدرت أسمع. محتاج إنترنت وميكروفون مسموح له.'; };
      r.start();
    }catch(err){ document.getElementById('calltext').textContent='الإدخال بالصوت مش شغال هنا.'; }
  };
})();
</script>
</body>
</html>
"""

out = tpl.replace('__ENGINE__', engine)
io.open('/downloads/muarib2/index.html', 'w', encoding='utf-8').write(out)
print('built', len(out))
