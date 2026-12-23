/* Estilo riso del Diario Puff: lo poco que no se puede hacer solo con CSS. Sin este fichero la app funciona igual. */
(function(){
"use strict";
const cab=document.querySelector(".cab");if(!cab||!document.documentElement.classList.contains("riso"))return;
/* Cabecera: la misma en todas las pestañas. La de siempre queda oculta. */
cab.insertAdjacentHTML("beforeend",'<div class="cartel"><span class="t">Diario Puff</span></div>');
})();
