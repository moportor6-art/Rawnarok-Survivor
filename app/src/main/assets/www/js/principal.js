'use strict';
// Arranque y bucle principal.
let ultimoT = performance.now();
function bucle(ahora) {
  requestAnimationFrame(bucle);
  const dt = Math.min(0.05, (ahora - ultimoT) / 1000);
  ultimoT = ahora;
  if (G && !G.pausa && !G.fin && !G.modal) actualizar(dt);
  RENDER.dibujar();
  UI.hud(dt);
}
requestAnimationFrame(bucle);

// Botón atrás de Android: en partida pausa; en una ventana vuelve al menú; en el menú pregunta si salir
window.psBack = () => {
  if (G && !G.fin) { if (!G.modal || G.modal === 'pausa') UI.pausa(); return 'ok'; }
  if (G && G.fin) { UI.menu(); return 'ok'; }
  for (const id of ['opciones', 'crear', 'mundos', 'kafra', 'salir']) if ($(id).style.display === 'flex') { UI.menu(); return 'ok'; }
  return 'exit';
};
// Al minimizar la app: pausa
window.juegoSilencio = si => { AUDIO.silencio(si); if (si && G && !G.fin && !G.modal) UI.pausa(); };
document.addEventListener('visibilitychange', () => { if (document.hidden && G && !G.fin && !G.modal) UI.pausa(); });

UI.menu();
try { NATIVO && NATIVO.updBooted(); } catch (e) { /* nada */ }   // el actualizador sabe que esta versión arrancó bien
