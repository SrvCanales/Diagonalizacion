import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Diagonalización en R²", page_icon="◫", layout="wide")
st.markdown(
    """<style>
#MainMenu,header,footer{visibility:hidden}
.stApp{background:#12141c}
.block-container{padding:.6rem .8rem 0 .8rem;max-width:1500px}
iframe{border:0;border-radius:14px}
</style>""",
    unsafe_allow_html=True,
)

# Toda la interacción vive en el navegador (canvas + JS) para que sea instantánea.
HTML = r"""
<!DOCTYPE html><html><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<style>
:root{--bg:#12141c;--deep:#0d0f16;--panel:#181b26;--line:#272b3a;--text:#eeeae2;--muted:#8c92a4;--sol:#e8b94e;--p1:#e0674f;--p2:#3fa796;--p3:#8b7fd6;--p4:#d45a94;--p5:#5aa9e6}
*{box-sizing:border-box}
html,body{margin:0;min-height:100%;height:100%;background:var(--bg);color:var(--text);font:14px/1.5 Inter,system-ui,-apple-system,"Segoe UI",sans-serif}
#app{display:grid;grid-template-columns:390px 1fr;height:100vh}
#panel{overflow:auto;padding:18px 18px 28px;background:var(--deep);border-right:1px solid var(--line)}
#stage{position:relative;min-width:0}
#view{position:absolute;inset:0}
canvas{position:absolute;inset:0;width:100%;height:100%}
h1{font-size:17px;margin:0 0 2px;font-weight:650}
h1 span{color:var(--sol)}
.sub{color:var(--muted);font-size:12px;margin-bottom:14px}
h2{font-size:11px;text-transform:uppercase;letter-spacing:1.2px;color:var(--muted);margin:0 0 10px;font-weight:600}
.card{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:14px;margin-bottom:12px}
.mat{position:relative;display:grid;grid-template-columns:1fr 1fr;gap:10px;padding:10px 18px}
.mat:before,.mat:after{content:"";position:absolute;top:0;bottom:0;width:10px;border:2px solid var(--muted)}
.mat:before{left:0;border-right:0;border-radius:7px 0 0 7px}
.mat:after{right:0;border-left:0;border-radius:0 7px 7px 0}
.mat input{width:100%;min-width:0;background:var(--bg);color:var(--text);border:1px solid var(--line);border-radius:9px;padding:9px 4px;text-align:center;font:600 18px ui-monospace,SFMono-Regular,Menlo,monospace;outline:0}
.mat input:focus{border-color:var(--sol);box-shadow:0 0 0 3px rgba(232,185,78,.2)}
.row{display:flex;gap:8px;align-items:center}
button{font:600 13px inherit;font-family:inherit;border-radius:9px;padding:10px 14px;cursor:pointer;border:1px solid var(--line);background:transparent;color:var(--text)}
button:hover:not(:disabled){border-color:var(--muted)}
button:disabled{opacity:.35;cursor:not-allowed}
.pri{background:var(--sol);border-color:var(--sol);color:#12141c}
.pri:hover:not(:disabled){filter:brightness(1.08);border-color:var(--sol)}
.on{border-color:var(--sol);color:var(--sol);background:rgba(232,185,78,.1)}
#st{font-size:12px;color:var(--muted)}
input[type=range]{width:100%;accent-color:var(--sol);margin:12px 0 2px}
.mut,.mut p{color:var(--muted);font-size:12.5px}
p{margin:6px 0}
#vr{font:12px/1.6 ui-monospace,monospace;color:var(--p3);white-space:pre-line;margin-top:6px}
.eq{display:flex;align-items:flex-end;gap:10px;flex-wrap:wrap;justify-content:center;margin:6px 0 10px;font:600 14px ui-monospace,monospace}
.ml{text-align:center;font-size:11px;color:var(--muted);margin-bottom:3px;font-family:Inter,system-ui,sans-serif}
.mm{position:relative;display:inline-grid;grid-template-columns:auto auto;gap:3px 12px;padding:4px 12px;font-size:13px}
.mm:before,.mm:after{content:"";position:absolute;top:0;bottom:0;width:6px;border:1.5px solid var(--muted)}
.mm:before{left:0;border-right:0}.mm:after{right:0;border-left:0}
.mm span{text-align:right}
ul{margin:6px 0;padding:0;list-style:none}
li{border-left:3px solid var(--c);padding-left:9px;margin:4px 0;font-size:13px}
#badge{position:absolute;left:14px;top:12px;font-size:12px;padding:4px 12px;border-radius:20px;border:1px solid var(--line);background:rgba(24,27,38,.88)}
#hint{position:absolute;left:16px;top:46px;color:var(--muted);font-size:12px;pointer-events:none}
.zoom{position:absolute;top:12px;right:12px;display:flex;flex-direction:column;gap:6px}
.zoom button{width:34px;height:34px;padding:0;background:rgba(24,27,38,.85)}
#stepper{display:none;position:absolute;left:14px;right:14px;bottom:14px;max-width:680px;background:rgba(24,27,38,.95);border:1px solid var(--line);border-radius:14px;padding:12px 14px}
.srow{display:flex;align-items:center;gap:16px;flex-wrap:wrap;margin-bottom:8px}
#sdots{display:flex;gap:16px;flex:1}
.dot{display:flex;align-items:center;gap:6px;color:var(--muted);font-weight:600;font-size:12.5px}
.dot i{width:22px;height:22px;border-radius:50%;border:1.5px solid var(--line);display:grid;place-items:center;font-style:normal;font-size:12px}
.dot.cur{color:var(--sol)}.dot.cur i{border-color:var(--sol)}
.dot.done{color:var(--text)}.dot.done i{background:var(--sol);border-color:var(--sol);color:#12141c}
#stitle{font-weight:650;color:var(--sol);margin-bottom:2px}
#stext{font-size:13px;color:var(--text)}
.sw{display:flex;align-items:center;gap:10px;padding:4px 0;cursor:pointer;user-select:none;font-size:13px}
.sw input{display:none}
.sw i{width:34px;height:20px;border-radius:20px;background:var(--line);position:relative;transition:.2s;flex:none}
.sw i:after{content:"";position:absolute;left:3px;top:3px;width:14px;height:14px;border-radius:50%;background:var(--muted);transition:.2s}
.sw input:checked+i{background:var(--sol)}
.sw input:checked+i:after{left:17px;background:#12141c}
@media(max-width:820px){
 #app{grid-template-columns:1fr;height:auto}
 #stage{order:-1}
 #view{position:relative;height:min(92vw,560px)}
 #stepper{position:static;margin:10px;max-width:none}
 #panel{border-right:0;overflow:visible}
}
</style></head><body>
<div id="app">
<aside id="panel">
 <h1>Diagonalización <span>A = P D P⁻¹</span></h1>
 <div class="sub">Una transformación complicada = tres transformaciones simples</div>

 <div class="card">
  <h2>Matriz A</h2>
  <div class="mat">
   <input id="a" type="number" step="0.1"><input id="b" type="number" step="0.1">
   <input id="c" type="number" step="0.1"><input id="d" type="number" step="0.1">
  </div>
  <div class="row" style="margin-top:12px"><button id="ok" class="pri">✓ Confirmar</button><span id="st">Confirma para ver P y D</span></div>
 </div>

 <div class="card">
  <h2>Transformación</h2>
  <div class="row"><button id="go" class="pri" style="flex:1" disabled>▶ Transformar</button><button id="rs" disabled>↺ Reiniciar</button></div>
  <div class="row" style="margin-top:8px"><button id="alt" style="flex:1" disabled>Forma alternativa (P·D·P⁻¹)</button></div>
  <input id="tt" type="range" min="0" max="1" step="0.001" value="0" disabled>
  <div class="mut" style="display:flex;justify-content:space-between"><span>inicio</span><span>final</span></div>
  <label class="sw" style="margin-top:10px"><input type="checkbox" id="pj" checked><i></i>Líneas de proyección (lectura de coordenadas)</label>
 </div>

 <div class="card"><h2>Resultado</h2><div id="res" class="mut">Introduce A y pulsa Confirmar para obtener P y D.</div></div>
 <div class="card"><h2>Vector v</h2><div class="mut">Haz clic o arrastra sobre el plano para mover v.</div><div id="vr"></div></div>
</aside>
<main id="stage">
 <div id="view"><canvas id="cv"></canvas><div id="badge"></div><div id="hint"></div>
  <div class="zoom"><button id="zi">+</button><button id="zo">−</button><button id="zr">⌂</button></div></div>
 <div id="stepper">
  <div class="srow"><div id="sdots"></div><button id="prev">◀ Anterior</button><button id="next" class="pri">Siguiente ▶</button></div>
  <div id="stitle"></div><div id="stext"></div>
 </div>
</main>
</div>
<script>
const $=id=>document.getElementById(id);
const cv=$('cv'),ctx=cv.getContext('2d');
const C={text:'#eeeae2',muted:'#8c92a4',sol:'#e8b94e',p1:'#e0674f',p2:'#3fa796',p3:'#8b7fd6',p4:'#d45a94',p5:'#5aa9e6'};
const EC=[C.p4,C.p5],I={a:1,b:0,c:0,d:1};
const mul=(X,Y)=>({a:X.a*Y.a+X.b*Y.c,b:X.a*Y.b+X.b*Y.d,c:X.c*Y.a+X.d*Y.c,d:X.c*Y.b+X.d*Y.d});
const lerp=(S,p)=>({a:1+(S.a-1)*p,b:S.b*p,c:S.c*p,d:1+(S.d-1)*p});
const ap=(m,x,y)=>[m.a*x+m.b*y,m.c*x+m.d*y];
const cl=x=>Math.max(0,Math.min(1,x));
const f=x=>{const r=+x.toFixed(3);return (Object.is(r,-0)?0:r).toString()};
const sub=i=>['','₁','₂'][i];
const inp={a:3,b:1,c:0,d:2};
let Am=null,ok=false,diag=false,info={},EV=[],P,D,Pi;
let alt=false,u=0,A=null,scale=64,V={x:1,y:1},drag=false,cw=0,ch=0,dpr=1,dirty=true,lastKey='',lastV='',lastHint='',lastBadge='';
const inv=()=>{dirty=true};
const S=(x,y)=>[cw/2+x*scale,ch/2-y*scale];
const smin=m=>{const d=m.a*m.d-m.b*m.c,fr=m.a*m.a+m.b*m.b+m.c*m.c+m.d*m.d;return Math.sqrt(Math.max(0,(fr-Math.sqrt(Math.max(0,fr*fr-4*d*d)))/2))};

const hx=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16));
const mix=(a,b,k)=>{const x=hx(a),y=hx(b);return 'rgb('+x.map((v,i)=>Math.round(v+(y[i]-v)*k)).join(',')+')'};
// Matriz que lleva el vector inicial V a su posición física actual (solo cambia en transformaciones: A o D)
function Mvec(){
 if(!ok)return I;
 if(!alt)return lerp(Am,Math.min(u,1));
 if(u<=1)return I;
 if(u>=2)return Am;
 return mul(P,mul(lerp(D,u-1),Pi));
}
// Base de la cuadrícula de lectura (solo cambia en cambios de base: P⁻¹ y P)
function Bas(){
 if(!ok||!alt||!diag)return I;
 if(u<=1)return lerp(P,u);
 if(u<=2)return P;
 return lerp(P,3-u);
}
const norm=w=>{const m=Math.max(Math.abs(w[0]),Math.abs(w[1]))||1;let x=w[0]/m,y=w[1]/m;if((Math.abs(x)>=Math.abs(y)?x:y)<0){x=-x;y=-y}return [x,y]};

function confirmA(){
 Am={...inp};ok=true;A=null;u=0;$('tt').value=0;
 const {a,b,c,d}=Am,T=a+d,Dt=a*d-b*c,disc=T*T-4*Dt,e=1e-9;
 info={T,Dt,cx:disc<-e};diag=false;EV=[];
 const ev=l=>Math.abs(b)>e?[b,l-a]:Math.abs(c)>e?[l-d,c]:(Math.abs(l-a)<e?[1,0]:[0,1]);
 if(info.cx){info.re=T/2;info.im=Math.sqrt(-disc)/2}
 else{
  const s=Math.sqrt(Math.max(disc,0)),l=[(T+s)/2,(T-s)/2];
  info.l=l;info.scalar=Math.abs(b)<e&&Math.abs(c)<e&&Math.abs(a-d)<e;info.rep=s<e&&!info.scalar;
  if(info.scalar){EV=[{w:[1,0],l:l[0],i:1},{w:[0,1],l:l[0],i:2}];P={...I};D={a:l[0],b:0,c:0,d:l[0]};diag=true}
  else if(info.rep)EV=[{w:norm(ev(l[0])),l:l[0],i:1}];
  else{EV=l.map((li,i)=>({w:norm(ev(li)),l:li,i:i+1}));if(EV[0].w[0]*EV[1].w[1]-EV[1].w[0]*EV[0].w[1]<0)EV[1].w=[-EV[1].w[0],-EV[1].w[1]];P={a:EV[0].w[0],b:EV[1].w[0],c:EV[0].w[1],d:EV[1].w[1]};D={a:l[0],b:0,c:0,d:l[1]};diag=true}
 }
 if(diag){const dp=P.a*P.d-P.b*P.c;Pi={a:P.d/dp,b:-P.b/dp,c:-P.c/dp,d:P.a/dp};}
 if(!diag)alt=false;
 setMode();renderRes();$('st').textContent='✔ Matriz confirmada';$('ok').classList.remove('on');
 ['go','rs'].forEach(i=>$(i).disabled=false);$('alt').disabled=!diag;$('tt').disabled=false;
 $('alt').title=diag?'':'Solo disponible si A es diagonalizable en ℝ²';
 lastKey='';inv();
}
function setMode(){
 $('alt').classList.toggle('on',alt);$('tt').max=alt?3:1;u=0;A=null;$('tt').value=0;lastKey='';renderStepper();inv();
}

const mag=l=>{const m=Math.abs(l);return m<1e-9?'colapsa al origen':(m>1+1e-9?'estira ×'+f(m):m<1-1e-9?'comprime ×'+f(m):'conserva la longitud')+(l<-1e-9?' e invierte el sentido':'')};
const mm=(X,col)=>{const c=[X.a,X.b,X.c,X.d],k=col(0),k2=col(1);return `<div class="mm">${[0,1,2,3].map(i=>`<span style="color:${col(i)}">${f(c[i])}</span>`).join('')}</div>`};
function renderRes(){
 let h;
 if(info.cx){
  const th=Math.atan2(info.im,info.re)*180/Math.PI,r=Math.sqrt(info.Dt);
  h=`<p><b style="color:var(--text)">No diagonalizable en ℝ².</b> Autovalores complejos λ = ${f(info.re)} ± ${f(info.im)}i: no hay autovectores reales, así que ninguna base real "endereza" A.</p><p>Geométricamente A rota ${f(th)}° y escala ×${f(r)}. Puedes seguir viendo A con «Transformar».</p>`;
 }else if(!diag){
  h=`<p><b style="color:var(--text)">No diagonalizable.</b> λ = ${f(info.l[0])} está repetido y tiene un único autovector (tipo cizalla): falta una dirección para formar la base.</p><p>Puedes seguir viendo A con «Transformar».</p>`;
 }else{
  h=`<div class="eq"><div><div class="ml">P</div>${mm(P,i=>EC[i%2])}</div><div><div class="ml">D</div>${mm(D,i=>i==0?EC[0]:i==3?EC[1]:C.muted)}</div><div><div class="ml">P⁻¹</div>${mm(Pi,i=>EC[i>>1])}</div></div>`;
  h+='<ul>'+EV.map((o,i)=>`<li style="--c:${EC[i]}">w${sub(i+1)} = (${f(o.w[0])}, ${f(o.w[1])}), λ${sub(i+1)} = ${f(o.l)}: ${mag(o.l)}</li>`).join('')+'</ul>';
  h+=`<p><b style="color:var(--text)">P</b>: sus columnas son los autovectores w₁, w₂, la nueva base. P pasa coordenadas de esa base a ℝ² y P⁻¹ hace lo contrario.</p><p><b style="color:var(--text)">D</b>: en esa base A solo escala cada eje por su autovalor.</p><p>Por eso A = P·D·P⁻¹: <b style="color:var(--sol)">cambiar de base</b> (v no se mueve) → <b style="color:var(--p3)">escalar</b> (v sí se mueve) → <b style="color:var(--sol)">volver a la base canónica</b> (v no se mueve).</p>`;
 }
 $('res').className='';$('res').innerHTML=h;
}

const stepIdx=()=>!alt||u<=1e-6?0:Math.min(3,Math.ceil(u-1e-6));
function renderStepper(){
 $('stepper').style.display=alt&&diag?'block':'none';
 if(!alt||!diag)return;
 const s=stepIdx();
 $('sdots').innerHTML=['P⁻¹','D','P'].map((n,i)=>`<div class="dot ${u>=i+1-1e-6?'done':(s===i+1?'cur':'')}"><i>${i+1}</i>${n}</div>`).join('');
 const c=ap(Pi,V.x,V.y),l1=EV[0].l,l2=EV[1].l,d=[l1*c[0],l2*c[1]],av=ap(Am,V.x,V.y);
 const T=[
  ['Forma alternativa · A = P·D·P⁻¹','A(v) se obtiene con dos cambios de base y una sola transformación. Los cambios de base (P⁻¹ y P) <b>no mueven</b> a v: solo cambian la cuadrícula con la que se lee. La transformación (D) sí lo mueve. Pulsa <b>Siguiente</b>.'],
  ['Paso 1 · P⁻¹ — cambio de base (v no se mueve)',`Una cuadrícula nueva, alineada con w₁ y w₂, se desliza bajo v. El vector sigue en el mismo punto de la pantalla; solo cambia cómo se lee: de (x, y) = (${f(V.x)}, ${f(V.y)}) a (c₁, c₂) = <b>(${f(c[0])}, ${f(c[1])})</b>. Las marcas de los ejes son etiquetas de lectura, no el vector.`],
  ['Paso 2 · D — transformación (v sí se mueve)',`En la base de autovectores, D multiplica c₁ por λ₁ = ${f(l1)} y c₂ por λ₂ = ${f(l2)}: (c₁, c₂) → <b>(${f(d[0])}, ${f(d[1])})</b>. El vector se desliza sobre las rectas de w₁ y w₂; la sombra marca dónde estaba.`],
  ['Paso 3 · P — cambio de base (A(v) no se mueve)',`La cuadrícula de autovectores vuelve a la canónica mientras A(v) permanece fijo. Su lectura pasa de (c₁, c₂) = (${f(d[0])}, ${f(d[1])}) a (x, y) = <b>(${f(av[0])}, ${f(av[1])})</b>. ✔ Coincide con aplicar A directamente.`]
 ];
 $('stitle').textContent=T[s][0];$('stext').innerHTML=T[s][1];
 $('prev').disabled=u<=1e-6;$('next').disabled=u>=3-1e-6;
}

function ln(a,b,col,w,al,dash){ctx.save();ctx.globalAlpha=al;ctx.strokeStyle=col;ctx.lineWidth=w;ctx.setLineDash(dash||[]);ctx.beginPath();ctx.moveTo(a[0],a[1]);ctx.lineTo(b[0],b[1]);ctx.stroke();ctx.restore()}
function arrow(x,y,col,w,al,dash,label){
 const o=S(0,0),p=S(x,y),dx=p[0]-o[0],dy=p[1]-o[1],L=Math.hypot(dx,dy);
 ctx.save();ctx.globalAlpha=al;ctx.strokeStyle=col;ctx.fillStyle=col;ctx.lineWidth=w;ctx.setLineDash(dash||[]);
 if(L>1){
  const h=Math.min(12,L*.5),ux=dx/L,uy=dy/L;
  ctx.beginPath();ctx.moveTo(o[0],o[1]);ctx.lineTo(p[0]-ux*h*.7,p[1]-uy*h*.7);ctx.stroke();
  ctx.setLineDash([]);ctx.beginPath();ctx.moveTo(p[0],p[1]);
  ctx.lineTo(p[0]-ux*h-uy*h*.45,p[1]-uy*h+ux*h*.45);ctx.lineTo(p[0]-ux*h+uy*h*.45,p[1]-uy*h-ux*h*.45);ctx.fill();
 }
 if(label){ctx.font='600 14px system-ui,sans-serif';ctx.fillText(label,p[0]+9,p[1]-9)}
 ctx.restore();
}

function lab(t,x,y,col){ctx.save();ctx.font='600 12.5px system-ui,sans-serif';ctx.lineWidth=3.5;ctx.lineJoin='round';ctx.strokeStyle='#12141c';ctx.strokeText(t,x,y);ctx.fillStyle=col;ctx.fillText(t,x,y);ctx.restore()}
function dot(p,col,r,ring){ctx.save();ctx.fillStyle=col;ctx.beginPath();ctx.arc(p[0],p[1],r,0,7);ctx.fill();if(ring){ctx.strokeStyle=C.text;ctx.lineWidth=2;ctx.stroke()}ctx.restore()}

function draw(){
 dirty=false;ctx.setTransform(dpr,0,0,dpr,0,0);ctx.clearRect(0,0,cw,ch);
 const Bt=Bas(),Mv=Mvec(),act=ok&&alt&&diag;
 const pm=act?(u<=1?u:u<=2?1:3-u):0,foc=act?cl(u/.4)-cl((u-2.6)/.4):0;
 const R=Math.hypot(cw,ch)/scale/2,r=Math.ceil(R),c1=mix(C.p1,C.p4,pm),c2=mix(C.p2,C.p5,pm);
 // 1) Cuadrícula y ejes canónicos: siempre fijos (tenues durante los pasos)
 for(let k=-r;k<=r;k++){if(!k)continue;ln(S(k,-R),S(k,R),C.muted,1,.26*(1-.72*foc));ln(S(-R,k),S(R,k),C.muted,1,.26*(1-.72*foc))}
 ln(S(-R,0),S(R,0),C.p1,1.4,.5*(1-.6*foc));ln(S(0,-R),S(0,R),C.p2,1.4,.5*(1-.6*foc));
 // 2) Cuadrícula de la base actual (cambio de base): se desliza bajo el vector, que no se mueve
 if(pm>.001){
  const sm=smin(Bt),N=Math.min(60,Math.ceil(R/Math.max(sm,.05))),L=R*1.4/Math.max(sm,.02),al=.34*foc;
  const Tb=(x,y)=>S(Bt.a*x+Bt.b*y,Bt.c*x+Bt.d*y);
  for(let k=-N;k<=N;k++){if(!k)continue;ln(Tb(k,-L),Tb(k,L),c2,1,al);ln(Tb(-L,k),Tb(L,k),c1,1,al)}
  ln(Tb(-L,0),Tb(L,0),c1,2,.9*foc);ln(Tb(0,-L),Tb(0,L),c2,2,.9*foc);
 }
 // 3) Rectas de los autovectores (fijas)
 if(ok)EV.forEach(o=>{
  const n=Math.hypot(o.w[0],o.w[1])||1;
  if(!info.scalar)ln(S(-o.w[0]/n*3*R,-o.w[1]/n*3*R),S(o.w[0]/n*3*R,o.w[1]/n*3*R),EC[o.i-1],1.6,.7,[7,6]);
 });
 // 4) Posición del vector y su lectura en la base actual
 const vp=ap(Mv,V.x,V.y),bd=Bt.a*Bt.d-Bt.b*Bt.c;
 let kk=null;
 if(Math.abs(bd)>1e-3)kk=[(Bt.d*vp[0]-Bt.b*vp[1])/bd,(-Bt.c*vp[0]+Bt.a*vp[1])/bd];
 // 5) Líneas de proyección (opcionales): etiquetas de lectura, no el vector
 if($('pj').checked){
  const Pv=S(vp[0],vp[1]);
  if(pm>.001){ln(S(vp[0],0),Pv,C.p2,1.2,.3,[2,5]);ln(S(0,vp[1]),Pv,C.p1,1.2,.3,[2,5])}
  if(kk){
   const P1=S(Bt.a*kk[0],Bt.c*kk[0]),P2=S(Bt.b*kk[1],Bt.d*kk[1]),nm=pm<.5?['x','y']:['c₁','c₂'];
   ln(S(0,0),P1,c1,4.5,.85);ln(S(0,0),P2,c2,4.5,.85);
   ln(P1,Pv,c2,1.8,.95,[2,5]);ln(P2,Pv,c1,1.8,.95,[2,5]);
   dot(P1,c1,4.5);dot(P2,c2,4.5);
   lab(nm[0]+' = '+f(kk[0]),P1[0]+8,P1[1]-8,c1);lab(nm[1]+' = '+f(kk[1]),P2[0]+8,P2[1]-8,c2);
  }
 }
 // 6) Autovectores w (fijos) y el vector v
 if(ok)EV.forEach(o=>arrow(o.w[0],o.w[1],EC[o.i-1],2.6,1,0,'w'+sub(o.i)));
 if(Math.hypot(vp[0]-V.x,vp[1]-V.y)>.02){ln(S(V.x,V.y),S(vp[0],vp[1]),C.p3,1.2,.35,[4,4]);arrow(V.x,V.y,C.p3,2.4,.35,[5,5],'v')}
 const lbl=!ok?'v':(alt?(u<=1?'v':u<2?'v′':'A(v)'):(u>.001?'A(v)':'v'));
 arrow(vp[0],vp[1],C.p3,3.4,1,0,lbl);dot(S(vp[0],vp[1]),C.p3,7,1);
 // Cartel de perspectiva
 let bt='Base canónica {e₁, e₂}',bc=C.muted;
 if(ok&&!alt&&u>.001){bt='Transformación lineal A · solo se mueve v';bc=C.p3}
 else if(act&&u>1e-6&&u<3-1e-6){const s=stepIdx();
  if(s===2){bt='Transformación D · v se mueve';bc=C.p3}
  else{bt='Cambio de base → '+(s===1?'autovectores':'canónica')+' · v no se mueve';bc=C.sol}}
 if(bt!==lastBadge){const b=$('badge');b.textContent=bt;b.style.color=bc;b.style.borderColor=bc===C.muted?'':bc;lastBadge=bt}
 const txt=`v inicial = (${f(V.x)}, ${f(V.y)})\nposición actual = (${f(vp[0])}, ${f(vp[1])})`+(kk?`\nlectura en la base ${pm<.5?'canónica':'de autovectores'}: (${f(kk[0])}, ${f(kk[1])})`:'');
 if(txt!==lastV){$('vr').textContent=txt;lastV=txt}
 const hint=Math.abs(Mv.a*Mv.d-Mv.b*Mv.c)<1e-6?'Con la transformación actual singular no se puede arrastrar v: pulsa Reiniciar.':'';
 if(hint!==lastHint){$('hint').textContent=hint;lastHint=hint}
}

const ease=p=>p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2;
const target=()=>A?A.to:u;
function play(to){A={from:u,to,t0:performance.now(),dur:Math.min(2400,1700*Math.abs(to-u)+1)}}
function loop(now){
 if(A){const p=cl((now-A.t0)/A.dur);u=A.from+(A.to-A.from)*ease(p);$('tt').value=u;dirty=true;if(p>=1)A=null}
 const key=stepIdx()+'/'+Math.floor(u+1e-6);
 if(key!==lastKey){lastKey=key;renderStepper()}
 if(dirty)draw();
 requestAnimationFrame(loop);
}

['a','b','c','d'].forEach(k=>{
 const el=$(k);el.value=inp[k];
 el.addEventListener('input',()=>{
  const v=parseFloat(el.value);inp[k]=isFinite(v)?v:0;
  if(ok){const ch2=['a','b','c','d'].some(q=>inp[q]!==Am[q]);$('st').textContent=ch2?'● cambios sin confirmar':'✔ Matriz confirmada';$('ok').classList.toggle('on',ch2)}
 });
 el.addEventListener('keydown',e=>{if(e.key==='Enter')confirmA()});
});
$('ok').onclick=confirmA;
$('go').onclick=()=>{if(!ok)return;u=0;A=null;play(1)};
$('rs').onclick=()=>{if(ok)play(0)};
$('alt').onclick=()=>{if(!diag)return;alt=!alt;setMode()};
$('next').onclick=()=>{if(alt)play(Math.min(3,Math.floor(target()+1e-6)+1))};
$('prev').onclick=()=>{if(alt)play(Math.max(0,Math.ceil(target()-1e-6)-1))};
$('tt').addEventListener('input',e=>{A=null;u=+e.target.value;inv()});
$('pj').addEventListener('change',inv);
const zoom=k=>{scale=Math.min(220,Math.max(18,scale*k));inv()};
$('zi').onclick=()=>zoom(1.25);$('zo').onclick=()=>zoom(.8);$('zr').onclick=()=>{scale=64;inv()};
cv.addEventListener('wheel',e=>{e.preventDefault();zoom(Math.exp(-e.deltaY*.0015))},{passive:false});

function setV(e){
 const r=cv.getBoundingClientRect(),m=Mvec(),det=m.a*m.d-m.b*m.c;
 if(Math.abs(det)<1e-6)return;
 const X=(e.clientX-r.left-cw/2)/scale,Y=-(e.clientY-r.top-ch/2)/scale;
 V.x=(m.d*X-m.b*Y)/det;V.y=(-m.c*X+m.a*Y)/det;inv();
 if(alt&&diag)renderStepper();
}
cv.style.cursor='crosshair';cv.style.touchAction='none';
cv.addEventListener('pointerdown',e=>{drag=true;cv.setPointerCapture(e.pointerId);setV(e)});
cv.addEventListener('pointermove',e=>{if(drag)setV(e)});
['pointerup','pointercancel'].forEach(n=>cv.addEventListener(n,()=>{drag=false}));

new ResizeObserver(()=>{
 const r=cv.getBoundingClientRect();cw=r.width;ch=r.height;dpr=window.devicePixelRatio||1;
 cv.width=Math.round(cw*dpr);cv.height=Math.round(ch*dpr);inv();
}).observe(cv);
requestAnimationFrame(loop);
</script></body></html>
"""

components.html(HTML, height=900, scrolling=True)
