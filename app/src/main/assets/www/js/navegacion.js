'use strict';
// Minimapa y Navegación (0.10.4): minimapa en el HUD con puntos, y una lista de destinos con flecha guía por el camino real.
// Versión provisional: usa las ventanas de RO ya incluidas; las piezas originales (navigation_interface3, navi_map) llegan con el .grf.
const NAV = (() => {
  const CAT = ['Servicios', 'Comerciantes', 'Cambio de clase', 'Salidas', 'Otros'];
  const imgs = {};
  // El minimapa original trae el fondo en magenta: se pasa a transparente una sola vez
  const imagen = id => {
    if (!imgs[id]) { const i = new Image(); i.src = `assets/ui/minimapas/${id}.webp`; imgs[id] = { i, cv: null }; }
    const o = imgs[id];
    if (!o.cv && o.i.complete && o.i.naturalWidth) {
      const cv = document.createElement('canvas'); cv.width = o.i.naturalWidth; cv.height = o.i.naturalHeight;
      const c = cv.getContext('2d'); c.drawImage(o.i, 0, 0);
      try {
        const d = c.getImageData(0, 0, cv.width, cv.height), p = d.data;
        for (let k = 0; k < p.length; k += 4) if (p[k] > 200 && p[k + 1] < 60 && p[k + 2] > 200) p[k + 3] = 0;
        c.putImageData(d, 0, 0);
      } catch (e) { /* si el navegador no deja leer los píxeles, se dibuja tal cual */ }
      o.cv = cv;
    }
    return o.cv;
  };
  const COLOR = { kafra: '#5fe08a', vendedor: '#ffd84a', herrero: '#6fc6ff', estilista: '#6fc6ff', instructor: '#6fc6ff', mascotas: '#6fc6ff', maestro: '#c58aff', proximamente: '#9aa3b5' };

  function destinos() {   // [{ nombre, cat, x, y }]
    const l = [], pts = MAPA.datos.puntos || {};
    if (G.ciudad) {
      for (const n of G.npcs || []) l.push({ nombre: n.nombre, cat: n.cat || 'Otros', x: n.x, y: n.y, n });
      const C = CIUDADES[G.ciudad];
      for (const p of C.puertas) if (pts[p.punto]) l.push({ nombre: p.nombre, cat: 'Salidas', x: pts[p.punto][0], y: pts[p.punto][1] });
      for (const p of C.cerradas) if (pts[p.punto]) l.push({ nombre: p.nombre + ' (Próximamente)', cat: 'Salidas', x: pts[p.punto][0], y: pts[p.punto][1] });
    } else {
      const R = REGRESOS[G.mapa], q = R && pts[R.punto];
      if (q) l.push({ nombre: R.nombre, cat: 'Salidas', x: q[0], y: q[1] });
    }
    return l;
  }
  function ir(d) {
    if (!MAPA.irA(d.x, d.y)) { G.aviso = { txt: 'No hay camino hasta ahí', t: 2, chico: true }; return; }
    G.nav = { nombre: d.nombre, x: d.x, y: d.y, npc: d.n || null };
    PANEL.cerrar();
  }
  function cancelar() { G.nav = null; MAPA.limpiarNav(); }
  function recalcular() { if (G && G.nav) MAPA.irA(G.nav.x, G.nav.y); }

  let catSel = 'Servicios';
  function abrir() {
    if (!G || G.modal) return;
    const l = destinos(); if (!l.length) return;
    const cats = CAT.filter(c => l.some(d => d.cat === c)); if (!cats.includes(catSel)) catSel = cats[0];
    PANEL.abrir({ titulo: 'Navegación', texto: 'Elige un destino: te guiará una flecha por el camino.', cuerpo: c => {
      const tabs = document.createElement('div'); tabs.className = 'k-tabs'; tabs.style.justifyContent = 'center';
      for (const k of cats) { const b = document.createElement('button'); b.textContent = k; b.classList.toggle('activo', k === catSel); b.onclick = () => { catSel = k; PANEL.cerrar(); abrir(); }; tabs.appendChild(b); }
      c.appendChild(tabs);
      const caja = document.createElement('div'); caja.className = 'lista-inv';
      const pos = G.P;
      for (const d of l.filter(d => d.cat === catSel).sort((a, b) => Math.hypot(a.x - pos.x, a.y - pos.y) - Math.hypot(b.x - pos.x, b.y - pos.y))) {
        const f = document.createElement('div'); f.className = 'k-fila';
        f.innerHTML = '<div class="k-txt"><b></b><br><span></span></div><button>Ir</button>';
        f.querySelector('b').textContent = d.nombre; f.querySelector('span').textContent = `a ${Math.round(Math.hypot(d.x - pos.x, d.y - pos.y) / 19.2)} m`;
        f.querySelector('button').onclick = () => ir(d); caja.appendChild(f);
      }
      c.appendChild(caja);
    }, opciones: G.nav ? [{ txt: 'Quitar guía', fn: () => { cancelar(); PANEL.cerrar(); } }] : [] });
  }

  // Cada 0.1 s desde el HUD / cada cuadro desde la ciudad: llegada al destino
  function actualizar() {
    const N = G && G.nav; if (!N) return;
    if (Math.hypot(G.P.x - N.x, G.P.y - N.y) < 70) {
      G.aviso = { txt: 'Llegaste: ' + N.nombre, t: 2, chico: true };
      const n = N.npc; cancelar();
    }
  }

  // Flecha guía sobre el jugador y marcador en el destino (en coordenadas del mundo)
  function dibujar(ctx, P, t) {
    const N = G.nav; if (!N || !MAPA.hayNav()) return;
    const q = MAPA.rumboNav(P.x, P.y);
    if (q) {
      const a = Math.atan2(q[1] - P.y, q[0] - P.x), r = 52;
      ctx.save(); ctx.translate(P.x + Math.cos(a) * r, P.y - 26 + Math.sin(a) * r * 0.6); ctx.rotate(a);
      ctx.globalAlpha = 0.95; ctx.fillStyle = '#ffd84a'; ctx.strokeStyle = '#3a2800'; ctx.lineWidth = 2.5; ctx.lineJoin = 'round';
      ctx.beginPath(); ctx.moveTo(15, 0); ctx.lineTo(-6, -11); ctx.lineTo(-1, 0); ctx.lineTo(-6, 11); ctx.closePath(); ctx.fill(); ctx.stroke();
      ctx.restore();
    }
    const b = Math.sin(t * 6) * 5;   // marcador que salta sobre el destino
    ctx.save(); ctx.translate(N.x, N.y - 74 + b);
    ctx.fillStyle = '#ff5a3c'; ctx.strokeStyle = '#fff'; ctx.lineWidth = 2.5;
    ctx.beginPath(); ctx.moveTo(0, 14); ctx.lineTo(-11, -4); ctx.lineTo(11, -4); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.restore();
  }

  // ---- Minimapa del HUD ----
  function minimapa() {
    const cv = $('h-mini'); if (!cv || !G) return;
    const c = cv.getContext('2d'), S = cv.width, M = MAPA.datos, im = imagen(G.mapa);
    c.clearRect(0, 0, S, S);
    if (im) c.drawImage(im, 0, 0, S, S); else { c.fillStyle = '#1c2438'; c.fillRect(0, 0, S, S); }
    if (!M) return;
    const px = x => x / M.ancho * S, py = y => y / M.alto * S;
    const punto = (x, y, col, r = 2.5) => { c.fillStyle = col; c.strokeStyle = '#000'; c.lineWidth = 1; c.beginPath(); c.arc(px(x), py(y), r, 0, 7); c.fill(); c.stroke(); };
    const pts = M.puntos || {};
    if (G.ciudad) {
      for (const n of G.npcs || []) if (n.rol !== 'proximamente') punto(n.x, n.y, COLOR[n.rol] || '#9aa3b5', 2.3);
      for (const p of CIUDADES[G.ciudad].puertas) if (pts[p.punto]) punto(pts[p.punto][0], pts[p.punto][1], '#ff4a4a', 3.5);
    } else {
      const R = REGRESOS[G.mapa]; if (R && pts[R.punto]) punto(pts[R.punto][0], pts[R.punto][1], '#ff4a4a', 3.5);
      if (G.jefe && G.jefe.vida > 0) punto(G.jefe.x, G.jefe.y, '#ff8a2a', 3.5);
    }
    if (G.nav) { c.strokeStyle = '#ffd84a'; c.lineWidth = 2; c.beginPath(); c.arc(px(G.nav.x), py(G.nav.y), 5 + (Math.sin(G.t * 6) + 1), 0, 7); c.stroke(); }
    const P = G.P; punto(P.x, P.y, (Math.floor(performance.now() / 300) % 2) ? '#fff' : '#ffe14a', 3.5);
  }
  function hud() {
    minimapa();
    const N = G && G.nav, el = $('h-navinfo');
    el.style.display = N ? 'flex' : 'none';
    if (N) { const d = MAPA.distNav(G.P.x, G.P.y); $('h-navtxt').textContent = `${N.nombre} · ${d < 0 ? '—' : Math.round(d / 19.2) + ' m'}`; }
  }
  return { abrir, cancelar, recalcular, actualizar, dibujar, hud, destinos };
})();
