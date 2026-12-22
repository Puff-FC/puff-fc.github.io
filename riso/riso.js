/* Estilo riso del Diario Puff: lo poco que no se puede hacer solo con CSS. Sin este fichero la app funciona igual. */
(function(){
"use strict";
const cab=document.querySelector(".cab");if(!cab||!document.documentElement.classList.contains("riso"))return;
const esc=s=>String(s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;","\"":"&quot;","'":"&#39;"}[c]));
/* Cabecera: un cartel por pestaña. La temporada y la jornada se leen de la cabecera de siempre, que queda oculta. */
const meta=(document.querySelector("#cab-meta .cab-corta")||{}).innerHTML||"";
const CARTEL={
  portada:["Diario Puff","Fútbol sala<br>de domingo"],
  puff:["PUFF","Así vamos"],
  jugadores:["Jugadores","La plantilla"],
  liga:["La Liga","Once equipos"],
  rivales:["Rivales","Fichados"]
};
const n=document.createElement("div");
n.innerHTML=Object.entries(CARTEL).map(([k,[t,izq]])=>`<div class="cartel ${k}"><div class="fig" aria-hidden="true"></div><div class="in"><span class="m i">${izq}</span><span class="m d">${meta}</span><span class="t${k==="puff"?" con":""}" data-t="${t}">${t}</span></div></div>`).join("");
cab.append(...n.children);
function vista(){const v=document.querySelector(".vista.activa");if(v)document.body.dataset.rz=v.id.slice(2)}
document.querySelectorAll(".vista").forEach(v=>new MutationObserver(vista).observe(v,{attributes:true,attributeFilter:["class"]}));
vista();
/* Ficha del jugador: el sello de los cromos, con dorsal y posición */
const vj=document.getElementById("v-jugadores");
function sello(){
  const f=vj.querySelector("#ficha-jug .ficha-top");if(!f||f.querySelector(".sello-j"))return;
  const d=(f.querySelector(".nota")||{}).textContent||"",p=(f.querySelector(".antetitulo")||{}).textContent||"";
  f.lastElementChild.insertAdjacentHTML("beforeend",`<span class="sello-j"><b>${esc(d.replace("Dorsal ",""))}</b>${esc(p)}</span>`);
}
new MutationObserver(sello).observe(vj,{childList:true,subtree:true});sello();
})();
