'use strict';
// Comportamientos de monstruos (0.19.0), como en RO:
//  · Pasivo: no te persigue hasta que lo hieres, te acercas a menos de 300 px o se aburre (12 s).
//  · Grupo: aparece en manada (3-4).
//  · Invoca: llama a sus crías cada cierto tiempo (Orc Lady → Orc Baby, Thief Bug ♀ → larvas, Evil Druid → Ghoul).
//  · Ladrón: al tocarte te roba el 6% de tu zeny de la salida y huye; si lo matas, lo recuperas.
//  · Huye: con poca vida corre a esconderse unos segundos y vuelve.
const COMP = (() => {
  const T = id => (typeof id === 'string' ? id : '');
  const PASIVO = new Set(['poring', 'lunatic', 'fabre', 'drops', 'pupa', 'poporing', 'spore', 'plankton', 'wilow', 'muka', 'hode']);
  const GRUPO = { wolf: 4, desert_wolf: 4, desert_wolf_b: 3, savage: 3, thief_bug_larva: 3, orc_baby: 3 };
  const INVOCA = { orc_lady: ['orc_baby', 2, 10], thief_bug_female: ['thief_bug_larva', 2, 10], evil_druid: ['ghoul', 1, 14] };
  const LADRON = new Set(['thief_bug', 'thief_bug_male', 'thief_bug_female', 'tarou']);
  const HUYE = new Set(['lunatic', 'savage', 'condor', 'farmiliar']);
  const RADIO_DESPERTAR = 300, PACIENCIA = 12, ROBO = 0.06;   // un pasivo te nota a 300 px o se aburre a los 12 s (si no, llenarían el tope de monstruos)

  const etiquetas = id => {
    const l = [];
    if (PASIVO.has(id)) l.push('Pasivo'); if (GRUPO[id]) l.push('En grupo'); if (INVOCA[id]) l.push('Invoca crías');
    if (LADRON.has(id)) l.push('Ladrón'); if (HUYE.has(id)) l.push('Huye herido');
    return l;
  };

  // Un paso por monstruo; devuelve true si el resto de su turno (moverse y atacar) debe saltarse
  function paso(e, dt, d, dx, dy) {
    const id = e.id;
    if (e.m.fantasma || e.m.mvp) return false;
    // Ladrón huyendo con tu zeny
    if (e.robado) {
      e.reposo = false; e.huida = (e.huida || 0) + dt;
      MAPA.mover(e, -dx / d * e.m.vel * 1.5 * dt, -dy / d * e.m.vel * 1.5 * dt); e.dx = Math.sign(-dx) || e.dx;
      if (e.huida > 6 || d > 700) { e.vida = 0; G.textos.push({ x: G.P.x, y: G.P.y - 60, v: '¡Se escapó con tu zeny!', t: 1.6, miss: true }); }
      return true;
    }
    // Huye con poca vida
    if (HUYE.has(id) && !e.huyo && e.vida < e.vidaMax * 0.2) { e.huyo = true; e.huidaT = 3.5; }
    if (e.huidaT > 0) {
      e.huidaT -= dt; e.reposo = false;
      MAPA.mover(e, -dx / d * e.m.vel * 1.3 * dt, -dy / d * e.m.vel * 1.3 * dt); e.dx = Math.sign(-dx) || e.dx;
      return true;
    }
    // Invoca crías
    const iv = INVOCA[id];
    if (iv && d < 600 && G.enemigos.length < 300) {
      e.invT = (e.invT === undefined ? iv[2] * (0.4 + Math.random() * 0.6) : e.invT) - dt;
      if (e.invT <= 0) {
        e.invT = iv[2]; e.crias = e.crias || 0;
        for (let i = 0; i < iv[1] && e.crias < 6; i++) { const c = crearEn(iv[0], e.x + (i ? 22 : -22), e.y + 10); if (c) { e.crias++; c.cria = true; } }
        efecto('recovery', e.x, e.y, 0.35);
      }
    }
    // Pasivo: reposo hasta que lo hieren o te acercas
    if (PASIVO.has(id) && !e.agro) {
      e.espera = (e.espera || 0) + dt;
      if (d < RADIO_DESPERTAR || e.espera > PACIENCIA) e.agro = true;
      else { e.reposo = true; if (d > 700) reubicar(e); return true; }
    }
    e.reposo = false;
    return false;
  }
  function crearEn(id, x, y) {
    const e = crearMonstruo(id); if (!e) return null;
    if (MAPA.libre(x, y)) { e.x = x; e.y = y; }
    return e;
  }
  // Al crear: ¿cuántos extras de la manada? (se descuentan del ritmo de aparición)
  function alCrear(e) {
    const n = GRUPO[e.id]; if (!n || e.cria || G.enemigos.length > 280) return 0;
    let hechos = 0;
    for (let i = 1; i < n; i++) { const a = (i / n) * Math.PI * 2; if (crearEn(e.id, e.x + Math.cos(a) * 30, e.y + Math.sin(a) * 30)) hechos++; }
    return hechos;
  }
  // Contacto con el jugador (ladrón)
  function alTocar(e) {
    if (!LADRON.has(e.id) || e.robado || e.cria || G.zeny < 20) return;
    const z = Math.max(10, Math.round(G.zeny * ROBO)); G.zeny -= z; e.robado = z; e.huida = 0;
    G.textos.push({ x: G.P.x, y: G.P.y - 50, v: `¡Te robó ${z} z!`, t: 1.6, miss: true });
  }
  function alMorir(e) {
    if (e.robado) { G.zeny += e.robado; G.textos.push({ x: e.x, y: e.y - 40, v: `Recuperaste ${e.robado} z`, t: 1.6, hab: true }); e.robado = 0; }
  }
  return { paso, alCrear, alTocar, alMorir, etiquetas };
})();
