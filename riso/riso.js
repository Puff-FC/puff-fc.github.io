/* Estilo riso del Diario Puff: lo poco que no se puede hacer solo con CSS. Sin este fichero la app funciona igual. */
(function(){
"use strict";
const cab=document.querySelector(".cab");if(!cab||!document.documentElement.classList.contains("riso"))return;
/* Cabecera: el nombre de la pestaña. La temporada y la jornada se leen de la cabecera de siempre, que queda oculta. */
const meta=(document.querySelector("#cab-meta .cab-corta")||{}).innerHTML||"";
const TITULO={portada:"Diario Puff",puff:"Puff FC",jugadores:"Jugadores",liga:"Liga",rivales:"Rivales"};
cab.insertAdjacentHTML("beforeend",Object.entries(TITULO).map(([k,t])=>`<div class="cartel ${k}"><span class="t">${t}</span><span class="m">${meta}</span></div>`).join(""));
function vista(){const v=document.querySelector(".vista.activa");if(v)document.body.dataset.rz=v.id.slice(2)}
document.querySelectorAll(".vista").forEach(v=>new MutationObserver(vista).observe(v,{attributes:true,attributeFilter:["class"]}));
vista();
})();
