'use strict';
// Tu personaje por capas, como en RO: cuerpo de la clase + cabeza (peinado) + arma, recoloreados con las paletas originales.
const PERSONAJE = (() => {
  const D = window.PJ;
  const BASE = { nombre: 'Novato', sexo: 'm', pelo: 2, colorPelo: 0, colorRopa: -1 };   // -1: ropa con su color original
  // La apariencia es del personaje activo (ro-guardado, 0.10.1); sin personaje elegido, la de por defecto
  const confPj = () => (GUARDADO.pj ? GUARDADO.pj.apariencia : null);
  const grises = {}, pintadas = new Map(), pals = {};
  let falla = false;   // si el navegador no deja leer píxeles (abrir el .html suelto en PC) se usan los sprites ya armados

  function paleta(i) {
    if (!pals[i]) { const b = atob(D.paletas[i]); const a = new Uint8Array(768); for (let k = 0; k < 768; k++) a[k] = b.charCodeAt(k); pals[i] = a; }
    return pals[i];
  }
  // Hoja de una capa pintada con una paleta (se hace una vez y se guarda)
  function hoja(capa, pal) {
    const k = capa.img + '|' + pal;
    let c = pintadas.get(k);
    if (c) return c;
    let g = grises[capa.img];
    if (!g) { g = grises[capa.img] = new Image(); g.src = 'assets/pj/' + capa.img; }
    if (!g.complete || !g.naturalWidth || falla) return null;
    c = document.createElement('canvas'); c.width = g.naturalWidth; c.height = g.naturalHeight;
    const x = c.getContext('2d', { willReadFrequently: true });
    x.drawImage(g, 0, 0);
    let px;
    try { px = x.getImageData(0, 0, c.width, c.height); } catch (e) { falla = true; return null; }
    const d = px.data, p = paleta(pal);
    for (let i = 0; i < d.length; i += 4) {
      const v = d[i];
      if (!v) { d[i + 3] = 0; continue; }
      d[i] = p[v * 3]; d[i + 1] = p[v * 3 + 1]; d[i + 2] = p[v * 3 + 2]; d[i + 3] = 255;
    }
    x.putImageData(px, 0, 0);
    pintadas.set(k, c);
    return c;
  }
  const actual = () => confPj() || BASE;
  function capas(clase, c = actual()) {
    return { cuerpo: D.cuerpo[clase + '_' + c.sexo], cabeza: D.cabeza[c.sexo + '_' + c.pelo], arma: D.arma[clase + '_' + c.sexo] };
  }
  // Dibuja el personaje con los pies en (x, y). Devuelve false si todavía no está listo (entonces se usa el sprite armado).
  function dibujar(ctx, clase, acc, dir, t, x, y, unaVez = false, E = 0.6, c = actual()) {
    const C = capas(clase, c);
    if (!C.cuerpo || !C.cabeza) return false;
    const palC = c.colorRopa >= 0 && C.cuerpo.ropa[c.colorRopa] !== undefined ? C.cuerpo.ropa[c.colorRopa] : C.cuerpo.pal;
    const hc = hoja(C.cuerpo, palC), hh = hoja(C.cabeza, C.cabeza.pelo[c.colorPelo] ?? C.cabeza.pal), ha = C.arma && hoja(C.arma, C.arma.pal);
    if (!hc || !hh) return false;
    const fila = (C.cuerpo.acciones[acc] || C.cuerpo.acciones[0])[dir];
    if (!fila || !fila.length) return true;
    const ms = Math.max(acc === 1 ? 70 : 50, C.cuerpo.ms[acc] || 100);
    let i = Math.floor(t * 1000 / ms);
    i = unaVez ? Math.min(fila.length - 1, i) : i % fila.length;
    // Quieto (0) y sentado (2) no son animaciones en RO: sus 3 cuadros son la cabeza mirando al frente, a la izquierda
    // y a la derecha, y el cliente elige uno. Recorrerlos con el tiempo hacía que la cara se moviera sola.
    if (acc === 0 || acc === 2) i = 0;
    const b = C.cuerpo.cuadros[fila[i]];
    if (!b) return true;
    const pinta = (h, q, dx = 0, dy = 0) => { if (h && q) ctx.drawImage(h, q[0], q[1], q[2], q[3], x + (dx - q[4]) * E, y + (dy - q[5]) * E, q[2] * E, q[3] * E); };
    const deLista = (capa, h) => { if (!capa || !h) return null; const f = (capa.acciones[acc] || [])[dir]; return f && f.length ? capa.cuadros[f[i % f.length]] : null; };
    const qa = ha ? deLista(C.arma, ha) : null, qh = deLista(C.cabeza, hh);
    const detras = dir >= 2 && dir <= 5;   // de espaldas el arma queda detrás del cuerpo
    if (detras) pinta(ha, qa);
    pinta(hc, b);
    if (qh) pinta(hh, qh, b[6] - qh[6], b[7] - qh[7]);   // la cabeza se pega al cuello por su anclaje
    if (!detras) pinta(ha, qa);
    return true;
  }
  function guardar(nuevo) {
    if (!GUARDADO.pj) return;
    GUARDADO.pj.apariencia = Object.assign({}, BASE, nuevo);
    GUARDADO.guardar();
  }
  const opciones = {
    peinados: Object.keys(D.cabeza).filter(k => k.startsWith('m_')).map(k => +k.slice(2)).sort((a, b) => a - b),
    coloresPelo: 9,
    coloresRopa: clase => D.cuerpo[clase + '_' + actual().sexo].ropa.length,
  };
  return { dibujar, guardar, opciones, get conf() { return confPj(); }, get actual() { return actual(); }, BASE };
})();
