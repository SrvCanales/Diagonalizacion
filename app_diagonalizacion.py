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
let Am=null,ok=false,diag=false,info={},EV=[],P,D,Pi,ST,SS;
let alt=false,u=0,A=null,scale=64,V={x:1,y:1},drag=false,cw=0,ch=0,dpr=1,dirty=true,lastKey='',lastV='',lastHint='',lastBadge='';
const inv=()=>{dirty=true};
const S=(x,y)=>[cw/2+x*scale,ch/2-y*scale];
const smin=m=>{const d=m.a*m.d-m.b*m.c,fr=m.a*m.a+m.b*m.b+m.c*m.c+m.d*m.d;return Math.sqrt(Math.max(0,(fr-Math.sqrt(Math.max(0,fr*fr-4*d*d)))/2))};

function Tcur(){
 if(!ok)return I;
 if(!alt)return lerp(Am,Math.min(u,1));
 if(u>=3)return ST[3];
 const s=Math.min(2,Math.floor(u+1e-9));
 return mul(lerp(SS[s],u-s),ST[s]);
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
  else{EV=l.map((li,i)=>({w:norm(ev(li)),l:li,i:i+1}));P={a:EV[0].w[0],b:EV[1].w[0],c:EV[0].w[1],d:EV[1].w[1]};D={a:l[0],b:0,c:0,d:l[1]};diag=true}
 }
 if(diag){const dp=P.a*P.d-P.b*P.c;Pi={a:P.d/dp,b:-P.b/dp,c:-P.c/dp,d:P.a/dp};SS=[Pi,D,P];const t2=mul(D,Pi);ST=[I,Pi,t2,mul(P,t2)]}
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
  h+=`<p><b style="color:var(--text)">P</b>: sus columnas son los autovectores w₁, w₂, la nueva base. P pasa coordenadas de esa base a ℝ² y P⁻¹ hace lo contrario.</p><p><b style="color:var(--text)">D</b>: en esa base A solo escala cada eje por su autovalor.</p><p>Por eso A = P·D·P⁻¹: <b style="color:var(--sol)">cambiar de base → escalar → volver</b>.</p>`;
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
  ['Forma alternativa · A = P·D·P⁻¹','Se aplica A en tres pasos sencillos. Pulsa <b>Siguiente</b> para empezar: primero se pasa v a la base de autovectores.'],
  ['Paso 1 · P⁻¹ — de ℝ² a la base de autovectores',`Se escribe v = c₁w₁ + c₂w₂. Sus coordenadas en esa base son (c₁, c₂) = P⁻¹v = <b>(${f(c[0])}, ${f(c[1])})</b>. Los autovectores se alinean con los ejes: desde esta perspectiva A es muy simple.`],
  ['Paso 2 · D — escalar sobre cada autovector',`c₁ se multiplica por λ₁ = ${f(l1)} y c₂ por λ₂ = ${f(l2)}: (c₁, c₂) → <b>(${f(d[0])}, ${f(d[1])})</b>. Los ejes mantienen su dirección; solo se estiran, comprimen o invierten.`],
  ['Paso 3 · P — volver a ℝ²',`Se reconstruye en la base canónica: ${f(d[0])}·w₁ + ${f(d[1])}·w₂ = <b>(${f(av[0])}, ${f(av[1])})</b> = Av. ✔ Coincide con aplicar A directamente.`]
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

function draw(){
 dirty=false;ctx.setTransform(dpr,0,0,dpr,0,0);ctx.clearRect(0,0,cw,ch);
 const m=Tcur(),det=m.a*m.d-m.b*m.c,sm=smin(m);
 const foc=alt&&ok?cl(u/.6)-cl((u-2.4)/.6):0,dim=1-.65*foc;
 const R=Math.hypot(cw,ch)/scale/2,N=Math.min(60,Math.ceil(R/Math.max(sm,.05))),L=R*1.3/Math.max(sm,.02);
 const T=(x,y)=>S(m.a*x+m.b*y,m.c*x+m.d*y);
 if(!alt&&u>.001){const r=Math.ceil(R);for(let k=-r;k<=r;k++){ln(S(k,-R),S(k,R),C.muted,1,.08);ln(S(-R,k),S(R,k),C.muted,1,.08)}}
 for(let k=-N;k<=N;k++){if(!k)continue;ln(T(k,-L),T(k,L),C.muted,1,.26*dim);ln(T(-L,k),T(L,k),C.muted,1,.26*dim)}
 ln(T(-L,0),T(L,0),C.p1,1.4,.4*dim);ln(T(0,-L),T(0,L),C.p2,1.4,.4*dim);
 let cc=null,tv=ap(m,V.x,V.y);
 if(ok&&alt&&diag){
  const m2=mul(m,P),s2=smin(m2),Ne=Math.min(40,Math.ceil(R/Math.max(s2,.1))+1),L2=R*1.5/Math.max(s2,.02),al=.12+.2*foc;
  const G=(x,y)=>S(m2.a*x+m2.b*y,m2.c*x+m2.d*y);
  for(let k=-Ne;k<=Ne;k++){if(!k)continue;ln(G(k,-L2),G(k,L2),EC[1],1,al);ln(G(-L2,k),G(L2,k),EC[0],1,al)}
 }
 if(ok){
  EV.forEach(o=>{
   const wt=ap(m,o.w[0],o.w[1]),n=Math.hypot(wt[0],wt[1]);
   if(!info.scalar&&n>1e-9)ln(S(-wt[0]/n*3*R,-wt[1]/n*3*R),S(wt[0]/n*3*R,wt[1]/n*3*R),EC[o.i-1],1.6,.8,[7,6]);
  });
  if(diag){
   cc=ap(Pi,V.x,V.y);
   const q1=ap(m,EV[0].w[0]*cc[0],EV[0].w[1]*cc[0]),q2=ap(m,EV[1].w[0]*cc[1],EV[1].w[1]*cc[1]);
   ln(S(0,0),S(q1[0],q1[1]),EC[0],4,.8);ln(S(0,0),S(q2[0],q2[1]),EC[1],4,.8);
   ln(S(q1[0],q1[1]),S(tv[0],tv[1]),EC[1],1.2,.7,[4,4]);ln(S(q2[0],q2[1]),S(tv[0],tv[1]),EC[0],1.2,.7,[4,4]);
  }
  if((!alt&&u<.999)||(alt&&u<.001)){const g=ap(Am,V.x,V.y);arrow(g[0],g[1],C.p3,1.6,.4,[5,5],'Av')}
  EV.forEach(o=>{const wt=ap(m,o.w[0],o.w[1]);arrow(wt[0],wt[1],EC[o.i-1],3,1,0,'w'+sub(o.i))});
 }
 const fin=ok&&(alt?u>=3-1e-6:u>=.999);
 arrow(tv[0],tv[1],C.p3,3.2,1,0,fin?'Av':'v');
 const p=S(tv[0],tv[1]);ctx.save();ctx.fillStyle=C.p3;ctx.strokeStyle=C.text;ctx.lineWidth=2;ctx.beginPath();ctx.arc(p[0],p[1],7,0,7);ctx.fill();ctx.stroke();ctx.restore();
 const eigView=ok&&alt&&u>=.5&&u<2.5,bt=eigView?'Vista: base de autovectores {w₁, w₂}':'Vista: base canónica {e₁, e₂}';
 if(bt!==lastBadge){const b=$('badge');b.textContent=bt;b.style.color=eigView?C.sol:C.muted;b.style.borderColor=eigView?C.sol:'';lastBadge=bt}
 const txt=`v = (${f(V.x)}, ${f(V.y)})`+(cc?`\nbase de autovectores: (c₁, c₂) = (${f(cc[0])}, ${f(cc[1])})`:'')+`\nposición actual: (${f(tv[0])}, ${f(tv[1])})`;
 if(txt!==lastV){$('vr').textContent=txt;lastV=txt}
 const hint=Math.abs(det)<1e-6?'Con la transformación actual singular no se puede arrastrar v: pulsa Reiniciar.':'';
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
const zoom=k=>{scale=Math.min(220,Math.max(18,scale*k));inv()};
$('zi').onclick=()=>zoom(1.25);$('zo').onclick=()=>zoom(.8);$('zr').onclick=()=>{scale=64;inv()};
cv.addEventListener('wheel',e=>{e.preventDefault();zoom(Math.exp(-e.deltaY*.0015))},{passive:false});

function setV(e){
 const r=cv.getBoundingClientRect(),m=Tcur(),det=m.a*m.d-m.b*m.c;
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
