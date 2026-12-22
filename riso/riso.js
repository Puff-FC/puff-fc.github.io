/* Estilo riso del Diario Puff: lo poco que no se puede hacer solo con CSS. Sin este fichero la app funciona igual. */
(function(){
"use strict";
const cab=document.querySelector(".cab");if(!cab||!document.documentElement.classList.contains("riso"))return;
/* Los marcadores de la jornada van arriba del todo y debajo, el nombre de la pestaña */
const marcadores=document.querySelector(".ticker");if(marcadores)cab.before(marcadores);
const TITULO={portada:"Diario Puff",puff:"Puff FC",jugadores:"Jugadores",liga:"La Liga",rivales:"Rivales"};
cab.insertAdjacentHTML("beforeend",Object.entries(TITULO).map(([k,t])=>`<div class="cartel ${k}"><span class="t">${t}</span></div>`).join(""));
function vista(){const v=document.querySelector(".vista.activa");if(v)document.body.dataset.rz=v.id.slice(2)}
document.querySelectorAll(".vista").forEach(v=>new MutationObserver(vista).observe(v,{attributes:true,attributeFilter:["class"]}));
vista();
})();
