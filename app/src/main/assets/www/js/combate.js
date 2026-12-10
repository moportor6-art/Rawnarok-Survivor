'use strict';
// Combate de RO (0.14): elementos, tamaño, raza y DEF/MDEF de los monstruos (rAthena, js/combate-datos.js), penalización por tamaño del arma,
// estados alterados del jugador (con curas), flechas con elemento y monstruos de ataque a distancia.
const COMBATE = (() => {
  // ---- Elementos: tabla de nivel 1 de RO (ataque × defensa), en %; los niveles altos se acentúan ----
  const EL = ['Neutral', 'Water', 'Earth', 'Fire', 'Wind', 'Poison', 'Holy', 'Dark', 'Ghost', 'Undead'];
  const NOM_EL = { Neutral: 'Neutro', Water: 'Agua', Earth: 'Tierra', Fire: 'Fuego', Wind: 'Viento', Poison: 'Veneno', Holy: 'Sagrado', Dark: 'Sombra', Ghost: 'Fantasma', Undead: 'No-muerto' };
  const TABLA = {
    Neutral: [100, 100, 100, 100, 100, 100, 100, 100, 70, 100],
    Water:   [100, 25, 100, 150, 50, 100, 75, 100, 100, 100],
    Earth:   [100, 100, 25, 50, 150, 125, 75, 100, 100, 100],
    Fire:    [100, 50, 150, 25, 100, 100, 75, 100, 100, 125],
    Wind:    [100, 150, 50, 100, 25, 100, 75, 100, 100, 100],
    Poison:  [100, 100, 125, 125, 125, 0, 75, 50, 100, 50],
    Holy:    [100, 100, 100, 100, 100, 100, 0, 125, 100, 150],
    Dark:    [100, 100, 100, 100, 100, 50, 125, 0, 100, 0],
    Ghost:   [70, 100, 100, 100, 100, 100, 75, 125, 150, 100],
    Undead:  [100, 100, 100, 100, 100, 50, 100, 100, 100, 0],
  };
  function porElemento(atk, def, nivel) {
    const b = (TABLA[atk] || TABLA.Neutral)[Math.max(0, EL.indexOf(def))] / 100, n = Math.max(1, nivel || 1) - 1;
    return b < 1 ? Math.max(0, 1 - (1 - b) * (1 + n * 0.25)) : b > 1 ? 1 + (b - 1) * (1 + n * 0.35) : 1;
  }
  const ELEM_HAB = { firebolt: 'Fire', coldbolt: 'Water', firewall: 'Fire', stormgust: 'Water', meteor: 'Fire', vermilion: 'Wind', luz: 'Holy', ruwach: 'Holy', magnus: 'Holy',
                     sanctuary: 'Holy', blitz: 'Wind', claymore: 'Fire', landmine: 'Earth', envenenar: 'Poison', venomdust: 'Poison', piedra: 'Earth' };
  const elementoHab = id => ELEM_HAB[id] || 'Neutral';
  const DEF = { Neutral: 1, d: 0 };
  const ro = e => MOB_RO[e.spr] || { e: 'Neutral', l: 1, t: 'Medium', r: 'Formless', d: 0, m: 0, a: 1 };
  const NOM_RAZA = { Formless: 'Amorfo', Undead: 'No-muerto', Brute: 'Bestia', Plant: 'Planta', Insect: 'Insecto', Fish: 'Pez', Demon: 'Demonio', Demihuman: 'Humanoide', Angel: 'Ángel', Dragon: 'Dragón' };
  const NOM_TAM = { Small: 'Pequeño', Medium: 'Mediano', Large: 'Grande' };
  const info = e => { const r = ro(e); return `${NOM_EL[r.e] || r.e} ${r.l} · ${NOM_RAZA[r.r] || r.r} · ${NOM_TAM[r.t] || r.t}`; };

  // ---- Tamaño: cada tipo de arma pega distinto según el tamaño del monstruo (RO pre-renewal: pequeño/mediano/grande, %) ----
  const TAM_ARMA = { Dagger: [100, 75, 50], '1hSword': [75, 100, 75], '2hSword': [75, 75, 100], '1hSpear': [75, 75, 100], '2hSpear': [75, 75, 100], '1hAxe': [50, 75, 100], '2hAxe': [50, 75, 100],
                     Mace: [75, 100, 100], Staff: [100, 100, 100], '2hStaff': [100, 100, 100], Bow: [100, 100, 75], Katar: [75, 100, 75], Knuckle: [100, 100, 75], Book: [100, 100, 50],
                     Whip: [75, 100, 50], Musical: [75, 100, 75] };
  const TAM_IDX = { Small: 0, Medium: 1, Large: 2 };
  const armaActiva = () => (typeof EQUIPO !== 'undefined' ? EQUIPO.piezas().find(i => ITEMS_EQ[i.id].t === 'arma') : null);

  // Multiplicador total de un golpe (elemento, tamaño del arma, raza, tamaño, DEF del monstruo). rel = lo que hizo el elemento.
  function golpe(e, fis, ef) {
    const r = ro(e), D = G.D, m = D.mod || {};
    if (G.P.est && G.P.est.ceguera > 0 && Math.random() < 0.3) return { fallo: true };
    const rel = porElemento(ef.el || 'Neutral', r.e, r.l);
    let mult = rel;
    if (fis) {
      const w = armaActiva(), t = w && TAM_ARMA[ITEMS_EQ[w.id].s];
      if (t) mult *= t[TAM_IDX[r.t] || 1] / 100;
      mult *= 1 - Math.min(0.7, r.d * 0.006);
    } else mult *= 1 - Math.min(0.7, r.m * 0.004);
    mult *= 1 + (m['raza_' + r.r] || 0) + (m['tam_' + r.t] || 0);
    return { mult, rel };
  }

  // ---- Estados alterados del jugador ----
  const ESTADOS = {
    veneno:    { nombre: 'Veneno', dur: 12, color: '#b36bff', res: 'vit' },
    aturdir:   { nombre: 'Aturdido', dur: 1.5, color: '#ffd84a', res: 'vit' },
    congelar:  { nombre: 'Congelado', dur: 2.5, color: '#7fd8ff', res: 'vit' },
    silencio:  { nombre: 'Silencio', dur: 6, color: '#cfcfcf', res: 'int' },
    maldicion: { nombre: 'Maldición', dur: 8, color: '#8a4fd0', res: 'int' },
    ceguera:   { nombre: 'Ceguera', dur: 8, color: '#9aa0b0', res: 'int' },
  };
  // Qué estados provocan los monstruos (inspirado en sus habilidades de RO) y con qué probabilidad por golpe
  const MOB_EST = {
    poison_spore: [['veneno', 0.3]], poporing: [['veneno', 0.15]], scorpion: [['veneno', 0.2]], golden_bug: [['veneno', 0.2]], horn: [['veneno', 0.1]],
    savage: [['aturdir', 0.08]], bigfoot: [['aturdir', 0.08]], high_orc: [['aturdir', 0.1]], ork_warrior: [['aturdir', 0.08]], ork_hero: [['aturdir', 0.15]], eddga: [['aturdir', 0.15]], osiris: [['aturdir', 0.1]],
    condor: [['ceguera', 0.12]], rocker: [['ceguera', 0.08]], wraith: [['ceguera', 0.1], ['maldicion', 0.12]], phreeoni: [['ceguera', 0.1]],
    ghoul: [['maldicion', 0.15]], mummy: [['maldicion', 0.15]], evil_druid: [['maldicion', 0.2], ['silencio', 0.15]], dark_lord: [['maldicion', 0.25], ['congelar', 0.1]],
    raydric: [['silencio', 0.1]], khalitzburg: [['silencio', 0.1]], bloody_knight: [['congelar', 0.1]], moonlight: [['congelar', 0.08]], baphomet: [['aturdir', 0.12]],
  };
  const est = () => (G.P.est || (G.P.est = {}));
  function infligir(tipo, prob, dur) {
    const E = ESTADOS[tipo], a = G.D.a; if (!E || G.fin) return false;
    const res = Math.min(0.8, (a[E.res] || 0) / 100 + a.luk / 200);
    if (Math.random() >= prob * (1 - res)) return false;
    const s = est(); s[tipo] = Math.max(s[tipo] || 0, dur || E.dur);
    G.textos.push({ x: G.P.x, y: G.P.y - 56, v: '¡' + E.nombre + '!', t: 1.1, hab: true, estado: E.color });
    return true;
  }
  function alGolpear(e) {   // un monstruo te acertó: puede dejarte un estado
    const l = MOB_EST[e.spr]; if (!l) return;
    for (const [t, p] of l) if (infligir(t, p * (e.m.jefe ? 1.3 : 1))) break;
  }
  function curar(lista) {
    const s = est(); let n = 0;
    for (const t of lista) if (s[t] > 0) { delete s[t]; n++; }
    return n;
  }
  function actualizar(dt) {   // cada cuadro: veneno, temporizadores
    const P = G.P, s = P.est; if (!s) return;
    for (const t in s) { s[t] -= dt; if (s[t] <= 0) delete s[t]; }
    if (s.veneno > 0 && P.vida > 1) P.vida = Math.max(1, P.vida - G.D.vidaMax * 0.015 * dt);   // como en RO: el veneno no mata
  }
  const inmovil = () => { const s = G.P.est; return !!s && (s.aturdir > 0 || s.congelar > 0); };
  const silenciado = () => { const s = G.P.est; return !!s && s.silencio > 0; };
  const factorVel = () => { const s = G.P.est; return s && s.maldicion > 0 ? 0.7 : 1; };
  function hudTxt() {
    const s = G.P.est || {}, l = [];
    for (const t in s) if (s[t] > 0) l.push(`<span style="color:${ESTADOS[t].color}">${ESTADOS[t].nombre} ${Math.ceil(s[t])}</span>`);
    const a = flechaActiva();
    if (usaArco()) l.push(`<span style="color:#ffe9a0">Flechas ${a ? a.n : 0}</span>`);
    return l.join(' · ');
  }

  // ---- Flechas: las habilidades de arco gastan 1 flecha cada 4 disparos; sin flechas pegan la mitad ----
  const FLECHAS = { flecha: ['Neutral', 25], flecha_plata: ['Holy', 30], flecha_fuego: ['Fire', 30], flecha_acero: ['Neutral', 35], flecha_cristal: ['Water', 30],
                    flecha_viento: ['Wind', 30], flecha_piedra: ['Earth', 30], flecha_veneno: ['Poison', 30] };
  const HAB_FLECHA = ['doble', 'lluvia', 'carga'];
  const esFlecha = id => HAB_FLECHA.includes(id);
  const bolsa = () => CUENTA.datos.inventario || (CUENTA.datos.inventario = {});
  function flechaActiva() {
    const b = bolsa(); let id = CUENTA.datos.flecha;
    if (!id || !FLECHAS[id] || !(b[id] > 0)) id = Object.keys(FLECHAS).find(k => b[k] > 0);   // si se acabó la elegida, usa otra
    return id ? { id, n: b[id], el: FLECHAS[id][0], mult: 1 + FLECHAS[id][1] * 0.004 } : null;
  }
  const usaArco = () => { const w = armaActiva(); return !!w && ITEMS_EQ[w.id].s === 'Bow'; };
  function municion(id) {   // para usarHabilidad: null si no es habilidad de flechas o no llevas arco
    if (!esFlecha(id) || !usaArco()) return null;
    const a = flechaActiva();
    if (a) return { mult: a.mult, el: a.el };
    if ((G.sinFlechas || 0) <= G.t) { G.sinFlechas = G.t + 8; G.textos.push({ x: G.P.x, y: G.P.y - 50, v: 'Sin flechas', t: 1.2, miss: true }); }
    return { mult: 0.5, el: 'Neutral' };
  }
  function alUsar(id) { if (esFlecha(id) && usaArco()) gastarFlecha(); }
  function asegurar() {   // primera vez con un arco: un carcaj de flechas de regalo
    const c = CUENTA.datos;
    if (usaArco() && !c.flechasDadas) { c.flechasDadas = true; bolsa().flecha = (bolsa().flecha || 0) + 300; GUARDADO.guardar(); }
  }
  function gastarFlecha() {
    G.disparos = (G.disparos || 0) + 1; if (G.disparos % 4) return;
    const a = flechaActiva(); if (!a) return;
    bolsa()[a.id]--; if (!bolsa()[a.id]) GUARDADO.guardar();
  }

  // ---- Monstruos de ataque a distancia (arqueros y magos) ----
  const RANGO = { orc_archer: { rango: 300, cd: 1.7, mag: false, k: 1.0, color: '#d9c27a' }, evil_druid: { rango: 330, cd: 2.2, mag: true, k: 1.2, color: '#b36bff' },
                  dark_lord: { rango: 380, cd: 2.4, mag: true, k: 0.9, color: '#6a2fb0' } };
  const rango = e => RANGO[e.spr] || null;
  function disparar(e, rg) {
    const P = G.P, a = Math.atan2(P.y - e.y, P.x - e.x), v = rg.mag ? 230 : 320;
    (G.proyMon || (G.proyMon = [])).push({ x: e.x, y: e.y - 14, vx: Math.cos(a) * v, vy: Math.sin(a) * v, t: 1.6, dano: e.dano * rg.k, mag: rg.mag, flecha: !rg.mag, color: rg.color, r: rg.mag ? 7 : 3, e });
    AUDIO.sfx(AUDIO.sonidoDe(e.spr, 2), 0.4, 'monstruo');
  }
  function proyectiles(dt) {
    const l = G.proyMon; if (!l || !l.length) return;
    const P = G.P;
    for (const p of l) {
      p.x += p.vx * dt; p.y += p.vy * dt; p.t -= dt;
      if (p.t > 0 && Math.hypot(P.x - p.x, P.y - 12 - p.y) < 18 + p.r) { herirJugador(p.dano, p.e, p.mag ? 'mag' : 'fis'); p.t = 0; if (p.mag) efecto('coldbolt', P.x, P.y, 0.5); }
    }
    G.proyMon = l.filter(p => p.t > 0);
  }

  return { golpe, elementoHab, info, ro, infligir, alGolpear, curar, actualizar, inmovil, silenciado, factorVel, hudTxt, ESTADOS, FLECHAS, esFlecha, flechaActiva, gastarFlecha,
           rango, disparar, proyectiles, municion, alUsar, asegurar, usaArco, NOM_EL, NOM_RAZA, NOM_TAM, porElemento, TAM_ARMA, MOB_EST, RANGO };
})();
