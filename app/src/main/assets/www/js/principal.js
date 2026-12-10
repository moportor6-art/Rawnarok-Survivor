'use strict';
// Arranque y bucle principal.
let ultimoT = performance.now(), fpsN = 0, fpsT = 0;
const fpsCaja = document.getElementById('fps');
function bucle(ahora) {
  requestAnimationFrame(bucle);
  // Límite de FPS (opción): 30 o 60 se salta cuadros; sin límite = la frecuencia de la pantalla
  const lim = OPC.datos.fps;
  if (lim && ahora - ultimoT < 1000 / lim - 2) return;
  const dt = Math.min(0.05, (ahora - ultimoT) / 1000);
  ultimoT = ahora;
  fpsN++;
  if (ahora - fpsT >= 500) { fpsCaja.textContent = Math.round(fpsN * 1000 / (ahora - fpsT)) + ' FPS'; fpsN = 0; fpsT = ahora; }
  fpsCaja.style.display = OPC.datos.verFps ? 'block' : 'none';
  if (G && !G.pausa && !G.fin && !G.modal && MAPA.listo) actualizar(dt);   // espera a que el mapa termine de cargar
  RENDER.dibujar();
  UI.hud(dt);
}
requestAnimationFrame(bucle);

// Botón atrás de Android: en partida pausa; en una ventana vuelve al menú; en el menú pregunta si salir
window.psBack = () => {
  if (G && !G.fin) { if (G.modal === 'opciones') UI.volverOpciones(); else if (G.modal === 'panel') PANEL.cerrar(); else if (G.modal === 'kafra' || G.modal === 'estilista' || G.modal === 'mundos') UI.ver(null) || (G.modal = null); else if (!G.modal || G.modal === 'pausa') UI.pausa(); return 'ok'; }
  if (G && G.fin) { UI.menu(); return 'ok'; }
  for (const id of ['opciones', 'seleccion', 'crear', 'mundos', 'kafra', 'salir']) if ($(id).style.display === 'flex') { UI.menu(); return 'ok'; }
  return 'exit';
};
// Al minimizar la app: pausa
window.juegoSilencio = si => { if (!si || !OPC.datos.fondoApp) AUDIO.silencio(si); if (si && G && !G.fin && !G.modal) UI.pausa(); };
document.addEventListener('visibilitychange', () => { if (document.hidden && G && !G.fin && !G.modal) UI.pausa(); });

UI.menu();
try { NATIVO && NATIVO.updBooted(); } catch (e) { /* nada */ }   // el actualizador sabe que esta versión arrancó bien
