/* Fern intro: Overgrowth. Usage: FernIntro.start({ onReveal: fn }) — see README. */
(function(g){
'use strict';
var onReveal=function(){};
var D=document.documentElement,$=function(s){return document.querySelector(s)};
var intro=$('#intro'),cvV=$('#vines'),cvW=$('#words'),cvL=$('#liquid'),cV=cvV.getContext('2d'),cW=cvW.getContext('2d'),cL=cvL.getContext('2d');
var tmpA=document.createElement('canvas'),tmpB=document.createElement('canvas'),src=document.createElement('canvas'),cA=tmpA.getContext('2d'),cB=tmpB.getContext('2d'),cS=src.getContext('2d');
var RM=D.classList.contains('rm'),W=0,H=0,dpr=1;
/* WebGL path for the liquid words: one full-screen 2D shader pass (no 3D). Falls back to canvas slices. */
var cvG=$('#wordsgl'),gl=null,GP=null,GU={},GT=null;
try{gl=cvG.getContext('webgl',{premultipliedAlpha:true,alpha:true,antialias:false,failIfMajorPerformanceCaveat:true});}catch(e){gl=null}
/* software WebGL (no graphics chip) is slower than canvas slices: use the fallback there */
if(gl){try{var dbg=gl.getExtension('WEBGL_debug_renderer_info'),rn=dbg?gl.getParameter(dbg.UNMASKED_RENDERER_WEBGL):'';if(/swiftshader|llvmpipe|software|basic render/i.test(rn))gl=null}catch(e){}}
window.__fernGL=!!gl;
if(gl){(function(){
  var vs='attribute vec2 p;varying vec2 v;void main(){v=p*.5+.5;v.y=1.-v.y;gl_Position=vec4(p,0.,1.);}';
  var fs='precision mediump float;varying vec2 v;uniform sampler2D tx;uniform vec2 res;uniform float amp,t,blur,alpha,rise,pe,wipe,soft;uniform vec2 ptr;'+
   'vec2 disp(vec2 px){float dx=amp*(.7*sin(px.y*.045+t*5.2)+.3*sin(px.y*.013-t*3.1));float pr=exp(-pow((px.y-ptr.y)/90.,2.))*pe;dx+=pr*sin(px.y*.018+t*1.8)*5.;'+
   'float q=exp(-pow((px.x-ptr.x)/120.,2.))*pe;float dy=amp*.55*sin(px.x*.021+t*4.1)+amp*.25*sin(px.x*.057-t*2.3)+q*2.5*sin(t*1.5+px.x*.012)+rise;return vec2(dx,dy);}'+
   'void main(){vec2 px=v*res;vec2 s=(px-disp(px))/res;vec4 c=texture2D(tx,s);'+
   'if(blur>.2){vec2 o=vec2(blur)/res;c=c*.2+.1*(texture2D(tx,s+vec2(o.x,0.))+texture2D(tx,s-vec2(o.x,0.))+texture2D(tx,s+vec2(0.,o.y))+texture2D(tx,s-vec2(0.,o.y)))+.1*(texture2D(tx,s+o)+texture2D(tx,s-o)+texture2D(tx,s+vec2(o.x,-o.y))+texture2D(tx,s+vec2(-o.x,o.y)));}'+
   'float wx=px.x+22.*sin(px.y*.031)+10.*sin(px.y*.083);gl_FragColor=c*alpha*smoothstep(wipe-soft,wipe+soft,wx);}';
  function sh(type,src){var o=gl.createShader(type);gl.shaderSource(o,src);gl.compileShader(o);if(!gl.getShaderParameter(o,gl.COMPILE_STATUS))throw new Error(gl.getShaderInfoLog(o));return o}
  try{GP=gl.createProgram();gl.attachShader(GP,sh(gl.VERTEX_SHADER,vs));gl.attachShader(GP,sh(gl.FRAGMENT_SHADER,fs));gl.linkProgram(GP);gl.useProgram(GP);
    var b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,1,-1,-1,1,1,1]),gl.STATIC_DRAW);
    var loc=gl.getAttribLocation(GP,'p');gl.enableVertexAttribArray(loc);gl.vertexAttribPointer(loc,2,gl.FLOAT,false,0,0);
    ['tx','res','amp','t','blur','alpha','rise','pe','ptr','wipe','soft'].forEach(function(n){GU[n]=gl.getUniformLocation(GP,n)});
    GT=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,GT);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.LINEAR);
    gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,true);
  }catch(e){gl=null}
})()}
function glUpload(){if(!gl)return;gl.bindTexture(gl.TEXTURE_2D,GT);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,src)}
function glDraw(amp,alpha,blur,rise,t){gl.viewport(0,0,cvG.width,cvG.height);gl.disable(gl.SCISSOR_TEST);gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT);
  /* shade only around the words */
  var m=amp+blur*2+Math.abs(rise)+40+ptrE*30,x0=Math.max(0,box.l-m),x1=Math.min(W,box.r+m),y0=Math.max(0,box.top-m),y1=Math.min(H,box.bot+m);
  gl.enable(gl.SCISSOR_TEST);gl.scissor(Math.floor(x0*dpr),Math.floor((H-y1)*dpr),Math.ceil((x1-x0)*dpr),Math.ceil((y1-y0)*dpr));
  gl.uniform2f(GU.res,W,H);gl.uniform1f(GU.amp,amp);gl.uniform1f(GU.t,t);gl.uniform1f(GU.blur,blur);gl.uniform1f(GU.alpha,alpha);gl.uniform1f(GU.rise,rise);gl.uniform1f(GU.pe,ptrE);gl.uniform2f(GU.ptr,ptrX,ptrY);gl.uniform1i(GU.tx,0);gl.uniform1f(GU.wipe,wipe);gl.uniform1f(GU.soft,SOFT);
  gl.drawArrays(gl.TRIANGLE_STRIP,0,4)}
function glClear(){if(gl){gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT)}}
function cv(n){return getComputedStyle(D).getPropertyValue(n).trim()}
function cl(v,a,b){return v<a?a:v>b?b:v}
function eo(t){t=cl(t,0,1);return 1-Math.pow(1-t,3)}
function eio(t){t=cl(t,0,1);return t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2}
function ei(t){t=cl(t,0,1);return t*t*t}
function rnd(s){return function(){s=(s*16807)%2147483647;return (s-1)/2147483646}}

/* ---------- Phrases: big type, one emphasised word each (Inter Light Italic, fern green) ---------- */
var PH=[[['Clear',0],['software',1],['wins',0]],
        [['when',0],['strategy,',1],['engineering,',0],['and',0],['execution',0]],
        [['stay',0],['aligned',1],['from',0],['the',0],['first',0],['requirement',0]],
        [['to',0],['the',0],['final',0],['release.',1]]];
var T_IN=600,T_HOLD=300,T_OUT=480,STEP=T_IN+T_HOLD+T_OUT,T0_WORDS=350;
var T_RISE_AT=T0_WORDS+STEP*PH.length+80,T_RISE=950,T_MARK=900,T_DRAIN=1100;

/* ---------- Vines: fern tendrils that grow in from the edges ---------- */
var vines=[];
function makeVines(){
  vines=[];var R=rnd(7),n=W<700?6:8,diag=Math.hypot(W,H);
  var seeds=[[0,.18,.25],[0,.45,.05],[0,.78,-.35],[1,.12,Math.PI-.3],[1,.62,Math.PI+.25],[.22,1,-Math.PI/2+.25],[.74,1,-Math.PI/2-.3],[.5,0,Math.PI/2+.2]];
  for(var i=0;i<n;i++){var sd=seeds[i],x=sd[0]*W,y=sd[1]*H,a=sd[2],L=diag*(.42+R()*.22),N=Math.round(L/4),pts=[x,y];
    var f1=1.5+R()*2,f2=3+R()*3,p1=R()*6,p2=R()*6,amp=.9+R()*.6,curl=(R()<.5?-1:1);
    for(var k=1;k<=N;k++){var s=k/N;
      a+=(Math.sin(s*f1*6.283+p1)*.022+Math.sin(s*f2*6.283+p2)*.012)*amp;
      if(s>.86)a+=curl*.11*Math.pow((s-.86)/.14,2.2); /* the tip rolls into a fiddlehead */
      x+=Math.cos(a)*4;y+=Math.sin(a)*4;pts.push(x,y)}
    var leaves=[];for(var j=8;j<N*.86;j+=Math.round(6+R()*3)){var big=(1-j/N*.6)*(W<700?.8:1);leaves.push({k:j,side:(leaves.length%2?1:-1),len:(16+R()*16)*big,wid:.26+R()*.1,curl:R()<.08,sori:R()<.22})}
    vines.push({pts:pts,N:N,leaves:leaves,delay:i*90+R()*160,dur:3200+R()*900,w:W<700?1.1:1.4,alpha:.7+R()*.3})}
}
function drawVines(t,col){
  cV.setTransform(dpr,0,0,dpr,0,0);cV.clearRect(0,0,W,H);cV.lineCap='round';cV.lineJoin='round';cV.strokeStyle=col;cV.fillStyle=col;
  for(var i=0;i<vines.length;i++){var v=vines[i],g=eo((t-v.delay)/v.dur);if(g<=0)continue;
    var m=Math.max(1,Math.floor(v.N*g)),P=v.pts;
    cV.globalAlpha=v.alpha;cV.lineWidth=v.w*1.3;cV.beginPath();cV.moveTo(P[0],P[1]);
    for(var k=1;k<=m;k++)cV.lineTo(P[k*2],P[k*2+1]);cV.stroke();
    cV.lineWidth=v.w*.9;
    for(var j=0;j<v.leaves.length;j++){var lf=v.leaves[j],age=(m-lf.k)/18;if(age<=0)break;var o=eo(age),kk=lf.k,
      px=P[kk*2],py=P[kk*2+1],ta=Math.atan2(P[kk*2+3]-py,P[kk*2+2]-px),la=ta+lf.side*(1.15-.45*o),len=lf.len*o,ca=Math.cos(la),sa=Math.sin(la),nx=-sa,ny=ca,wd=len*lf.wid;
      cV.globalAlpha=v.alpha*o;
      if(lf.curl){ /* a small side fiddlehead */
        cV.beginPath();cV.moveTo(px,py);for(var u=0;u<=26;u++){var rr=len*.38*(1-u/30),aa=la+lf.side*u*.32;cV.lineTo(px+ca*len*.55+Math.cos(aa)*rr,py+sa*len*.55+Math.sin(aa)*rr)}cV.stroke();continue}
      /* a tapered fern leaflet, filled, with its midrib */
      var ex=px+ca*len,ey=py+sa*len,mx=px+ca*len*.45,my=py+sa*len*.45,bend=lf.side*len*.12;
      cV.globalAlpha=v.alpha*o*.22;cV.beginPath();cV.moveTo(px,py);
      cV.quadraticCurveTo(mx+nx*(wd+bend),my+ny*(wd+bend),ex+nx*bend*.3,ey+ny*bend*.3);
      cV.quadraticCurveTo(mx-nx*(wd-bend),my-ny*(wd-bend),px,py);cV.fill();
      cV.globalAlpha=v.alpha*o;cV.stroke();
      cV.globalAlpha=v.alpha*o*.8;cV.beginPath();cV.moveTo(px,py);cV.quadraticCurveTo(mx+nx*bend,my+ny*bend,ex+nx*bend*.3,ey+ny*bend*.3);cV.stroke();
      if(lf.sori&&o>.6){cV.globalAlpha=v.alpha*(o-.6)/.4;for(var q=0;q<3;q++){var ss2=.35+q*.18;cV.beginPath();cV.arc(px+ca*len*ss2+nx*wd*.35,py+sa*len*ss2+ny*wd*.35,1.6,0,6.283);cV.fill()}}
    }
    /* the growing tip: a little fiddlehead coil riding the end */
    if(g<1){var tx=P[m*2],ty=P[m*2+1],ta2=Math.atan2(ty-P[(m-1)*2+1],tx-P[(m-1)*2]);cV.globalAlpha=v.alpha;cV.beginPath();
      for(var u=0;u<=24;u++){var r=5.5*(1-u/26),aa=ta2+u*.42;var X=tx+Math.cos(aa)*r-Math.cos(ta2)*5.5*.0,Y=ty+Math.sin(aa)*r;u?cV.lineTo(X,Y):cV.moveTo(X,Y)}cV.stroke()}
  }
  cV.globalAlpha=1;
}

/* ---------- Liquid type: render the phrase crisp, then wobble it row by row and column by column ---------- */
var layout=[],fs=0,ptrY=-1e4,ptrX=-1e4,ptrE=0,lastPX=0,lastPY=0,ptrTX=-1e4,ptrTY=-1e4,ptrTE=0;
function layoutPhrases(){
  fs=Math.min(W*(W<700?.115:.082),H*.15);var lh=fs*1.02,maxW=W-2*Math.max(20,Math.min(56,W*.04))-(W<700?0:W*.04);
  layout=PH.map(function(ph){var lines=[[]],x=0;ph.forEach(function(w){cS.font=(w[1]?'italic 300 ':'500 ')+fs+'px Inter';if(cS.letterSpacing!==undefined)cS.letterSpacing=(-.04*fs)+'px';var ww=cS.measureText(w[0]).width,sp=fs*.2;
      if(x>0&&x+ww>maxW){lines.push([]);x=0}lines[lines.length-1].push({t:w[0],e:w[1],x:x,w:ww});x+=ww+sp});
    lines=lines.map(function(l){var last=l[l.length-1];return {words:l,w:last.x+last.w}});return {lines:lines,lh:lh,h:lines.length*lh}});
}
function renderPhrase(i){var L=layout[i];var ink=cv('--ink'),acc=cv('--accent');
  cS.setTransform(dpr,0,0,dpr,0,0);cS.clearRect(0,0,W,H);cS.textBaseline='alphabetic';
  var top=H/2-L.h/2+fs*.06;
  L.lines.forEach(function(ln,li){var x0=(W-ln.w)/2,y=top+li*L.lh+fs*.8;ln.words.forEach(function(w){cS.font=(w.e?'italic 300 ':'500 ')+fs+'px Inter';cS.fillStyle=w.e?acc:ink;
    if(cS.letterSpacing!==undefined)cS.letterSpacing=(-.04*fs)+'px';cS.fillText(w.t,x0+w.x,y)})});
  var mw=0;L.lines.forEach(function(l){mw=Math.max(mw,l.w)});return {top:top-fs*.2,bot:top+L.h+fs*.25,l:(W-mw)/2-fs*.3,r:(W+mw)/2+fs*.3};
}
var cur=-1,box=null;
/* ---------- Spores: each phrase leaves like fern spores on a breeze ---------- */
var cvP=$('#spores'),cP=cvP.getContext('2d'),SOFT=46,wipe=-1e5,seeds=[],flights=[],released=-1,rd=document.createElement('canvas'),cR=rd.getContext('2d',{willReadFrequently:true});
function sampleSeeds(b){
  seeds=[];var x0=Math.max(0,Math.floor(b.l*dpr)),y0=Math.max(0,Math.floor(b.top*dpr)),w=Math.min(src.width-x0,Math.ceil((b.r-b.l)*dpr)),h=Math.min(src.height-y0,Math.ceil((b.bot-b.top)*dpr));
  if(w<1||h<1)return;
  rd.width=w;rd.height=h;cR.drawImage(src,x0,y0,w,h,0,0,w,h);
  var d=cR.getImageData(0,0,w,h).data,st=Math.max(2,Math.round((W<700?4:5)*dpr)),R=rnd(11+cur);
  for(var y=0;y<h;y+=st)for(var x=0;x<w;x+=st){if(d[(y*w+x)*4+3]<120||R()>.55)continue;
    seeds.push({x:(x0+x)/dpr,y:(y0+y)/dpr,vx:50+R()*190,vy:-(25+R()*130),life:650+R()*750,r:.8+R()*1.5,ph:R()*6.283,spin:(R()-.5)*7,leaf:R()<.045,len:8+R()*9,j:R()*70})}
}
function wipeAt(k){return box.l-SOFT-40+(box.r-box.l+2*SOFT+80)*k}
function release(t0out){
  var span=box.r-box.l+2*SOFT+80;
  flights.push({list:seeds.map(function(p){var f=cl((p.x+22*Math.sin(p.y*.031)+10*Math.sin(p.y*.083)-(box.l-SOFT-40))/span,0,1),
    k=f<.5?Math.cbrt(f/4):1-Math.cbrt(2*(1-f))/2;p.b=t0out+k*T_OUT+p.j;return p}),end:t0out+T_OUT+1500});
}
function drawSpores(t){
  cP.setTransform(dpr,0,0,dpr,0,0);cP.clearRect(0,0,W,H);
  flights=flights.filter(function(f){return t<f.end});
  if(!flights.length)return;
  var acc=cv('--accent');cP.fillStyle=acc;cP.strokeStyle=acc;cP.lineWidth=.9;cP.lineCap='round';
  for(var n=0;n<flights.length;n++){var L=flights[n].list;for(var i=0;i<L.length;i++){var p=L[i],a=t-p.b;if(a<0||a>p.life)continue;
    var u=a/p.life,e=1-Math.pow(1-u,2),sec=p.life/1000,
      x=p.x+p.vx*sec*e+Math.sin(p.ph+u*5)*14*u,y=p.y+p.vy*sec*e+Math.cos(p.ph+u*4)*18*u,
      o=Math.min(1,a/70)*Math.pow(1-u,1.6);
    cP.globalAlpha=o*.9;
    if(p.leaf){var l=p.len*(1-u*.35);cP.save();cP.translate(x,y);cP.rotate(p.ph+p.spin*u);cP.scale(1,.35+.65*Math.abs(Math.cos(p.ph+u*6)));
      cP.beginPath();cP.moveTo(-l/2,0);cP.quadraticCurveTo(0,-l*.38,l/2,0);cP.quadraticCurveTo(0,l*.38,-l/2,0);
      cP.globalAlpha=o*.28;cP.fill();cP.globalAlpha=o;cP.stroke();cP.beginPath();cP.moveTo(-l/2,0);cP.lineTo(l/2,0);cP.stroke();cP.restore()}
    else{cP.beginPath();cP.arc(x,y,p.r*(1-u*.5),0,6.283);cP.fill()}
  }}
  cP.globalAlpha=1;
}
function liquid(amp,alpha,blur,rise,t){
  if(gl){glDraw(amp,alpha,blur,rise,t);return}
  if(wipe<-9e4&&amp<4&&ptrE<.04&&blur<.2&&Math.abs(rise)<.5){cW.setTransform(1,0,0,1,0,0);cW.clearRect(0,0,cvW.width,cvW.height);cW.globalAlpha=alpha;cW.drawImage(src,0,0);cW.globalAlpha=1;return}
  /* rows: horizontal waves, stronger near the pointer */
  cA.setTransform(1,0,0,1,0,0);cA.clearRect(0,0,tmpA.width,tmpA.height);
  var y0=Math.max(0,Math.floor((box.top-60)*dpr)),y1=Math.min(src.height,Math.ceil((box.bot+60)*dpr)),rh=Math.max(3,Math.round(3*dpr));
  var bx0=Math.max(0,Math.floor((box.l-80)*dpr)),bx1=Math.min(src.width,Math.ceil((box.r+80)*dpr)),bw=bx1-bx0;
  for(var y=y0;y<y1;y+=rh){var yy=y/dpr,p=Math.exp(-Math.pow((yy-ptrY)/(fs*.6),2))*ptrE,
      dx=(amp*(Math.sin(yy*.045+t*5.2)*.7+Math.sin(yy*.013-t*3.1)*.3)+p*Math.sin(yy*.018+t*1.8)*5)*dpr;
    cA.drawImage(src,bx0,y,bw,rh,bx0+dx,y,bw,rh)}
  /* columns: vertical drip */
  cB.setTransform(1,0,0,1,0,0);var py0=Math.max(0,y0-200*dpr),py1=Math.min(tmpB.height,y1+200*dpr);cB.clearRect(bx0-100*dpr,py0,bw+200*dpr,py1-py0);
  var cw=Math.max(6,Math.round(6*dpr));
  for(var x=Math.max(0,bx0-60*dpr);x<Math.min(tmpA.width,bx1+60*dpr);x+=cw){var xx=x/dpr,q=Math.exp(-Math.pow((xx-ptrX)/(fs*.8),2))*ptrE,
      dy=(amp*.55*Math.sin(xx*.021+t*4.1)+amp*.25*Math.sin(xx*.057-t*2.3)+q*2.5*Math.sin(t*1.5+xx*.012))*dpr+rise*dpr;
    cB.drawImage(tmpA,x,y0,cw,y1-y0,x,y0+dy,cw,y1-y0)}
  cW.setTransform(1,0,0,1,0,0);cW.clearRect(0,0,cvW.width,cvW.height);
  var rx=Math.max(0,bx0-120*dpr),rw=Math.min(tmpB.width,bx1+120*dpr)-rx;
  cW.globalAlpha=alpha;cW.filter=blur>.2?'blur('+(blur*dpr).toFixed(1)+'px)':'none';cW.drawImage(tmpB,rx,py0,rw,py1-py0,rx,py0,rw,py1-py0);cW.filter='none';cW.globalAlpha=1;
  if(wipe>-9e4){var gr=cW.createLinearGradient((wipe-SOFT)*dpr,0,(wipe+SOFT)*dpr,0);gr.addColorStop(0,'rgba(0,0,0,1)');gr.addColorStop(1,'rgba(0,0,0,0)');
    cW.globalCompositeOperation='destination-out';cW.fillStyle=gr;cW.fillRect(0,0,Math.max(0,(wipe+SOFT)*dpr),cvW.height);cW.globalCompositeOperation='source-over'}
}

/* ---------- The liquid fill: fern green rises with a wavy surface, holds the mark, then drains up ---------- */
function wave(x,t,a){return Math.sin(x*.006+t*2.4)*a+Math.sin(x*.017-t*3.3)*a*.45+Math.sin(x*.041+t*5.1)*a*.18}
function drawLiquid(mode,k,t,markA,markRise,markAmp){
  cL.setTransform(dpr,0,0,dpr,0,0);cL.clearRect(0,0,W,H);cL.fillStyle=cv('--liquid');
  var amp=Math.min(70,H*.09)*(mode==='rise'?Math.sin(Math.PI*cl(k,0,1))*1.1+.15:mode==='drain'?Math.sin(Math.PI*cl(k,0,1))*1.1+.15:0);
  cL.beginPath();
  if(mode==='rise'){var lvl=H+amp+40-(H+2*amp+80)*eio(k);cL.moveTo(0,H);for(var x=0;x<W;x+=12)cL.lineTo(x,lvl+wave(x,t,amp));cL.lineTo(W+2,lvl+wave(W,t,amp));cL.lineTo(W+2,H);}
  else if(mode==='hold'){cL.rect(0,0,W,H)}
  else{var e=H+amp+40-(H+2*amp+80)*eio(k);cL.moveTo(0,0);for(var x2=0;x2<W;x2+=12)cL.lineTo(x2,e+wave(x2,t+1.7,amp));cL.lineTo(W+2,e+wave(W,t+1.7,amp));cL.lineTo(W+2,0);}
  cL.closePath();cL.fill();
  if(markA>0){ /* the mark: "fern." huge, in the liquid's ink colour */
    var size=Math.min(W*.3,H*.34);cL.save();cL.globalAlpha=markA;cL.fillStyle=cv('--liquid-ink');cL.font='500 '+size+'px Inter';
    if(cL.letterSpacing!==undefined)cL.letterSpacing=(-.06*size)+'px';cL.textAlign='center';cL.textBaseline='middle';
    if(markAmp>.5){ /* wobble the mark with slices too */
      var mw=Math.ceil(W*dpr),mh=Math.ceil(size*1.6*dpr);if(tmpA.width<mw)tmpA.width=mw;
      cA.setTransform(1,0,0,1,0,0);cA.clearRect(0,0,tmpA.width,mh);cA.fillStyle=cL.fillStyle;cA.font='500 '+(size*dpr)+'px Inter';if(cA.letterSpacing!==undefined)cA.letterSpacing=(-.06*size*dpr)+'px';
      cA.textAlign='center';cA.textBaseline='middle';cA.fillText('fern.',mw/2,mh/2);
      var top=H/2-size*.8+markRise;for(var y=0;y<mh;y+=Math.round(2*dpr)){var yy=y/dpr,dx=markAmp*Math.sin(yy*.05+t*6);cL.drawImage(tmpA,0,y,mw,2*dpr,dx,top+yy,W,2)}
    }else cL.fillText('fern.',W/2,H/2+markRise);
    cL.restore()}
}

/* ---------- Timeline ---------- */
var t0=0,raf=0,state='words',stT=0,done=false,skipBtn=$('#skip');
function size(){dpr=Math.min(2,devicePixelRatio||1);W=innerWidth;H=innerHeight;[cvV,cvW,cvG,cvP,cvL,src,tmpA,tmpB].forEach(function(c){c.width=Math.round(W*dpr);c.height=Math.round(H*dpr)});makeVines();layoutPhrases();cur=-1}
addEventListener('pointermove',function(e){if(!D.classList.contains('intro-on'))return;var v=Math.hypot(e.clientX-lastPX,e.clientY-lastPY);lastPX=e.clientX;lastPY=e.clientY;ptrTX=e.clientX;ptrTY=e.clientY;if(ptrX<-9e3){ptrX=ptrTX;ptrY=ptrTY}ptrTE=Math.min(1,ptrTE+v/400)},{passive:true});
function frame(now){
  var t=now-t0,ts=now/1000;ptrTE*=.97;ptrE+=(ptrTE-ptrE)*.06;ptrX+=(ptrTX-ptrX)*.08;ptrY+=(ptrTY-ptrY)*.08;
  if(state!=='drain'&&state!=='hold'){var vc=cv('--accent');drawVines(t,vc)}
  if(state==='words'||state==='rise')drawSpores(t);
  if(state==='words'){
    var tw=t-T0_WORDS,i=Math.floor(tw/STEP),lt=tw-i*STEP;
    if(tw<0||i>=PH.length){cW.clearRect(0,0,cvW.width,cvW.height);glClear()}
    else{if(i!==cur){cur=i;box=renderPhrase(i);glUpload();sampleSeeds(box);released=-1}
      var amp,al,bl,ri;wipe=-1e5;
      if(lt<T_IN){var e=eo(lt/T_IN);amp=fs*.55*(1-e)*(1-e);al=e;bl=10*(1-e);ri=fs*.35*(1-e)}
      else if(lt<T_IN+T_HOLD){amp=0;al=1;bl=0;ri=0}
      else{var k0=cl((lt-T_IN-T_HOLD)/T_OUT,0,1);wipe=wipeAt(eio(k0));amp=fs*.07*k0;al=1;bl=2.5*k0;ri=-fs*.06*k0;
        if(released!==i){released=i;release(t-(lt-T_IN-T_HOLD))}}
      liquid(amp,al,bl,ri,ts)}
    if(t>900)skipBtn.classList.add('show');
    if(t>=T_RISE_AT)go('rise',now);
  }else if(state==='rise'){var k=(now-stT)/T_RISE;cW.clearRect(0,0,cvW.width,cvW.height);glClear();drawLiquid('rise',k,ts,0,0,0);if(k>=1){go('hold',now);intro.style.visibility='hidden'}}
  else if(state==='hold'){var k2=(now-stT)/T_MARK,e2=eo(k2);drawLiquid('hold',0,ts,e2,(1-e2)*H*.06,22*(1-e2)*(1-e2));if(k2>=1){go('drain',now);D.classList.remove('intro-on');onReveal()}}
  else if(state==='drain'){var k3=(now-stT)/T_DRAIN,x3=ei(cl(k3*1.6,0,1));drawLiquid('drain',k3,ts,1-x3,-H*.12*x3,30*x3);if(k3>=1){finish();return}}
  raf=requestAnimationFrame(frame);
}
function go(s,now){state=s;stT=now;if(s==='rise'){cvL.style.display='block'}}
function finish(){done=true;cancelAnimationFrame(raf);cvL.style.display='none';intro.style.display='none';intro.style.visibility='';D.classList.remove('intro-on');onReveal();removeEventListener('keydown',key)}
function skip(){if(state==='words'){go('rise',performance.now())}}
function key(e){if(e.key==='Escape'||e.key==='Enter'||e.key===' '){e.preventDefault();skip()}}
function start(){
  cancelAnimationFrame(raf);done=false;state='words';cur=-1;ptrE=ptrTE=0;flights=[];wipe=-1e5;
  intro.style.display='';intro.style.visibility='';cvL.style.display='none';D.classList.add('intro-on');skipBtn.classList.remove('show');
  size();addEventListener('keydown',key);
  if(RM){skipBtn.classList.add('show');cV.clearRect(0,0,cvV.width,cvV.height);cW.clearRect(0,0,cvW.width,cvW.height);
    setTimeout(function(){intro.animate([{opacity:1},{opacity:0}],{duration:400,fill:'forwards'}).onfinish=function(){finish();intro.getAnimations().forEach(function(a){a.cancel()})}},1600);return}
  t0=performance.now();raf=requestAnimationFrame(frame);
}
skipBtn.addEventListener('click',function(e){e.stopPropagation();skip()});
intro.addEventListener('click',function(){if(performance.now()-t0>600)skip()});
function nudge(){if(D.classList.contains('intro-on')&&!RM&&t0&&performance.now()-t0>600)skip()}
addEventListener('wheel',function(e){if(e.deltaY>4)nudge()},{passive:true});
var touchY=null;
addEventListener('touchstart',function(e){touchY=e.touches[0].clientY},{passive:true});
addEventListener('touchmove',function(e){if(touchY!==null&&touchY-e.touches[0].clientY>30)nudge()},{passive:true});
addEventListener('resize',function(){if(D.classList.contains('intro-on')&&state==='words'){size()}});
/* When to play: once per session, and not again within 2 hours. ?intro=1 forces it, ?intro=0 skips it. */
function shouldPlay(){try{var q=new URLSearchParams(location.search).get('intro');if(q==='1')return true;if(q==='0')return false;
  if(sessionStorage.getItem('fern.intro.seen'))return false;var ts=parseInt(localStorage.getItem('intro:do-not-show:timestamp')||'',10);if(ts&&Date.now()-ts<7200000)return false;}catch(e){}return true}
function remember(){try{sessionStorage.setItem('fern.intro.seen','1');localStorage.setItem('intro:do-not-show:timestamp',String(Date.now()))}catch(e){}}
g.FernIntro={
  shouldPlay:shouldPlay,
  start:function(opts){var fn=(opts&&opts.onReveal)||function(){},called=false;onReveal=function(){if(!called){called=true;fn()}};
    if(!(opts&&opts.force)&&!shouldPlay()){intro.style.display='none';D.classList.remove('intro-on');onReveal();return}
    remember();Promise.all([document.fonts.load('500 40px Inter'),document.fonts.load('italic 300 40px Inter')]).then(start,start)},
  skip:skip
};
})(window);
