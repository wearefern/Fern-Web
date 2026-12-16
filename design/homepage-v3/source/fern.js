/* Fern unfurl: a procedural frond that uncoils from a fiddlehead as p goes 0 -> 1.
   FernUnfurl.draw(ctx, o) with o = {x, y: base point in px; len: rachis length at full growth (px); p: 0..1;
   color; line: hairline width (px); pinnae: leaflet count; side: 1 or -1 (which way the coil turns)}
   Returns the leaflet tips [{x,y,op,side}] so callers can hang labels on them. */
(function(g){
'use strict';
function cl(v,a,b){return v<a?a:v>b?b:v}
function ss(t){t=cl(t,0,1);return t*t*(3-2*t)}
function eo(t){t=cl(t,0,1);return 1-Math.pow(1-t,3)}
var E4=Math.exp(4)-1,E35=Math.exp(3.5)-1;

/* Integrate a curve: n segments over length L, curvature k(s) in turns-of-radians per unit fraction */
function walk(x,y,ang,L,n,k,out){
  var ds=1/n;out.length=0;out.push(x,y,ang);
  for(var i=0;i<n;i++){var s=(i+.5)/n;ang+=k(s)*ds;x+=Math.cos(ang)*ds*L;y+=Math.sin(ang)*ds*L;out.push(x,y,ang)}
  return out;
}
var R=[],P=[];

function draw(ctx,o){
  var p=cl(o.p,0,1),side=o.side||1,n=o.n||140,M=o.pinnae==null?22:o.pinnae,lw=o.line||1.2,al=o.alpha==null?1:o.alpha;
  var grow=.56+.44*eo(p),L=o.len*grow;
  /* openness along the stem: a wave that starts at the base and reaches the tip at p = 1 */
  function open(s){return ss((p*1.6-s*.6-.04)/.94)}
  var turns=o.turns||3.4,CM=turns*6.2832/.7/(((E4/4)-1)/E4)*.88;
  function kc(s){var t=cl((s-.3)/.7,0,1);return side*(.5+CM*(Math.exp(4*t)-1)/E4)}
  function kr(s){return side*(-.30+.95*Math.pow(s,5))}
  walk(o.x,o.y,-Math.PI/2+side*(o.tilt||0),L,n,function(s){var w=open(s);return kc(s)*(1-w)+kr(s)*w},R);

  ctx.lineCap='round';ctx.lineJoin='round';ctx.strokeStyle=o.color;
  var tips=[],m=18;
  for(var j=0;j<M;j++){
    var sj=.12+.86*(j/(M-1||1)),idx=Math.min(n,Math.round(sj*n));
    var px=R[idx*3],py=R[idx*3+1],ta=R[idx*3+2];
    var op=ss((open(sj)-.3)/.7),lado=(j%2?1:-1);
    var full=o.len*(o.plen||.40)*Math.pow(1-sj,.8)*(.38+.62*Math.min(1,sj/.28));
    var vis=full*(.16+.84*eo(op))*(.6+.4*grow);
    if(op<=.002){tips.push(null);continue}
    var cdir=-lado; /* leaflets coil back towards the stem */
    walk(px,py,ta+lado*(1.12),vis,m,function(s){var t=cl((s-.1)/.9,0,1);
      var curled=cdir*(.6+26*(Math.exp(3.5*t)-1)/E35),rest=lado*(-.38-.25*s);return curled*(1-op)+rest*op},P);
    ctx.globalAlpha=al*ss(op*3);ctx.lineWidth=lw*.9;
    ctx.beginPath();ctx.moveTo(P[0],P[1]);for(var k=1;k<=m;k++)ctx.lineTo(P[k*3],P[k*3+1]);ctx.stroke();
    var q=ss((op-.45)/.55);
    if(q>0&&o.pinnules!==false){
      ctx.globalAlpha=al*q*.85;ctx.lineWidth=lw*.7;ctx.beginPath();
      for(var k2=2;k2<m-1;k2++){
        var x0=P[k2*3],y0=P[k2*3+1],a0=P[k2*3+2],f=1-k2/m,pl=full*.14*(.3+.7*f)*q;
        for(var sd=-1;sd<=1;sd+=2){var aa=a0+sd*.9;ctx.moveTo(x0,y0);ctx.lineTo(x0+Math.cos(aa)*pl,y0+Math.sin(aa)*pl)}
      }
      ctx.stroke();
    }
    tips.push({x:P[m*3],y:P[m*3+1],op:op,side:lado});
  }
  ctx.globalAlpha=al;ctx.lineWidth=lw*1.4;
  ctx.beginPath();ctx.moveTo(R[0],R[1]);for(var i=1;i<=n;i++)ctx.lineTo(R[i*3],R[i*3+1]);ctx.stroke();
  ctx.globalAlpha=1;
  return tips;
}
g.FernUnfurl={draw:draw};
})(window);
