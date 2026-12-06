'use strict';
// Música (BGM original de Ragnarok) y efectos (.wav originales del data.grf). Nada de sonidos hechos por código.
const AUDIO = (() => {
  const vol = { musica: 0.6, efectos: 0.8 };
  try { Object.assign(vol, JSON.parse(localStorage.getItem('ro-vol') || '{}')); } catch (e) { /* nada */ }
  const musica = new Audio(); musica.loop = true;
  let ctxA = null, actual = null, callado = false;
  const buffers = {}, ultimo = {};
  function cargar(nombre) {
    if (!ctxA || buffers[nombre] !== undefined) return;
    buffers[nombre] = null;
    fetch('assets/wav/' + nombre).then(r => r.arrayBuffer()).then(a => ctxA.decodeAudioData(a)).then(b => { buffers[nombre] = b; }).catch(() => { /* sin ese sonido */ });
  }
  // El navegador solo deja sonar después de tocar la pantalla
  function iniciar() {
    if (!ctxA) {
      try { ctxA = new (window.AudioContext || window.webkitAudioContext)(); } catch (e) { return; }
      for (const id in (window.SPRITES || {})) for (const a of SPRITES[id].sonidos) for (const s of a[0] || []) if (s) cargar(s);
    }
    if (ctxA.state === 'suspended' && !callado) ctxA.resume();
    if (actual && musica.paused && !callado) musica.play().catch(() => { /* nada */ });
  }
  window.addEventListener('pointerdown', iniciar); window.addEventListener('keydown', iniciar);
  function tema(n) {
    if (actual === n) return;
    actual = n; musica.src = 'assets/bgm/' + n + '.mp3'; musica.volume = vol.musica;
    if (!callado) musica.play().catch(() => { /* espera el primer toque */ });
  }
  function sfx(nombre, v = 1) {
    if (!nombre || !ctxA || callado || vol.efectos <= 0) return;
    const ahora = performance.now();
    if (ultimo[nombre] && ahora - ultimo[nombre] < 90) return;   // con cientos de monstruos, no repetir el mismo sonido encima
    ultimo[nombre] = ahora;
    const b = buffers[nombre];
    if (b === undefined) return cargar(nombre);
    if (!b) return;
    const s = ctxA.createBufferSource(), g = ctxA.createGain();
    s.buffer = b; g.gain.value = vol.efectos * v; s.connect(g).connect(ctxA.destination); s.start();
  }
  function sonidoDe(id, acc) {
    const S = window.SPRITES && SPRITES[id], fila = S && S.sonidos[acc] && S.sonidos[acc][0];
    return fila ? fila.find(Boolean) || null : null;
  }
  function silencio(si) {
    callado = si;
    if (si) { musica.pause(); if (ctxA) ctxA.suspend(); } else iniciar();
  }
  function volumen(tipo, v) {
    vol[tipo] = v; musica.volume = vol.musica;
    try { localStorage.setItem('ro-vol', JSON.stringify(vol)); } catch (e) { /* nada */ }
  }
  return { tema, sfx, sonidoDe, silencio, volumen, vol };
})();
