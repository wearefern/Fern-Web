"""Builds the sub-pages (insights, posts, contact, products, 404) from the finished index.html,
so they share the homepage's CSS, header, menu, theme and footer. Run by build.py."""
import html, pathlib, re, shutil

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE.parent
REPO = OUT.parent.parent
CONTENT = REPO / 'src' / 'lib' / 'content'
PUBLIC = REPO / 'public'
home = (OUT / 'index.html').read_text(encoding='utf-8')


def between(s, start, end):
    a = s.index(start)
    return s[a:s.index(end, a)]


# ---------- shell, cut out of the homepage ----------
head = home[:home.index('<body>')].replace('var show=true;', 'var show=false;')
head = re.sub(r'<meta name="claude:search"[^>]*>\n?', '', head)
top = between(home, '<a class="skip-link"', '<main id="main">')
footer = between(home, '<footer class="ft" id="ft">', '</footer>') + '</footer>'


def relink(s):
    for a, b in (('href="#services"', 'href="/#services"'), ('href="#process"', 'href="/#process"'),
                 ('href="#insights"', 'href="/insights"'), ('href="#top"', 'href="/"')):
        s = s.replace(a, b)
    return s


top, footer = relink(top), relink(footer)

lenis = between(home, '<script>/* Lenis', '</script>') + '</script>'
fernjs_start = home.index('<script>', home.index('<script>/* Lenis') + 10)
fernjs = home[fernjs_start:home.index('</script>', fernjs_start)] + '</script>'
app = home[home.index("(function(){\n'use strict';\nvar R="):]
js = (app[:app.index('/* ---------- Word split')]
      + between(app, '/* ---------- Word split', '/* Scroll-scrubbed statement')
      + between(app, '/* ---------- Smooth scroll', 'var onair=')
      + between(app, '/* ---------- Video buttons', '/* ---------- Colours read from tokens')
      + between(app, '/* ---------- Footer dot wordmark', '/* ---------- Layout cache')
      + r'''
/* ---------- Flower rope: the intro's fern vine, with small blossoms ---------- */
var FV=(function(){
  function rnd(s){return function(){s=(s*16807)%2147483647;return (s-1)/2147483646}}
  function eo(t){t=clamp(t,0,1);return 1-Math.pow(1-t,3)}
  function make(L,seed,o){
    var R=rnd(seed),N=Math.max(6,Math.round(L/4)),x=0,y=0,a=0,pts=[0,0],f1=2+R()*2,f2=5+R()*3,p1=R()*6,p2=R()*6;
    for(var k=1;k<=N;k++){var s=k/N;
      a+=Math.sin(s*f1*6.283+p1)*.05+Math.sin(s*f2*6.283+p2)*.025-(y/o.h)*.05-a*.07;
      if(s>.94)a-=.2*Math.pow((s-.94)/.06,2); /* the tip rolls into a fiddlehead */
      x+=Math.cos(a)*4;y+=Math.sin(a)*4;pts.push(x,y)}
    var lv=[];for(var j=5;j<N*.94;j+=Math.round(5+R()*4))lv.push({k:j,side:lv.length%2?1:-1,len:(8+R()*9)*o.scale,wid:.28+R()*.1,curl:R()<.06,flower:R()<o.flowers});
    return {pts:pts,N:N,lv:lv};
  }
  function draw(c,v,g,col,w){
    var P=v.pts,m=Math.max(1,Math.floor(v.N*g));
    c.lineCap='round';c.lineJoin='round';c.strokeStyle=col;c.fillStyle=col;
    c.globalAlpha=.9;c.lineWidth=w*1.25;c.beginPath();c.moveTo(P[0],P[1]);for(var k=1;k<=m;k++)c.lineTo(P[k*2],P[k*2+1]);c.stroke();
    c.lineWidth=w*.85;
    for(var j=0;j<v.lv.length;j++){var lf=v.lv[j],age=(m-lf.k)/14;if(age<=0)break;
      var o=eo(age),kk=lf.k,px=P[kk*2],py=P[kk*2+1],ta=Math.atan2(P[kk*2+3]-py,P[kk*2+2]-px),la=ta+lf.side*(1.2-.5*o),
          len=lf.len*o,ca=Math.cos(la),sa=Math.sin(la),nx=-sa,ny=ca,wd=len*lf.wid;
      if(lf.flower){ /* a small blossom on a short stalk */
        var fx=px+ca*len*.75,fy=py+sa*len*.75,r=3.4*o;
        c.globalAlpha=.8*o;c.beginPath();c.moveTo(px,py);c.lineTo(fx,fy);c.stroke();
        c.globalAlpha=.3*o;for(var q=0;q<5;q++){var qa=la+q*1.2566;c.beginPath();c.ellipse(fx+Math.cos(qa)*r,fy+Math.sin(qa)*r,r,r*.58,qa,0,6.283);c.fill()}
        c.globalAlpha=o;c.beginPath();c.arc(fx,fy,1.1+o*.5,0,6.283);c.fill();continue}
      c.globalAlpha=.9*o;
      if(lf.curl){c.beginPath();c.moveTo(px,py);for(var u=0;u<=26;u++){var rr=len*.38*(1-u/30),aa=la+lf.side*u*.32;c.lineTo(px+ca*len*.55+Math.cos(aa)*rr,py+sa*len*.55+Math.sin(aa)*rr)}c.stroke();continue}
      var ex=px+ca*len,ey=py+sa*len,mx=px+ca*len*.45,my=py+sa*len*.45,bend=lf.side*len*.12;
      c.globalAlpha=.2*o;c.beginPath();c.moveTo(px,py);
      c.quadraticCurveTo(mx+nx*(wd+bend),my+ny*(wd+bend),ex+nx*bend*.3,ey+ny*bend*.3);
      c.quadraticCurveTo(mx-nx*(wd-bend),my-ny*(wd-bend),px,py);c.fill();
      c.globalAlpha=.9*o;c.stroke();
    }
    if(g<1){var tx=P[m*2],ty=P[m*2+1],t2=Math.atan2(ty-P[(m-1)*2+1],tx-P[(m-1)*2]);c.globalAlpha=.9;c.beginPath();
      for(var u2=0;u2<=24;u2++){var r2=5*(1-u2/26),a2=t2+u2*.42,X=tx+Math.cos(a2)*r2,Y=ty+Math.sin(a2)*r2;u2?c.lineTo(X,Y):c.moveTo(X,Y)}c.stroke()}
    c.globalAlpha=1;
  }
  return {make:make,draw:draw,eo:eo};
})();
var ACC=cssVar('--accent'),items=[];
function fit(cv){var r=cv.getBoundingClientRect(),d=Math.min(window.devicePixelRatio||1,2);cv.width=Math.max(1,Math.round(r.width*d));cv.height=Math.max(1,Math.round(r.height*d));return {w:r.width,h:r.height,d:d,x:cv.getContext('2d')}}

/* ropes under the page headings: grow once, when first seen */
$$('canvas.rope').forEach(function(cv,i){
  var it={cv:cv,g:reduce?1:0,t0:0,seen:reduce,seed:+(cv.getAttribute('data-seed')||7+i)};
  it.size=function(){var f=fit(cv);it.f=f;it.v=FV.make(f.w-16,it.seed,{h:f.h*.16,scale:f.h/56,flowers:.16});it.paint()};
  it.paint=function(){var f=it.f;if(!f||!f.w)return;f.x.setTransform(f.d,0,0,f.d,0,0);f.x.clearRect(0,0,f.w,f.h);f.x.translate(6,f.h/2);FV.draw(f.x,it.v,it.g,ACC,1.1)};
  it.tick=function(now){if(!it.seen||it.g>=1)return;if(!it.t0)it.t0=now;it.g=FV.eo((now-it.t0)/2200);it.paint()};
  items.push(it);
  if(!reduce&&'IntersectionObserver' in window)new IntersectionObserver(function(es,ob){es.forEach(function(e){if(e.isIntersecting){it.seen=true;ob.disconnect()}})},{rootMargin:'0px 0px -10% 0px'}).observe(cv);
  else it.seen=true;
});

/* the reading vine: grows down the margin as the article is read */
var side=$('#sideVine'),art=$('.prose');
if(side&&art){
  var sv={g:reduce?1:0,target:0};
  sv.size=function(){var f=fit(side);sv.f=f;sv.v=FV.make(f.h-24,23,{h:20,scale:1.15,flowers:.2});sv.paint()};
  sv.paint=function(){var f=sv.f;if(!f||!f.w)return;f.x.setTransform(f.d,0,0,f.d,0,0);f.x.clearRect(0,0,f.w,f.h);f.x.translate(f.w/2,8);f.x.rotate(Math.PI/2);FV.draw(f.x,sv.v,Math.max(.012,sv.g),ACC,1.15)};
  sv.tick=function(){
    var r=art.getBoundingClientRect(),vh=window.innerHeight;
    sv.target=reduce?1:clamp((vh*.75-r.top)/Math.max(1,r.height),0,1);
    var d=sv.target-sv.g;if(Math.abs(d)>.0005){sv.g+=d*.12;sv.paint()}
    side.style.opacity=clamp((r.bottom-vh*.25)/(vh*.35),0,1).toFixed(3);
  };
  items.push(sv);
}

/* fiddlehead that unfurls above a short page's heading */
$$('canvas.frond').forEach(function(cv){
  var it={t0:0,p:reduce?1:0};
  it.size=function(){it.f=fit(cv);it.paint()};
  it.paint=function(){var f=it.f;if(!f||!f.w)return;f.x.setTransform(f.d,0,0,f.d,0,0);f.x.clearRect(0,0,f.w,f.h);
    FernUnfurl.draw(f.x,{x:f.w*.5,y:f.h-2,len:f.h*.9,p:it.p,color:ACC,line:1.2,pinnae:14,plen:.5,pinnules:true})};
  it.tick=function(now){if(it.p>=1)return;if(!it.t0)it.t0=now+250;it.p=FV.eo((now-it.t0)/2600);it.paint()};
  items.push(it);
});

function colors(){ACC=cssVar('--accent')}
function redrawAll(){wDraw();items.forEach(function(it){it.paint()})}
var hdProg=$('#hdProg'),ftEl=$('#ft');
function frame(now){
  if(lenis)lenis.raf(now);
  var y=window.scrollY;
  hd.classList.toggle('is-scrolled',y>8);
  hd.classList.toggle('on-dark',ftEl.getBoundingClientRect().top<(window.innerWidth<768?60:68));
  hdProg.style.transform='scaleX('+clamp(y/Math.max(1,R.scrollHeight-window.innerHeight),0,1).toFixed(4)+')';
  for(var i=0;i<items.length;i++)items[i].tick(now);
  requestAnimationFrame(frame);
}
function sizeAll(){items.forEach(function(it){it.size()})}
var rzT=0;window.addEventListener('resize',function(){clearTimeout(rzT);rzT=setTimeout(function(){wBuild();sizeAll()},140)});
function boot(){wBuild();sizeAll();requestAnimationFrame(frame)}
if(document.fonts&&document.fonts.ready){document.fonts.ready.then(function(){return document.fonts.load('800 200px "Albert Sans"')}).then(boot,boot)}else boot();

/* insights filter */
var chips=$$('[data-filter]');
chips.forEach(function(c){c.addEventListener('click',function(){
  var k=c.getAttribute('data-filter');
  chips.forEach(function(o){o.setAttribute('aria-pressed',o===c)});
  $$('[data-kind]').forEach(function(p){p.hidden=k!=='all'&&p.getAttribute('data-kind')!==k});
})});
})();
''')

CSS = r'''<style>
/* ---------- Sub-pages ---------- */
.ft{margin-top:0}
.pg{padding:calc(var(--hd) + 48px) 0 104px}
@media (min-width:768px){.pg{padding-top:calc(var(--hd) + 80px);padding-bottom:136px}}
.hd-nav .nl[aria-current] .nl-t{color:var(--accent)}
.rope{display:block;width:100%;height:56px}
.ph{display:flex;flex-direction:column;gap:20px}
@media (min-width:1024px){.ph--row{flex-direction:row;align-items:flex-end;justify-content:space-between;gap:var(--gap)}}
.ph .sec-s{max-width:34em}
.ph-rope{margin:28px 0 36px}

/* filter chips */
.chips{display:flex;flex-wrap:wrap;gap:8px}
.chip{min-height:44px;padding:0 20px;border-radius:999px;box-shadow:inset 0 0 0 1px var(--line);font:500 14px/1 var(--font-sans);color:var(--text);cursor:pointer;transition:background .3s var(--ease),color .3s var(--ease),box-shadow .3s var(--ease)}
.chip:hover{color:var(--accent);box-shadow:inset 0 0 0 1px var(--accent)}
.chip[aria-pressed="true"]{background:var(--accent);color:var(--accent-ink);box-shadow:none}

/* cards */
.cards{display:grid;grid-template-columns:minmax(0,1fr);gap:20px}
@media (min-width:700px){.cards{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (min-width:1100px){.cards--3{grid-template-columns:repeat(3,minmax(0,1fr))}}
.card[hidden]{display:none}
.card{position:relative;display:flex;flex-direction:column;min-width:0;border-radius:24px;background:var(--surface);overflow:hidden;isolation:isolate;
  transition:transform .7s var(--expo),box-shadow .7s var(--expo),background .4s var(--ease)}
.card:hover{transform:translate3d(0,-4px,0);box-shadow:0 28px 48px -32px rgba(0,0,0,.28)}
html.dark .card:hover{box-shadow:0 28px 48px -28px rgba(0,0,0,.7)}
.card-m{position:relative;overflow:hidden;aspect-ratio:16/10;background:#f5f5f5}
.card-m img{position:absolute;inset:0;display:block;width:100%;height:100%;object-fit:contain;transition:transform 1.1s var(--expo)}
.card:hover .card-m img{transform:scale(1.04)}
.card-b{display:flex;flex:1;flex-direction:column;gap:12px;padding:28px 28px 30px}
.card-k{font:500 12px/1 var(--font-body);letter-spacing:.14em;text-transform:uppercase;color:var(--accent)}
.card-t{font:500 clamp(20px,1.6vw,23px)/1.3 var(--font-sans);letter-spacing:-.022em;color:var(--ink);text-wrap:balance}
.card-d{font:400 15px/1.6 var(--font-body);color:var(--muted);display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:2;overflow:hidden}
.card-f{display:flex;align-items:center;justify-content:space-between;gap:12px;margin-top:auto;padding-top:14px;font:500 13px/1.4 var(--font-body);color:var(--hint)}
.card-a{display:grid;place-items:center;flex:none;width:36px;height:36px;border-radius:50%;box-shadow:inset 0 0 0 1px var(--line);color:var(--accent);transition:background .4s var(--ease),color .4s var(--ease),box-shadow .4s var(--ease),transform .6s var(--expo)}
.card:hover .card-a{background:var(--accent);color:var(--accent-ink);box-shadow:none;transform:translateX(2px)}
.card--f{margin-bottom:20px}
@media (min-width:900px){
  .card--f{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr)}
  .card--f .card-m{aspect-ratio:auto;min-height:380px}
  .card--f .card-b{padding:44px 44px 40px;gap:16px}
  .card--f .card-t{font-size:clamp(26px,2.4vw,34px);letter-spacing:-.03em}
  .card--f .card-d{-webkit-line-clamp:4;font-size:16px}
}

/* article */
.art{max-width:calc(720px + 2 * var(--pad));margin-inline:auto;padding-inline:var(--pad)}
.art-back{display:inline-flex;align-items:center;gap:10px;min-height:44px;font:500 14px/1 var(--font-sans);color:var(--accent)}
.art-back span{transition:transform .5s var(--expo)}
.art-back:hover span{transform:translateX(-4px)}
.art-k{margin:32px 0 16px;font:500 12px/1 var(--font-body);letter-spacing:.14em;text-transform:uppercase;color:var(--accent)}
.art-t{font:500 clamp(32px,4vw,48px)/1.12 var(--font-sans);letter-spacing:-.035em;color:var(--ink);text-wrap:balance}
.art-m{margin-top:20px;font:500 14px/1.5 var(--font-body);color:var(--hint)}
.art-hero{display:block;width:100%;height:auto;aspect-ratio:16/9;object-fit:cover;margin-top:8px;border-radius:24px;background:#f5f5f5}
.side-vine{position:fixed;z-index:1;top:calc(var(--hd) + 24px);height:calc(100vh - var(--hd) - 56px);width:56px;left:calc(50% - 360px - 112px);pointer-events:none;display:none}
@media (min-width:1180px){.side-vine{display:block}}
.prose{padding-top:48px;font:400 17px/1.75 var(--font-body);color:var(--text);overflow-wrap:break-word}
.prose>*+*{margin-top:22px}
.prose h2{margin-top:56px;font:500 clamp(24px,2.4vw,30px)/1.25 var(--font-sans);letter-spacing:-.028em;color:var(--ink);text-wrap:balance}
.prose h3{margin-top:40px;font:500 20px/1.35 var(--font-sans);letter-spacing:-.02em;color:var(--ink)}
.prose>:first-child{margin-top:0}
.prose a{color:var(--accent);text-decoration:underline;text-underline-offset:3px;text-decoration-thickness:1px}
.prose strong{font-weight:600;color:var(--ink)}
.prose ul{list-style:none;padding:0}
.prose li{position:relative;padding-left:24px}
.prose li+li{margin-top:8px}
.prose li::before{content:"";position:absolute;left:4px;top:.78em;width:6px;height:6px;border-radius:50%;background:var(--accent)}
.prose h3+ul.links,.prose h2+ul.links{margin-top:16px}
.prose ul.links{display:grid;grid-template-columns:minmax(0,1fr);gap:8px}
@media (min-width:640px){.prose ul.links{grid-template-columns:repeat(2,minmax(0,1fr))}}
.prose ul.links li{padding:0;margin:0}
.prose ul.links li::before{display:none}
.prose ul.links a{display:flex;align-items:center;justify-content:space-between;gap:12px;height:100%;min-height:56px;padding:14px 18px;border-radius:14px;background:var(--surface);
  font:500 15px/1.4 var(--font-sans);color:var(--ink);text-decoration:none;transition:background .35s var(--ease),color .35s var(--ease)}
.prose ul.links a::after{content:"↗";flex:none;color:var(--accent);transition:transform .5s var(--expo)}
.prose ul.links a:hover{background:var(--tint);color:var(--accent)}
.prose ul.links a:hover::after{transform:translate(2px,-2px)}
.prose code{font:400 .88em/1.6 ui-monospace,SFMono-Regular,Consolas,monospace;background:var(--surface);border-radius:6px;padding:.12em .35em}
.prose pre{overflow-x:auto;padding:24px;border-radius:18px;background:var(--surface);font-size:14px;line-height:1.65;tab-size:2}
.prose pre code{background:none;padding:0;font-size:inherit}
.prose img,.prose video{display:block;width:100%;height:auto;border-radius:18px;background:var(--surface)}
.prose iframe{display:block;width:100%;aspect-ratio:16/9;border:0;border-radius:18px;background:var(--surface)}
.prose figure{margin-top:32px;margin-bottom:8px}
.prose figcaption{margin-top:12px;font:400 14px/1.5 var(--font-body);color:var(--hint);text-align:center}
.prose aside{padding:20px 24px;border-radius:18px;background:var(--tint);font-size:16px}
.fig{scroll-margin-top:calc(var(--hd) + 24px)}
.more{margin-top:88px}
.more-h{display:flex;align-items:baseline;justify-content:space-between;gap:20px;margin-bottom:24px}
.more-h h2{font:italic 300 clamp(32px,3.4vw,44px)/1 var(--font-sans);letter-spacing:-.04em;color:var(--ink)}
.more-h a{font:500 14px/1 var(--font-sans);color:var(--accent)}

/* closing card, shared by the article end and the contact page */
.cta{display:flex;flex-direction:column;align-items:flex-start;gap:16px;margin-top:20px;padding:44px;border-radius:24px;background:var(--tint)}
@media (min-width:900px){.cta{flex-direction:row;align-items:center;justify-content:space-between}}
.cta h3{font:500 clamp(24px,2.4vw,32px)/1.2 var(--font-sans);letter-spacing:-.03em;color:var(--ink)}
.cta p{margin-top:8px;font:400 16px/1.6 var(--font-body);color:var(--muted)}
@media (max-width:639px){.cta{padding:32px 24px}}

/* contact */
.ct{display:grid;grid-template-columns:minmax(0,1fr);gap:40px}
@media (min-width:1024px){.ct{grid-template-columns:minmax(0,4fr) minmax(0,7fr);gap:var(--gap)}.ct .ph{position:sticky;top:calc(var(--hd) + 40px);align-self:start}}
.ct-mail{display:flex;flex-direction:column;gap:6px;margin-top:8px;padding:22px 24px;border-radius:18px;background:var(--surface);font:500 12px/1 var(--font-body);letter-spacing:.14em;text-transform:uppercase;color:var(--hint)}
.ct-mail a{font:500 18px/1.3 var(--font-sans);letter-spacing:-.01em;text-transform:none;color:var(--ink);transition:color .3s var(--ease)}
.ct-mail a:hover{color:var(--accent)}
.frm{display:grid;grid-template-columns:minmax(0,1fr);gap:20px;padding:40px;border-radius:24px;background:var(--surface)}
@media (min-width:700px){.frm{grid-template-columns:repeat(2,minmax(0,1fr))}.fld--w{grid-column:1/-1}}
@media (max-width:639px){.frm{padding:24px 20px}}
.fld{display:flex;flex-direction:column;gap:10px;font:500 14px/1 var(--font-body);color:var(--ink)}
.fld input,.fld textarea{width:100%;min-height:56px;padding:16px 18px;border:0;border-radius:14px;background:var(--bg);box-shadow:inset 0 0 0 1px var(--line);font:400 16px/1.5 var(--font-body);color:var(--ink);outline:none;transition:box-shadow .3s var(--ease)}
.fld textarea{min-height:168px;resize:vertical}
.fld input:hover,.fld textarea:hover{box-shadow:inset 0 0 0 1px var(--control)}
.fld input:focus,.fld textarea:focus{box-shadow:inset 0 0 0 1.5px var(--accent)}
.fld ::placeholder{color:var(--hint)}
.frm .btn{grid-column:1/-1;justify-self:start;margin-top:4px}

/* contact: message planted */
.swap{display:grid}
.swap>span{grid-area:1/1;display:inline-flex;align-items:center;justify-content:center;gap:8px;transition:opacity .4s var(--ease),transform .8s var(--expo),filter .4s var(--ease)}
.sw-b{opacity:0;transform:translate3d(0,12px,0);filter:blur(4px)}
.sent .sw-a{opacity:0;transform:translate3d(0,-12px,0);filter:blur(4px)}
.sent .sw-b{opacity:1;transform:none;filter:none}
.frm .btn.sent{background:var(--accent);color:var(--accent-ink)}
.seed path{stroke-dasharray:14;stroke-dashoffset:14;transition:stroke-dashoffset .7s var(--expo)}
.sent .seed-s{stroke-dashoffset:0;transition-delay:.25s}
.sent .seed-l{stroke-dashoffset:0;transition-delay:.5s}
.sent .seed-r{stroke-dashoffset:0;transition-delay:.65s}
.frm-note{grid-column:1/-1;min-height:1.5em;font:500 15px/1.5 var(--font-body);color:var(--accent);opacity:0;transform:translate3d(0,6px,0);transition:opacity .5s var(--ease) .5s,transform .8s var(--expo) .5s}
.frm-note.on{opacity:1;transform:none}
.grass{position:fixed;z-index:5;left:0;bottom:0;width:100%;height:170px;pointer-events:none}

/* short pages: products, 404 */
.solo{display:flex;flex-direction:column;align-items:center;text-align:center;gap:20px;min-height:calc(100svh - var(--hd) - 260px);justify-content:center}
.solo .sec-s{margin-inline:auto}
.solo .frond{width:120px;height:150px}
.solo .rope{max-width:420px;margin:4px 0}
.solo-b{display:flex;flex-wrap:wrap;justify-content:center;gap:12px}
</style>
'''


def page(path, title, desc, main, current=None):
    t = top
    if current:
        t = t.replace(f'class="nl" href="{current}"', f'class="nl" aria-current="page" href="{current}"')
        t = t.replace(f'class="nl nl--pill" href="{current}"', f'class="nl nl--pill" aria-current="page" href="{current}"')
    h = re.sub(r'<title>.*?</title>', f'<title>{html.escape(title)}</title>', head, flags=re.S)
    h = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m[1] + html.escape(desc), h)
    h = h.replace('</head>', CSS + '</head>')
    doc = (h + '<body>\n<canvas id="liquid" aria-hidden="true"></canvas>\n' + t + '<main id="main">\n' + main + '\n</main>\n'
           + footer + '\n' + lenis + '\n' + fernjs + '\n<script>\n' + js + '</script>\n</body>\n</html>\n')
    f = OUT / path
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(doc, encoding='utf-8')


# ---------- the small markdown subset the posts use ----------
def inline(s):
    codes = []
    def keep(m):
        codes.append('<code>' + html.escape(m[1], quote=False) + '</code>')
        return f'\x00{len(codes) - 1}\x00'
    s = re.sub(r'`([^`]+)`', keep, s)
    s = re.sub(r"<MdxFigLink id='(\d+)'\s*/>", r'[Fig. \1](#fig-\1)', s)
    s = html.escape(s, quote=False)
    def link(m):
        href = m[2].replace('/blog/', '/insights/')
        ext = ' target="_blank" rel="noopener"' if href.startswith('http') else ''
        return f'<a href="{html.escape(href)}"{ext}>{m[1]}</a>'
    s = re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', link, s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'(?<![\w/])_([^_]+)_(?!\w)', r'<em>\1</em>', s)
    return re.sub(r'\x00(\d+)\x00', lambda m: codes[int(m[1])], s)


def attr(tag, name):
    m = re.search(name + r"""=(?:'([^']*)'|"([^"]*)"|\{(\d+)\})""", tag)
    return next(g for g in m.groups() if g is not None) if m else ''


def md(src):
    out, lines, i = [], src.split('\n'), 0
    while i < len(lines):
        st = lines[i].strip()
        if not st:
            i += 1
        elif st.startswith('```'):
            j = i + 1
            while not lines[j].strip().startswith('```'):
                j += 1
            out.append('<pre data-lenis-prevent-horizontal><code>' + html.escape('\n'.join(lines[i + 1:j]).replace('\t', '  '), quote=False) + '</code></pre>')
            i = j + 1
        elif st.startswith('<MdxAside'):
            j = i
            while '</MdxAside>' not in lines[j]:
                j += 1
            out.append('<aside>' + inline(' '.join(x.strip() for x in lines[i + 1:j])) + '</aside>')
            i = j + 1
        elif st.startswith('<MdxFig '):
            j = i
            while '</MdxFig>' not in lines[j]:
                j += 1
            n, cap = attr(st, 'id'), attr(st, 'caption')
            out.append(f'<figure class="fig" id="fig-{n}">' + md('\n'.join(lines[i + 1:j])) + f'<figcaption>Fig. {n}. {html.escape(cap)}</figcaption></figure>')
            i = j + 1
        elif st.startswith('<Mdx'):
            j = i
            while '/>' not in lines[j]:
                j += 1
            tag = ' '.join(lines[i:j + 1])
            s, title, cap = attr(tag, 'src'), html.escape(attr(tag, 'title') or attr(tag, 'alt')), attr(tag, 'caption')
            if st.startswith('<MdxVideoPlayer'):
                body = f'<video src="{s}" controls muted loop playsinline preload="metadata" aria-label="{title}"></video>'
            elif st.startswith('<MdxImage'):
                body = f'<img src="{s}" alt="{title}" width="{attr(tag, "width")}" height="{attr(tag, "height")}" loading="lazy">'
            else:
                body = f'<iframe src="{html.escape(s)}" title="{title}" loading="lazy" allowfullscreen></iframe>'
            out.append('<figure>' + body + (f'<figcaption>{html.escape(cap)}</figcaption>' if cap else '') + '</figure>')
            i = j + 1
        elif re.match(r'#{2,3} ', st):
            n = len(st.split(' ')[0])
            out.append(f'<h{n}>{inline(st[n + 1:].rstrip(":"))}</h{n}>')
            i += 1
        elif st.startswith('- '):
            items = []
            while i < len(lines) and lines[i].strip().startswith('- '):
                items.append(lines[i].strip()[2:])
                i += 1
            only_links = all(re.fullmatch(r'\[[^\]]+\]\([^)\s]+\)', x) for x in items)
            out.append(('<ul class="links">' if only_links else '<ul>') + ''.join('<li>' + inline(x) + '</li>' for x in items) + '</ul>')
        else:
            p = []
            while i < len(lines) and lines[i].strip() and not re.match(r'(#{2,3} |- |```|<Mdx)', lines[i].strip()):
                p.append(lines[i].strip())
                i += 1
            out.append('<p>' + inline(' '.join(p)) + '</p>')
    return '\n'.join(out)


ARROW = '<span class="card-a" aria-hidden="true"><svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M2 7h10M8 3l4 4-4 4"/></svg></span>'


def card(p, cls='', d=0):
    return f'''<a class="card rv {cls}" style="--d:{d}" data-kind="{p['kind']}" href="/insights/{p['slug']}">
        <div class="card-m"><img src="{p['thumbnail']}" alt="" loading="lazy"></div>
        <div class="card-b"><p class="card-k">{p['kind']}</p><h3 class="card-t">{html.escape(p['title'].rstrip('.'))}</h3>
        <p class="card-d">{html.escape(p['description'])}</p><p class="card-f"><span>{p['date']} · {p['mins']} min read</span>{ARROW}</p></div>
      </a>'''


CTA = '''<div class="cta rv"><div><h3>Have a project in mind?</h3><p>Tell us what you’re building and where you want it to go.</p></div>
      <a class="btn btn--solid" href="/contact" data-video>Get in touch</a></div>'''

posts = []
SLUGS = [('articles', 'Article', 'optimizing-your-react-application-for-the-inp'),
         ('talks', 'Talk', 'rethinking-ui-building-strategies-sfi-2024'),
         ('talks', 'Talk', 'animating-the-ui-with-performance-in-mind'),
         ('talks', 'Talk', 'animating-the-web-sfi-2023')]
for folder, kind, slug in SLUGS:
    raw = (CONTENT / folder / f'{slug}.mdx').read_text(encoding='utf-8').replace('\r\n', '\n')
    _, fm, body = raw.split('---\n', 2)
    meta = {m[1]: m[2].strip().strip("'") for m in re.finditer(r'^(\w+):[ ]*(.+)$', fm, re.M)}
    meta['tags'] = re.findall(r'^\s+- (.+)$', fm, re.M)
    meta['body'] = body
    meta['mins'] = max(1, round(len(body.split()) / 220))
    posts.append(dict(meta, kind=kind, slug=slug, cover=len(posts)))

for n, p in enumerate(posts):
    others = [posts[(n + k) % len(posts)] for k in (1, 2)]
    tags = ' · '.join(html.escape(t) for t in p['tags'])
    page(f'insights/{p["slug"]}/index.html', p['title'].rstrip('.') + ' | Fern', p['description'], f'''
  <canvas class="side-vine" id="sideVine" aria-hidden="true"></canvas>
  <div class="pg">
    <article class="art">
      <a class="art-back rv" href="/insights"><span aria-hidden="true">←</span>All insights</a>
      <p class="art-k rv" style="--d:80">{p['kind']}</p>
      <h1 class="art-t" data-split>{html.escape(p['title'])}</h1>
      <p class="art-m rv" style="--d:240">{p['date']} · {p['mins']} min read · {tags}</p>
      <canvas class="rope ph-rope" data-seed="{11 + n}" aria-hidden="true"></canvas>
      <img class="art-hero rv" style="--d:300" src="{p['thumbnail']}" alt="">
      <div class="prose">{md(p['body'])}</div>
    </article>
    <section class="wrap more" aria-labelledby="more-t">
      <div class="more-h rv"><h2 id="more-t">Keep reading</h2><a href="/insights">All insights</a></div>
      <div class="cards">{''.join(card(o, d=i * 100) for i, o in enumerate(others))}</div>
      {CTA}
    </section>
  </div>''', current='/insights')

for sub in ('articles/optimizing-react-app-for-inp', 'talks'):
    shutil.copytree(PUBLIC / 'content' / sub, OUT / 'content' / sub, dirs_exist_ok=True)
shutil.copytree(HERE / 'assets' / 'fern-tone' / 'content', OUT / 'content', dirs_exist_ok=True)  # made by source/fern-tone.mjs

page('insights/index.html', 'Insights | Fern', 'Articles and talks from Fern on product engineering, architecture and software delivery.', f'''
  <section class="pg" aria-labelledby="t-page"><div class="wrap">
    <header class="ph ph--row">
      <div class="ph">
        <p class="sec-no rv">§ 03</p>
        <h1 class="sec-t" id="t-page" data-split>Insights</h1>
        <p class="sec-s rv" style="--d:200">Articles, talks and notes on product engineering, architecture, user experience and software delivery.</p>
      </div>
      <div class="chips rv" style="--d:300" role="group" aria-label="Filter insights">
        <button class="chip" type="button" data-filter="all" aria-pressed="true">All</button>
        <button class="chip" type="button" data-filter="Article" aria-pressed="false">Articles</button>
        <button class="chip" type="button" data-filter="Talk" aria-pressed="false">Talks</button>
      </div>
    </header>
    <canvas class="rope ph-rope" data-seed="5" aria-hidden="true"></canvas>
    {card(posts[0], 'card--f')}
    <div class="cards cards--3">{''.join(card(p, d=i * 100) for i, p in enumerate(posts[1:]))}</div>
  </div></section>''', current='/insights')

page('contact/index.html', 'Contact | Fern', 'Got an idea or just want to talk? Contact the Fern team.', '''
  <section class="pg" aria-labelledby="t-page"><div class="wrap ct">
    <header class="ph">
      <p class="sec-no rv">Contact</p>
      <h1 class="sec-t" id="t-page" data-split>Let’s talk</h1>
      <p class="sec-s rv" style="--d:200">Got an idea or just want to talk? Tell us a little about it and we’ll get back to you.</p>
      <canvas class="rope" data-seed="9" aria-hidden="true"></canvas>
      <p class="ct-mail rv" style="--d:300">Email<a href="mailto:hello@wearefern.co">hello@wearefern.co</a></p>
    </header>
    <form class="frm rv" style="--d:150" action="mailto:hello@wearefern.co" method="post" enctype="text/plain">
      <label class="fld">Name<input name="name" autocomplete="name" placeholder="Your name" required></label>
      <label class="fld">Email<input name="email" type="email" autocomplete="email" placeholder="you@company.com" required></label>
      <label class="fld fld--w">Mobile number<input name="mobile" type="tel" autocomplete="tel" placeholder="Optional"></label>
      <label class="fld fld--w">Message<textarea name="brief" placeholder="Tell us what you’re building" required></textarea></label>
      <button class="btn btn--solid" data-video><span class="swap"><span class="sw-a">Send message</span><span class="sw-b" aria-hidden="true"><svg class="seed" viewBox="0 0 16 16" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path class="seed-s" d="M8 14.5V7.5"/><path class="seed-l" d="M8 10C8 7 6 5.5 3 5.5 3 8.3 5.2 10 8 10Z"/><path class="seed-r" d="M8 8c0-3 2-4.5 5-4.5 0 3-2.2 4.5-5 4.5Z"/></svg>Email ready</span></span></button>
      <p class="frm-note" aria-live="polite"></p>
    </form>
  </div></section>''', current='/contact')


page('privacy/index.html', 'Privacy | Fern', 'How the Fern website handles your information.', '''
  <div class="pg">
    <article class="art">
      <p class="art-k rv">Information</p>
      <h1 class="art-t" data-split>Privacy</h1>
      <p class="art-m rv" style="--d:240">Plain and short, like the site.</p>
      <canvas class="rope ph-rope" data-seed="21" aria-hidden="true"></canvas>
      <div class="prose">
        <h2>What this website collects</h2>
        <p>Nothing that identifies you. This site uses no cookies, no analytics and no advertising or tracking scripts.</p>
        <h2>What stays in your browser</h2>
        <p>Two small preferences are saved on your own device and never sent to us: whether you picked the light or dark theme, and whether you have already seen the opening animation. Clearing your browser data removes them.</p>
        <h2>When you contact us</h2>
        <p>The contact form does not send or store anything itself. It opens your own email app with your message ready, and nothing reaches us until you press send there. We use what you email us only to reply to you.</p>
        <h2>Videos and slides</h2>
        <p>Some talk pages include videos from YouTube and slides from Speaker Deck. Those players are run by their own companies and follow their own privacy policies.</p>
        <h2>Hosting</h2>
        <p>The site is hosted on Vercel, which keeps standard server logs to run and protect the service.</p>
        <h2>Questions</h2>
        <p>Email <a href="mailto:hello@wearefern.co">hello@wearefern.co</a> and we will get back to you.</p>
      </div>
    </article>
  </div>''')

def solo(path, title, desc, kicker, h1, text, b1, b2):
    page(path, title, desc, f'''
  <section class="pg"><div class="wrap solo">
    <canvas class="frond" aria-hidden="true"></canvas>
    <p class="sec-no rv">{kicker}</p>
    <h1 class="sec-t" data-split>{h1}</h1>
    <p class="sec-s rv" style="--d:200">{text}</p>
    <canvas class="rope" data-seed="13" aria-hidden="true"></canvas>
    <div class="solo-b rv" style="--d:300">{b1}{b2}</div>
  </div></section>''')


solo('products/index.html', 'Products by Fern', 'Products by Fern are currently in development.', 'In development', 'Products by Fern',
     'Products by Fern are currently in development. We are preparing a premium launch experience.',
     '<a class="btn btn--solid" href="/contact" data-video>Contact Fern</a>', '<a class="btn btn--line" href="/">Back to home</a>')
solo('404.html', 'Page not found | Fern', 'This page is not available yet.', '404', 'Still growing',
     'This page isn’t ready yet. Head back home, or touch some grass while you’re here.',
     '<a class="btn btn--solid" href="/" data-video>Back to home</a>', '<button class="btn btn--line" id="grassBtn" type="button">Touch grass</button>')

print('sub-pages ok:', len(posts), 'posts')
