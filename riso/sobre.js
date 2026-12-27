/* Sobre de papel: dibuja en un lienzo el sobre de rayas y lo rasga siguiendo el dedo.
   Uso: const s=PUFF_PAPEL(lienzo, escena); s.empezar(); s.dedo(x); s.toque(); s.fuera().
   La tira de arriba se dobla según se rompe, el borde queda deshilachado y al final el sobre cae y deja los cromos a la vista. */
(function(){
"use strict";
const AZUL="#2f66c4",TINTA="#121214",CREMA="#eeeadf",MARINO="#0a0f26";
const BASE=(document.currentScript&&document.currentScript.src||"/riso/sobre.js").replace(/[^/]*$/,"");
const ovalo=new Image();ovalo.src=BASE+"sobre-ovalo.webp";
const quieto=()=>matchMedia("(prefers-reduced-motion:reduce)").matches;
const suave=t=>t*t*(3-2*t),lim=(v,a,b)=>Math.min(b,Math.max(a,v));
const REPOSO=.07; // la esquina ya viene un poco levantada, para que se entienda por dónde se abre

/* Línea irregular de rotura: ondas lentas más picos pequeños. Devuelve la desviación en cada x (0..1). */
function rotura(n,amp){
  const p=Array.from({length:5},()=>Math.random()*6.28),v=[];let r=0;
  for(let i=0;i<=n;i++){const x=i/n;r=r*.6+(Math.random()-.5)*.8;
    v.push(amp*(.55*Math.sin(x*9+p[0])+.3*Math.sin(x*23+p[1])+.2*Math.sin(x*57+p[2])+.45*r))}
  return x=>{const k=lim(x,0,1)*n,i=Math.min(n-1,Math.floor(k));return v[i]+(v[i+1]-v[i])*(k-i)}
}

window.PUFF_PAPEL=function(lienzo,escena){
  const g=lienzo.getContext("2d");
  let W=0,H=0,X=0,Y=0,A=0,L=0,dpr=1,entero,cuerpo,tira,tiraOsc,espejo,espejoOsc,corteA,corteB,alto;
  let fase="",frente=0,meta=0,dir=1,t0=0,tAnt=0,raf=0,trozos=[],inclina=0,alSoltar=null,alAcabar=null;

  function hoja(w,h){const c=document.createElement("canvas");c.width=Math.ceil(w*dpr);c.height=Math.ceil(h*dpr);const x=c.getContext("2d");x.scale(dpr,dpr);return[c,x]}

  /* El sobre impreso, sin romper */
  function imprimir(){
    const [c,x]=hoja(W,H),n=17,a=W/n,banda=W*.135;
    /* Contorno con los bordes en zigzag */
    const d=W*.012,pasos=34;x.beginPath();
    for(let i=0;i<=pasos;i++)x.lineTo(i/pasos*W,i%2?0:d);
    for(let i=pasos;i>=0;i--)x.lineTo(i/pasos*W,i%2?H:H-d);
    x.closePath();x.clip();
    x.fillStyle=CREMA;x.fillRect(0,0,W,H);
    /* Dos tintas, la negra un pelín descuadrada */
    x.globalCompositeOperation="multiply";
    x.fillStyle=AZUL;x.fillRect(0,banda,W,H);
    x.fillStyle=TINTA;for(let i=0;i<n;i+=2)x.fillRect(i*a+1.2,banda+1.2,a,H);
    x.globalCompositeOperation="source-over";
    /* Banda de arriba: por dónde se abre */
    x.fillStyle=TINTA;x.textBaseline="middle";x.textAlign="center";
    x.font=`italic 400 ${W*.05}px "Puff Black","Arial Black",sans-serif`;x.fillText("RASGA POR AQUÍ",W/2,banda*.56);
    x.lineWidth=Math.max(1,W*.005);x.strokeStyle=TINTA;
    for(const s of [-1,1])for(let k=0;k<3;k++){const px=W/2+s*(W*.3+k*W*.05),q=W*.014;x.beginPath();x.moveTo(px-q*.7,banda*.56-q);x.lineTo(px+q*.7,banda*.56);x.lineTo(px-q*.7,banda*.56+q);x.stroke()}
    /* Óvalo del reverso de los cromos */
    const ow=W*.84,oh=ow*(ovalo.naturalHeight/ovalo.naturalWidth||.515),oy=H*.53-oh/2;
    if(ovalo.naturalWidth)x.drawImage(ovalo,(W-ow)/2,oy,ow,oh);
    /* Etiqueta de abajo */
    const ew=W*.4,eh=W*.085,ey=H-W*.27;
    x.fillStyle=CREMA;x.fillRect((W-ew)/2,ey,ew,eh);x.fillStyle=TINTA;
    x.font=`italic 400 ${W*.052}px "Puff Black","Arial Black",sans-serif`;x.fillText("CROMOS",W/2,ey+eh*.54);
    /* Cierre prensado de abajo */
    const py=H-W*.1;for(let i=0;i<W;i+=3){x.fillStyle="rgba(240,235,223,.2)";x.fillRect(i,py,1,H)}
    x.fillStyle="rgba(0,0,0,.3)";x.fillRect(0,py-1,W,1.5);
    for(let i=0;i<W;i+=3){x.fillStyle="rgba(18,18,20,.1)";x.fillRect(i,0,1,banda*.2)}
    /* Volumen: el sobre va lleno, así que la luz cae en el centro y se apaga en los lados */
    let v=x.createLinearGradient(0,0,W,0);v.addColorStop(0,"rgba(5,8,25,.42)");v.addColorStop(.09,"rgba(5,8,25,.06)");v.addColorStop(.3,"rgba(255,250,235,.13)");v.addColorStop(.55,"rgba(255,250,235,0)");v.addColorStop(.9,"rgba(5,8,25,.1)");v.addColorStop(1,"rgba(5,8,25,.46)");
    x.fillStyle=v;x.fillRect(0,0,W,H);
    v=x.createLinearGradient(0,banda,0,H);v.addColorStop(0,"rgba(5,8,25,.28)");v.addColorStop(.1,"rgba(5,8,25,0)");v.addColorStop(.86,"rgba(5,8,25,0)");v.addColorStop(.94,"rgba(5,8,25,.3)");v.addColorStop(1,"rgba(5,8,25,.05)");
    x.fillStyle=v;x.fillRect(0,banda,W,H);
    /* Arrugas que salen de los cierres */
    for(let k=0;k<15;k++){const ab=k%2,px=W*(.05+.9*Math.random()),l=W*(.05+.13*Math.random()),y=ab?py:banda+W*.02,s=ab?-1:1,q=W*.012;
      x.fillStyle=k%3?"rgba(5,8,25,.2)":"rgba(255,250,235,.17)";x.beginPath();x.moveTo(px-q,y);x.lineTo(px+q,y);x.lineTo(px+(px-W/2)*-.07,y+s*l);x.fill()}
    /* Grano: motas donde la tinta no ha agarrado */
    for(let k=0;k<W*H*.02;k++){x.fillStyle=Math.random()<.6?`rgba(240,235,223,${.08+Math.random()*.3})`:"rgba(18,18,20,.16)";const q=.5+Math.random()*.7;x.fillRect(Math.random()*W,Math.random()*H,q,q)}
    return c}

  function recorte(f,abajo){ // trazado por la línea f(x), cerrando por abajo o por arriba
    return x=>{x.beginPath();for(let i=0;i<=160;i++)x.lineTo(i/160*W,f(i/160));if(abajo){x.lineTo(W,H);x.lineTo(0,H)}else{x.lineTo(W,0);x.lineTo(0,0)}x.closePath()}}

  function preparar(){
    const p=lienzo.getBoundingClientRect(),e=escena.getBoundingClientRect();
    dpr=Math.min(2,window.devicePixelRatio||1);A=p.width;L=p.height;
    lienzo.width=Math.round(A*dpr);lienzo.height=Math.round(L*dpr);
    W=e.width;H=e.height;X=e.left-p.left;Y=e.top-p.top;alto=W*.2;
    entero=imprimir();
    const base=rotura(130,W*.011),fa=rotura(150,W*.007),fb=rotura(150,W*.007);
    corteA=x=>alto+base(x);corteB=x=>corteA(x)+W*.004;
    /* Cuerpo: asoma la capa de atrás, luego el papel sin tinta y luego lo impreso */
    let x;[cuerpo,x]=hoja(W,H);
    x.save();recorte(k=>corteA(k)-W*.012-Math.abs(fb(k)),true)(x);x.clip();x.fillStyle="#8d8a84";x.fillRect(0,0,W,alto*1.6);x.restore();
    x.save();recorte(corteA,true)(x);x.clip();x.fillStyle="#f8f5ec";x.fillRect(0,0,W,alto*1.5);x.restore();
    x.save();recorte(k=>corteA(k)+W*.009+Math.abs(fa(k)),true)(x);x.clip();x.drawImage(entero,0,0,W,H);x.restore();
    /* Tira */
    const ht=alto*1.3;[tira,x]=hoja(W,ht);
    x.save();recorte(corteB,false)(x);x.clip();x.fillStyle="#f8f5ec";x.fillRect(0,W*.012,W,ht);x.restore();
    x.save();recorte(k=>corteB(k)-W*.007-Math.abs(fb(k)),false)(x);x.clip();x.drawImage(entero,0,0,W,H);x.restore();
    [tiraOsc,x]=hoja(W,ht);x.drawImage(tira,0,0,W,ht);x.globalCompositeOperation="source-in";x.fillStyle=MARINO;x.fillRect(0,0,W,ht);
    /* Para rasgar de derecha a izquierda se dibuja en espejo, así que la tira va también al revés y el texto se lee bien */
    const girar=c=>{const [d,y]=hoja(W,ht);y.translate(W,0);y.scale(-1,1);y.drawImage(c,0,0,W,ht);return d};
    espejo=girar(tira);espejoOsc=girar(tiraOsc);
  }

  /* Tira rota hasta fx: desde el punto de rotura hacia atrás, cada rodaja se levanta y gira un poco más */
  function pintarTira(fx,vuelo){
    const T=dir>0?tira:espejo,TO=dir>0?tiraOsc:espejoOsc,ht=alto*1.3,n=Math.max(2,Math.ceil(fx/(W/70))),ds=fx/n,abre=.5+1.35*suave(lim(fx/W,0,1))+(vuelo||0)*.35;
    let px=fx,py=alto;
    const rod=[];
    for(let i=0;i<n;i++){const s=(i+.5)*ds,a=abre*(1-Math.exp(-s/(W*.3)));px-=Math.cos(a)*ds;py-=Math.sin(a)*ds;rod.push([fx-(i+1)*ds,px,py,a])}
    for(let i=n-1;i>=0;i--){const [sx,qx,qy,a]=rod[i],an=ds+.8,k=1+.12*Math.sin(Math.min(a,1.57));
      g.save();g.translate(qx,qy);g.rotate(a);g.scale(1,k);
      const w=Math.min(an,W-sx);
      g.drawImage(T,sx*dpr,0,w*dpr,ht*dpr,0,-alto,w,ht);
      g.globalAlpha=.42*Math.sin(Math.min(a*1.25,Math.PI))**2;g.drawImage(TO,sx*dpr,0,w*dpr,ht*dpr,0,-alto,w,ht);
      g.restore()}
  }

  function trozo(x,y,n){for(let k=0;k<n;k++)trozos.push({x,y,vx:(Math.random()-.5)*W*.7,vy:-W*(.2+Math.random()*.8),r:Math.random()*6,vr:(Math.random()-.5)*14,s:W*(.006+Math.random()*.013),c:[CREMA,CREMA,AZUL,TINTA][Math.floor(Math.random()*4)],f:.5+Math.random()*.8})}

  function pintar(t,dt){
    g.setTransform(dpr,0,0,dpr,0,0);g.clearRect(0,0,A,L);
    const s=(t-t0)/1000,q=quieto();
    let ox=0,oy=0,gi=0;
    if(fase==="espera"||fase==="rasga"){const c=fase==="espera"?1:.35;
      if(!q){oy=Math.sin(s*1.9)*W*.014*c;gi=Math.sin(s*1.3)*.016*c}
      const ent=q?1:lim(s/.55,0,1),u=1-Math.pow(1-ent,3);oy+=(1-u)*L*.7;gi+=(1-u)*-.22}
    inclina+=((fase==="rasga"?dir*.03:0)-inclina)*Math.min(1,dt*9);gi+=inclina;
    let caida=0;
    if(fase==="cae"){const c=Math.max(0,s-.16),k=lim(c/.62,0,1);caida=k;oy=k<.2?-W*.05*Math.sin(k/.2*1.57):-W*.05+(L-Y+W*.3)*Math.pow((k-.2)/.8,2.1);gi=inclina-dir*.17*k*k}
    const fx=frente*W;
    if(caida<1){
      g.save();g.translate(X+W/2+ox,Y+H/2+oy);g.rotate(gi);g.translate(-W/2,-H/2);
      /* Sombra plana, como una tinta más */
      g.fillStyle=MARINO;const de=W*.035;
      if(dir>0){g.fillRect(de,alto+de,W,H-alto);g.fillRect(fx+de,de,W-fx,alto+1)}else{g.fillRect(de,alto+de,W,H-alto);g.fillRect(de,de,W-fx,alto+1)}
      const roto=()=>dir>0?[0,fx]:[W-fx,fx],sano=()=>dir>0?[fx-1,W-fx+1]:[0,W-fx+1];
      let [a,b]=sano();if(b>.3){g.save();g.beginPath();g.rect(a,0,b,H);g.clip();g.drawImage(entero,0,0,W,H);g.restore()}
      [a,b]=roto();if(b>.3){g.save();g.beginPath();g.rect(a,0,b,H);g.clip();g.drawImage(cuerpo,0,0,W,H);g.restore()}
      if(fase!=="cae"&&fx>1){g.save();if(dir<0){g.translate(W,0);g.scale(-1,1)}pintarTira(fx,0);g.restore()}
      g.restore()}
    /* La tira suelta sale volando */
    if(fase==="cae"&&s<1.3){const c=s;g.save();
      g.translate(X+W/2+dir*W*(.55*c),Y+alto/2-W*1.5*c+W*3.6*c*c);g.rotate(inclina+dir*c*2.4);g.translate(-W/2,-alto/2);
      if(dir<0){g.translate(W,0);g.scale(-1,1)}pintarTira(W,Math.min(1,c*2));g.restore()}
    /* Trocitos de papel */
    trozos=trozos.filter(p=>p.y<L+20);
    for(const p of trozos){p.vy+=W*3.4*dt;p.vx*=1-dt*1.2;p.x+=p.vx*dt;p.y+=p.vy*dt;p.r+=p.vr*dt;
      g.save();g.translate(p.x,p.y);g.rotate(p.r);g.fillStyle=p.c;g.beginPath();g.moveTo(-p.s,-p.s*p.f);g.lineTo(p.s,-p.s*.6);g.lineTo(p.s*.7,p.s*p.f);g.lineTo(-p.s*.8,p.s*.7);g.fill();g.restore()}
  }

  function paso(t){
    raf=0;if(!fase)return;const dt=Math.min(.05,(t-tAnt)/1000);tAnt=t;
    if(fase==="espera")frente=REPOSO+(quieto()?0:.018*Math.sin((t-t0)/1000*3.2));
    if(fase==="rasga"){const antes=frente;
      frente+=(meta-frente)*Math.min(1,dt*(meta>=1?13:20));if(meta>=1&&frente>.985)frente=1;
      const av=Math.max(0,frente-antes);if(Math.random()<av*55){const f=dir>0?frente:1-frente;trozo(X+f*W,Y+alto,1+(av>.02?1:0))}
      if(frente>=1){fase="cae";t0=t;trozo(X+(dir>0?W:0),Y+alto,quieto()?0:9);const f=alSoltar;alSoltar=null;f&&f()}}
    pintar(t,dt);
    if(fase==="cae"&&(t-t0)>1500){const f=alAcabar;alAcabar=null;api.fuera();f&&f();return}
    raf=requestAnimationFrame(paso);
  }
  const andar=()=>{if(!raf){tAnt=performance.now();raf=requestAnimationFrame(paso)}};

  const api={
    /* soltar: justo al separarse la tira. acabar: el sobre ya ha salido de la pantalla. */
    empezar(soltar,acabar){
      api.fuera();alSoltar=soltar;alAcabar=acabar;frente=REPOSO;meta=0;dir=1;inclina=0;trozos=[];
      const listo=()=>{if(fase!=="carga")return;preparar();fase="espera";t0=performance.now();andar()};
      fase="carga";
      const letra=document.fonts?document.fonts.load('italic 20px "Puff Black"').catch(()=>{}):0,dib=ovalo.decode?ovalo.decode().catch(()=>{}):0;
      Promise.race([Promise.all([letra,dib]),new Promise(r=>setTimeout(r,1500))]).then(listo)},
    /* El dedo está en x (coordenadas de la ventana) y empezó en x0: la rotura le sigue y nunca retrocede */
    dedo(x,x0){
      if(fase!=="espera"&&fase!=="rasga")return 0;
      if(fase==="espera"){if(Math.abs(x-x0)<6)return 0;dir=x>x0?1:-1;fase="rasga"}
      const iz=escena.getBoundingClientRect().left,f=(x-iz)/W,v=lim(dir>0?f:1-f,0,1);
      meta=Math.max(meta,v>.9?1:v);return meta},
    /* Sin arrastrar también se puede: cada toque rasga un cuarto */
    toque(){if(fase==="espera")fase="rasga";if(fase!=="rasga")return 0;meta=Math.min(1,Math.max(meta,frente)+.27);if(meta>.9)meta=1;return meta},
    fuera(){fase="";if(raf)cancelAnimationFrame(raf);raf=0;g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,lienzo.width,lienzo.height)},
    get fase(){return fase}
  };
  addEventListener("resize",()=>{if(fase==="espera"||fase==="rasga")preparar()});
  return api;
};
})();
