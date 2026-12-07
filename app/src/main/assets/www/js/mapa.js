'use strict';
// Mapa real (generado con tools/hacer_mapa.py): suelo en mosaicos, objetos con profundidad, colisión y caminos.
const MAPA = (() => {
  let M = null, id = null, col = null, hojas = [];
  const mosaicos = new Map();   // "i_j" -> Image (se cargan y se sueltan según la cámara)

  function cargar(nuevo) {
    if (id === nuevo) return;
    id = nuevo; M = window.MAPAS[nuevo]; mosaicos.clear();
    const bin = atob(M.col.bits), n = M.col.w * M.col.h;
    col = new Uint8Array(n);
    for (let i = 0; i < n; i++) col[i] = (bin.charCodeAt(i >> 3) >> (7 - (i & 7))) & 1;
    hojas = [];
    for (let h = 0; h < M.hojas; h++) { const im = new Image(); im.src = `assets/mapas/${nuevo}/h${h}.webp`; hojas.push(im); }
  }
  const libre = (x, y) => {
    const cx = Math.floor(x / M.col.paso), cy = Math.floor(y / M.col.paso);
    return cx >= 0 && cy >= 0 && cx < M.col.w && cy < M.col.h && col[cx + cy * M.col.w] === 1;
  };

  // Campo de distancias hacia el jugador (BFS en una zona alrededor), para que los monstruos rodeen árboles y acantilados
  const R = 90, LADO = R * 2 + 1;
  const dist = new Int32Array(LADO * LADO), cola = new Int32Array(LADO * LADO);
  let ox = 0, oy = 0, campoT = 0;
  function campo(px, py) {
    const p = M.col.paso; ox = Math.floor(px / p) - R; oy = Math.floor(py / p) - R;
    dist.fill(-1);
    let ini = 0, fin = 0;
    const s = R + R * LADO; dist[s] = 0; cola[fin++] = s;
    while (ini < fin) {
      const k = cola[ini++], x = k % LADO, y = (k / LADO) | 0, d = dist[k] + 1;
      for (let dy = -1; dy <= 1; dy++) for (let dx = -1; dx <= 1; dx++) {
        if (!dx && !dy) continue;
        const nx = x + dx, ny = y + dy;
        if (nx < 0 || ny < 0 || nx >= LADO || ny >= LADO) continue;
        const nk = nx + ny * LADO;
        if (dist[nk] >= 0) continue;
        const gx = nx + ox, gy = ny + oy;
        if (gx < 0 || gy < 0 || gx >= M.col.w || gy >= M.col.h || !col[gx + gy * M.col.w]) continue;
        if (dx && dy && (!col[(x + ox + dx) + (y + oy) * M.col.w] || !col[(x + ox) + (y + oy + dy) * M.col.w])) continue;   // sin cortar esquinas
        dist[nk] = d; cola[fin++] = nk;
      }
    }
  }
  function actualizarCampo(dt, px, py) { if ((campoT -= dt) <= 0) { campoT = 0.25; campo(px, py); } }
  const distEn = (x, y) => {
    const cx = Math.floor(x / M.col.paso) - ox, cy = Math.floor(y / M.col.paso) - oy;
    return cx < 0 || cy < 0 || cx >= LADO || cy >= LADO ? -1 : dist[cx + cy * LADO];
  };
  // Dirección para llegar al jugador desde (x, y); null si está fuera de la zona (entonces va en línea recta)
  function rumbo(x, y) {
    const p = M.col.paso, cx = Math.floor(x / p) - ox, cy = Math.floor(y / p) - oy;
    if (cx < 1 || cy < 1 || cx >= LADO - 1 || cy >= LADO - 1) return null;
    const d0 = dist[cx + cy * LADO];
    if (d0 >= 0 && d0 <= 1) return null;   // ya está al lado: directo
    // Sin camino (lo empujaron a una orilla o a un rincón): busca la celda con camino más cercana, hasta 2 celdas
    let mejor = d0 < 0 ? Infinity : d0, bx = 0, by = 0;
    const alc = d0 < 0 ? 2 : 1;
    for (let dy = -alc; dy <= alc; dy++) for (let dx = -alc; dx <= alc; dx++) {
      const nx = cx + dx, ny = cy + dy;
      if (nx < 0 || ny < 0 || nx >= LADO || ny >= LADO) continue;
      const d = dist[nx + ny * LADO];
      if (d >= 0 && d < mejor) { mejor = d; bx = dx; by = dy; }
    }
    if (!bx && !by) return null;
    // apunta al centro de la casilla vecina
    const tx = (cx + bx + ox + 0.5) * p - x, ty = (cy + by + oy + 0.5) * p - y, l = Math.hypot(tx, ty) || 1;
    return { x: tx / l, y: ty / l };
  }
  // Mover con colisión, probando cada eje por separado para deslizarse por las orillas
  function mover(e, dx, dy) {
    if (libre(e.x + dx, e.y)) e.x += dx;
    if (libre(e.x, e.y + dy)) e.y += dy;
  }

  // ---- Dibujo ----
  function mosaico(i, j) {
    const k = i + '_' + j;
    let im = mosaicos.get(k);
    if (!im) { im = new Image(); im.src = `assets/mapas/${id}/${k}.webp`; mosaicos.set(k, im); }
    return im;
  }
  function dibujarSuelo(ctx, x0, y0, w, h) {
    ctx.fillStyle = '#1d3a4a'; ctx.fillRect(x0, y0, w, h);
    const T = M.tam, i0 = Math.max(0, Math.floor(x0 / T)), j0 = Math.max(0, Math.floor(y0 / T));
    const i1 = Math.min(M.cols - 1, Math.floor((x0 + w) / T)), j1 = Math.min(M.filas - 1, Math.floor((y0 + h) / T));
    for (let j = j0; j <= j1; j++) for (let i = i0; i <= i1; i++) {
      const im = mosaico(i, j);
      if (im.complete && im.naturalWidth) ctx.drawImage(im, i * T, j * T, T + 0.5, T + 0.5);   // +0.5 para que no se vean costuras
    }
    // Suelta los mosaicos lejanos para no llenar la memoria del teléfono
    if (mosaicos.size > 16) for (const k of mosaicos.keys()) {
      const [i, j] = k.split('_').map(Number);
      if (i < i0 - 1 || i > i1 + 1 || j < j0 - 1 || j > j1 + 1) mosaicos.delete(k);
    }
  }
  // Objetos visibles, para ordenarlos junto con personajes y monstruos por su base
  function objetosVisibles(x0, y0, w, h) {
    const l = [];
    for (const o of M.objetos) if (o[5] < x0 + w && o[5] + o[3] > x0 && o[6] < y0 + h && o[6] + o[4] > y0) l.push(o);
    return l;
  }
  function dibujarObjeto(ctx, o) {
    const im = hojas[o[0]];
    if (im.complete && im.naturalWidth) ctx.drawImage(im, o[1], o[2], o[3], o[4], o[5], o[6], o[3], o[4]);
  }

  return { cargar, libre, mover, rumbo, distEn, actualizarCampo, dibujarSuelo, objetosVisibles, dibujarObjeto,
           get datos() { return M; } };
})();
