'use strict';
// Equipo (0.12): armas, armaduras, escudos, capas, zapatos, accesorios y sombreros de rAthena (js/items-datos.js, generado).
// El personaje (GUARDADO.pj) guarda lo equipado en pj.equipment (por hueco) y lo que lleva en pj.inventory.
// Cada pieza es { id, r: refinamiento, c: [cartas] }. Las cartas que caen en las partidas se guardan en pj.cartas y se insertan en las ranuras.
const EQUIPO = (() => {
  const SLOTS = ['headTop', 'headMid', 'headLow', 'rightHand', 'leftHand', 'armor', 'garment', 'shoes', 'accessory1', 'accessory2'];
  const NOMBRE_SLOT = { headTop: 'Sombrero (arriba)', headMid: 'Sombrero (medio)', headLow: 'Sombrero (abajo)', rightHand: 'Arma', leftHand: 'Escudo', armor: 'Armadura', garment: 'Capa', shoes: 'Zapatos', accessory1: 'Accesorio 1', accessory2: 'Accesorio 2' };
  const TIPO = { arma: 'Arma', escudo: 'Escudo', armadura: 'Armadura', capa: 'Capa', zapatos: 'Zapatos', acc: 'Accesorio', sombrero: 'Sombrero' };
  const SUB = { Dagger: 'Daga', '1hSword': 'Espada', '2hSword': 'Espada a dos manos', Bow: 'Arco', Staff: 'Báculo', '2hStaff': 'Báculo a dos manos', Mace: 'Maza', '1hSpear': 'Lanza', '2hSpear': 'Lanza a dos manos',
                '1hAxe': 'Hacha', '2hAxe': 'Hacha a dos manos', Katar: 'Katar', Knuckle: 'Puño', Book: 'Libro', Whip: 'Látigo', Musical: 'Instrumento' };
  const TRANS = { lordknight: 'knight', highwizard: 'wizard', sniper: 'hunter', highpriest: 'priest', assassincross: 'assassin', whitesmith: 'blacksmith' };
  const REFINO_ATK = [0, 2, 3, 5, 7];   // ATK por refinamiento según el nivel del arma (RO pre-renewal)
  const MAX_REF = 10, MAX_MOCHILA = 120;
  const INICIAL = { novice: [1201], swordman: [1101, 1201], mage: [1601, 1201], archer: [1701, 1201], acolyte: [1501, 1201], thief: [1201], merchant: [1301, 1201] };
  const MODTXT = { str: 'FUE', agi: 'AGI', vit: 'VIT', int: 'INT', dex: 'DES', luk: 'SUE', vidaMax: 'Vida', spMax: 'SP', def: 'DEF', mdef: 'MDEF' };
  const MODPCT = { vidaPct: 'vida máx.', spPct: 'SP máx.', aspd: 'vel. de ataque', crit: 'crítico', esquiva: 'esquiva', dano: 'daño', spRegen: 'recup. de SP', hpRegen: 'recup. de vida', expPct: 'exp', zenyPct: 'zeny', botin: 'botín', iman: 'radio de recogida', vel: 'movimiento', reduc: 'daño recibido' };

  const pj = () => GUARDADO.pj;
  const def = id => ITEMS_EQ[id];
  const fmt = n => Math.floor(n).toLocaleString('es-MX');
  const claveClase = c => TRANS[c] || c;
  const precio = id => Math.max(5, Math.round(def(id).p * 0.3));   // los precios de rAthena × 0.3 (aquí el zeny rinde menos que en RO)
  const nuevo = id => ({ id, r: 0, c: [] });
  const aviso = (t, s = 2) => { if (G) G.aviso = { txt: t, t: s, chico: true }; };

  // ---- Personaje: huecos, inventario, arma inicial ----
  function asegurar() {
    const p = pj(); if (!p) return null;
    p.equipment = Object.assign({}, ...SLOTS.map(s => ({ [s]: null })), p.equipment || {});
    if (!Array.isArray(p.inventory)) p.inventory = [];
    if (!p.cartas || typeof p.cartas !== 'object') p.cartas = {};
    if (!p.armaDada) {
      p.armaDada = true;
      const w = armaInicial(p.class);
      if (w && !p.equipment.rightHand) { const it = nuevo(w); it.r = Math.min(MAX_REF, p.cuenta.refino || 0); p.equipment.rightHand = it; }   // el refinamiento de antes pasa al arma
      if (!p.equipment.armor) p.equipment.armor = nuevo(2301);
      GUARDADO.guardar();
    }
    sync();
    return p;
  }
  function armaInicial(clase) {
    for (const id of INICIAL[(CLASES[clase] || {}).base || clase] || INICIAL[clase] || INICIAL.novice) if (ITEMS_EQ[id] && puedeBase(id, clase, 99).ok) return id;
    return 1201;
  }
  const sync = () => { const p = pj(); if (p) p.cuenta.refino = p.equipment.rightHand ? p.equipment.rightHand.r : 0; };   // el Kafra 'refinar' ve el arma

  // ---- Reglas de uso ----
  function puedeBase(id, clase, nivel) {
    const d = def(id);
    if (nivel < d.lv) return { ok: false, motivo: `Nivel base ${d.lv}` };
    if (d.j && !d.j.includes(claveClase(clase))) return { ok: false, motivo: 'Tu clase no puede usarlo' };
    return { ok: true };
  }
  const puede = it => { const p = pj(); return puedeBase(it.id, p ? p.class : 'novice', nivelBase()); };
  const hechos = it => !!def(it.id);
  const nombre = it => `${it.r ? '+' + it.r + ' ' : ''}${def(it.id).n}${def(it.id).sl ? ` [${def(it.id).sl}]` : ''}`;
  const icono = id => `assets/ui/items/eq/${id}.png`;
  function huecosDe(it) {   // en qué huecos ocupa
    const d = def(it.id), p = pj();
    if (d.t === 'acc') return [p.equipment.accessory1 && !p.equipment.accessory2 ? 'accessory2' : 'accessory1'];
    return d.l.slice();
  }
  const esDosManos = it => it && def(it.id).t === 'arma' && def(it.id).d2;

  // ---- Equipar / quitar ----
  function devolver(it) { if (it) { const p = pj(); p.inventory.push(it); } }
  function equipar(i) {
    const p = asegurar(), it = p.inventory[i]; if (!it || !hechos(it)) return false;
    const ck = puede(it); if (!ck.ok) { aviso(ck.motivo); return false; }
    p.inventory.splice(i, 1);
    const E = p.equipment, d = def(it.id), hs = huecosDe(it);
    for (const h of hs) { devolver(E[h]); E[h] = null; }
    if (d.t === 'escudo' && esDosManos(E.rightHand)) { devolver(E.rightHand); E.rightHand = null; }
    if (esDosManos(it)) { devolver(E.leftHand); E.leftHand = null; }
    for (const h of hs) E[h] = it;
    terminar(); return true;
  }
  function quitar(slot) {
    const p = asegurar(), it = p.equipment[slot]; if (!it) return false;
    for (const s of SLOTS) if (p.equipment[s] === it) p.equipment[s] = null;
    devolver(it); terminar(); return true;
  }
  function terminar() { sync(); GUARDADO.guardar(); if (G && G.P) recalcular(); }
  // Al cambiar de clase: lo que ya no puedes usar vuelve a la mochila, y recibes el arma de tu clase si quedaste sin ninguna
  function alCambiarClase() {
    const p = asegurar(); if (!p) return;
    const vistos = [];
    for (const s of SLOTS) { const it = p.equipment[s]; if (it && !puede(it).ok && !vistos.includes(it)) { vistos.push(it); for (const s2 of SLOTS) if (p.equipment[s2] === it) p.equipment[s2] = null; devolver(it); } }
    if (!p.equipment.rightHand) { const w = armaInicial(p.class); if (w) p.equipment.rightHand = nuevo(w); }
    terminar();
  }

  // ---- Efectos en la partida ----
  function piezas() {   // piezas distintas equipadas y válidas
    const p = pj(), l = [];
    if (!p || !p.equipment) return l;
    for (const s of SLOTS) { const it = p.equipment[s]; if (it && hechos(it) && !l.includes(it) && puede(it).ok) l.push(it); }
    return l;
  }
  const atkArma = it => (it && it.r !== undefined) ? def(it.id).a + (REFINO_ATK[Math.min(4, def(it.id).w)] || 2) * it.r : 0;
  function mods() {
    const m = {}, sumar = (o, k = 1) => { for (const x in o) m[x] = (m[x] || 0) + o[x] * k; };
    for (const it of piezas()) {
      const d = def(it.id);
      if (d.t === 'arma') sumar({ dano: atkArma(it) * 0.008 + it.r * 0.03 });
      else sumar({ def: d.d + it.r, mdef: d.m });
      if (d.mod) sumar(d.mod);
      for (const c of it.c || []) if (CARTAS[c]) sumar(CARTAS[c].mods);
    }
    return m;
  }
  const totales = () => { const m = mods(), w = piezas().find(i => def(i.id).t === 'arma'); return { atk: w ? atkArma(w) : 0, def: m.def || 0, mdef: m.mdef || 0 }; };

  // ---- Refinar (Hollegren y la Kafra) ----
  const PROB = [1, 1, 1, 1, 0.8, 0.6, 0.4, 0.3, 0.2, 0.1];
  function costoRefino(slot) {
    const p = pj(), it = p && p.equipment[slot]; if (!it) return 0;
    const d = def(it.id), mult = d.t === 'arma' ? [0, 1, 1.6, 2.6, 4][Math.min(4, d.w)] : 0.6;
    return Math.round(400 * Math.pow(it.r + 1, 1.8) * mult);
  }
  function refinar(slot) {
    const p = asegurar(), it = p.equipment[slot];
    if (!it || !def(it.id).r || it.r >= MAX_REF || CUENTA.datos.zeny < costoRefino(slot)) return null;
    CUENTA.datos.zeny -= costoRefino(slot);
    const ok = Math.random() < PROB[it.r];
    it.r = ok ? it.r + 1 : 0;   // si falla, vuelve a +0 (la pieza no se rompe)
    terminar(); return ok;
  }
  const quitarRefinoArma = () => { const p = pj(); if (p && p.equipment && p.equipment.rightHand) p.equipment.rightHand.r = 0; sync(); };   // Renacer

  // ---- Cartas: se insertan en las ranuras de las piezas (para siempre) ----
  function insertar(it, carta) {
    const p = pj(), d = def(it.id);
    if (!p.cartas[carta] || it.c.length >= d.sl || !CARTAS[carta]) return false;
    p.cartas[carta]--; if (!p.cartas[carta]) delete p.cartas[carta];
    it.c.push(carta); terminar(); return true;
  }
  function recibirCarta(id) { const p = asegurar(); if (!p) return; p.cartas[id] = Math.min(99, (p.cartas[id] || 0) + 1); }

  // ---- Botín ----
  function soltar(e) {   // al morir un monstruo: su equipo de rAthena (probabilidad × 5 porque aquí caen cientos)
    const l = DROPS_EQ[e.spr]; if (!l) return;
    for (const [id, pct] of l) if (Math.random() * 100 < pct * 5 * (1 + G.D.a.luk * 0.02)) { G.botin.push({ x: e.x + (Math.random() - 0.5) * 24, y: e.y + 4, tipo: 'equipo', id }); return; }
  }
  function recibir(id) {   // recoger del suelo: a la mochila (o se vende solo si está llena)
    const p = asegurar(), d = def(id);
    if (p.inventory.length >= MAX_MOCHILA) { if (G) G.zeny += Math.floor(precio(id) / 2); return false; }
    p.inventory.push(nuevo(id)); return d;
  }

  // ---- Descripciones ----
  function modTxt(m) {
    const l = [];
    for (const k in m) {
      const v = m[k];
      if (MODTXT[k]) l.push(`${MODTXT[k]} ${v > 0 ? '+' : ''}${v}`);
      else if (MODPCT[k]) l.push(`${MODPCT[k]} ${v > 0 ? '+' : ''}${Math.round(v * 1000) / 10}%`);
    }
    return l.join(' · ');
  }
  function descr(it) {
    const d = def(it.id), l = [d.t === 'arma' ? (SUB[d.s] || 'Arma') + (d.d2 ? ' (2 manos)' : '') : TIPO[d.t]];
    if (d.t === 'arma') l.push(`ATK ${atkArma(it)} · Nv. arma ${d.w}`); else if (d.d || d.m) l.push(`DEF ${d.d + it.r}` + (d.m ? ` · MDEF ${d.m}` : ''));
    if (d.lv) l.push(`Nv. ${d.lv}`);
    if (d.j) { const nn = d.j.map(k => (CLASES[k] || {}).nombre).filter(Boolean); l.push(nn.length > 4 ? nn.length + ' clases' : nn.join('/')); }
    if (d.mod) l.push(modTxt(d.mod));
    if (it.c && it.c.length) l.push('Cartas: ' + it.c.map(c => CARTAS[c] ? CARTAS[c].nombre : c).join(', '));
    return l.join(' · ');
  }

  // ---- Ventana de Equipo (tecla Q): equipado, mochila y cartas ----
  let tabSel = 'equipado';
  function abrir(tab) {
    if (!G) return;
    const p = asegurar(); if (!p) return;
    if (tab) tabSel = tab;
    const pie = p.inventory.length, T = totales();
    PANEL.abrir({ titulo: `Equipo · ${fmt(CUENTA.datos.zeny)} z`, texto: `ATK de arma ${T.atk} · DEF ${Math.round(G && G.D ? G.D.def : T.def)} · MDEF ${Math.round(G && G.D ? G.D.mdef : T.mdef)} · Mochila ${pie}/${MAX_MOCHILA}`,
      cuerpo: c => {
        const tabs = document.createElement('div'); tabs.className = 'eq-tabs';
        for (const [k, t] of [['equipado', 'Equipado'], ['mochila', `Mochila (${pie})`], ['cartas', `Cartas (${Object.values(p.cartas).reduce((a, b) => a + b, 0)})`]]) {
          const b = document.createElement('button'); b.textContent = t; if (k === tabSel) b.className = 'activo';
          b.onclick = () => { tabSel = k; repintar(); }; tabs.appendChild(b);
        }
        c.appendChild(tabs);
        const l = document.createElement('div'); l.className = 'lista-inv'; c.appendChild(l);
        if (tabSel === 'equipado') pintarEquipado(l, p); else if (tabSel === 'mochila') pintarMochila(l, p); else pintarCartas(l, p);
      } });
  }
  const repintar = () => { if (G && G.modal === 'panel') { PANEL.cerrar(); abrir(); } };
  function fila(l, it, txtSub, botones, extra) {
    const d = document.createElement('div'); d.className = 'k-fila';
    d.innerHTML = `<img class="inv-ico" alt=""><div class="k-txt"><b></b><br><span></span></div>`;
    d.querySelector('img').src = it ? icono(it.id) : 'assets/ui/items/jellopy.png'; if (!it) d.querySelector('img').style.opacity = 0.25;
    d.querySelector('b').textContent = extra || nombre(it); d.querySelector('span').textContent = txtSub;
    for (const [t, fn, off] of botones) { const b = document.createElement('button'); b.textContent = t; b.disabled = !!off; b.onclick = fn; d.appendChild(b); }
    if (it && !puede(it).ok) d.querySelector('b').style.color = '#b0262c';
    l.appendChild(d);
  }
  function pintarEquipado(l, p) {
    const vistos = [];
    for (const s of SLOTS) {
      const it = p.equipment[s];
      if (it && vistos.includes(it)) continue; if (it) vistos.push(it);
      if (!it) { fila(l, null, 'Vacío', [], NOMBRE_SLOT[s]); continue; }
      const libres = def(it.id).sl - it.c.length;
      fila(l, it, `${NOMBRE_SLOT[s]} · ${descr(it)}${puede(it).ok ? '' : ' · ✖ ' + puede(it).motivo}`,
        [['Quitar', () => { quitar(s); repintar(); }], libres > 0 ? ['Carta', () => elegirCarta(it)] : null].filter(Boolean));
    }
  }
  function pintarMochila(l, p) {
    if (!p.inventory.length) { l.innerHTML = '<div class="k-txt" style="padding:8px">La mochila está vacía. Los monstruos sueltan equipo y puedes comprar en las tiendas de Prontera.</div>'; return; }
    p.inventory.forEach((it, i) => {
      if (!hechos(it)) return;
      const ck = puede(it), libres = def(it.id).sl - it.c.length, vender = Math.floor(precio(it.id) / 2) + it.r * 40;
      const b = [['Equipar', () => { equipar(i); repintar(); }, !ck.ok]];
      if (libres > 0 && Object.keys(p.cartas).length) b.push(['Carta', () => elegirCarta(it)]);
      if (G && G.ciudad) b.push([`Vender ${fmt(vender)} z`, () => { p.inventory.splice(i, 1); CUENTA.datos.zeny += vender; GUARDADO.guardar(); AUDIO.sfx('ef_coin.wav', 0.8); repintar(); }]);
      fila(l, it, descr(it) + (ck.ok ? '' : ' · ✖ ' + ck.motivo), b);
    });
  }
  function pintarCartas(l, p) {
    const ids = Object.keys(p.cartas);
    if (!ids.length) { l.innerHTML = '<div class="k-txt" style="padding:8px">Aún no tienes cartas. Los monstruos las sueltan (muy rara vez): se quedan contigo y se insertan en las ranuras [ ] de tu equipo.</div>'; return; }
    for (const id of ids) {
      const d = document.createElement('div'); d.className = 'k-fila';
      d.innerHTML = '<img class="inv-ico" alt=""><div class="k-txt"><b></b><br><span></span></div>';
      d.querySelector('img').src = 'assets/ui/items/carta.png';
      d.querySelector('b').textContent = `${CARTAS[id].nombre} ×${p.cartas[id]}`; d.querySelector('span').textContent = CARTAS[id].desc;
      l.appendChild(d);
    }
  }
  function elegirCarta(it) {   // ¿qué carta insertar en esta pieza?
    const p = pj();
    PANEL.cerrar();
    PANEL.abrir({ titulo: `Insertar carta en ${nombre(it)}`, texto: `Ranuras libres: ${def(it.id).sl - it.c.length}. Una carta insertada no se puede sacar.`, cuerpo: c => {
      c.classList.add('lista-inv');
      const ids = Object.keys(p.cartas);
      if (!ids.length) c.innerHTML = '<div class="k-txt" style="padding:8px">No tienes cartas.</div>';
      for (const id of ids) {
        const d = document.createElement('div'); d.className = 'k-fila';
        d.innerHTML = '<img class="inv-ico" alt=""><div class="k-txt"><b></b><br><span></span></div><button>Insertar</button>';
        d.querySelector('img').src = 'assets/ui/items/carta.png';
        d.querySelector('b').textContent = `${CARTAS[id].nombre} ×${p.cartas[id]}`; d.querySelector('span').textContent = CARTAS[id].desc;
        d.querySelector('button').onclick = () => { if (insertar(it, id)) { AUDIO.sfx('ef_coin.wav', 0.8); PANEL.cerrar(); abrir(); } };
        c.appendChild(d);
      }
    }, cerrar: 'Volver', alCerrar: () => abrir() });
  }

  // ---- Tiendas de Prontera ----
  const R = (a, b) => { const l = []; for (let i = a; i <= b; i++) l.push(i); return l; };
  const STOCK = {
    armas: [1201, 1204, 1207, 1210, 1213, 1216, 1101, 1104, 1107, 1110, 1113, 1116, 1119, 1151, 1154, 1157, 1160, 1163, 1250, 1252, 1254, 1301, 1304, 1351, 1354, 1357, 1360, 1401, 1404, 1407, 1410, 1451, 1454, 1457, 1460, 1463,
            1501, 1504, 1507, 1510, 1513, 1516, 1519, 1522, 1601, 1604, 1607, 1610, 1613, 1701, 1704, 1707, 1710, 1713, 1550, 1551, 1552, 1801, 1803, 1805, 1901, 1903, 1905, 1950, 1952, 1954],
    armaduras: [2101, 2103, 2105, 2107, 2301, 2303, 2305, 2307, 2309, 2311, 2312, 2314, 2316, 2319, 2320, 2321, 2323, 2325, 2327, 2328, 2330, 2332, 2334, 2335, 2337, 2401, 2403, 2405, 2407, 2409, 2413, 2415, 2501, 2503, 2505],
    sombreros: [2201, 2203, 2205, 2208, 2210, 2211, 2213, 2214, 2215, 2216, 2218, 2220, 2222, 2224, 2226, 2228, 2230, 2232, 2234, 2240, 2249, 2250, 2601, 2602, 2603, 2604, 2605, 2607, 2608, 2610, 2611, 2615, 2616],
  };
  const TITULO = { armas: 'Tienda de armas', armaduras: 'Tienda de armaduras', sombreros: 'Sombreros y accesorios' };
  let tiendaFiltro = '';
  function tienda(n, kind) {
    const p = asegurar(), lista = STOCK[kind].filter(id => def(id));
    if (!tiendaFiltro || tiendaFiltro === 'vender') { /* todas */ }
    const repintar2 = () => { PANEL.cerrar(); tienda(n, kind); };
    PANEL.abrir({ titulo: `${TITULO[kind]} · ${fmt(CUENTA.datos.zeny)} z`, sprite: n && n.sprite, texto: 'Pagas con tu zeny guardado. Vender te da la mitad del precio.', cuerpo: c => {
      const tabs = document.createElement('div'); tabs.className = 'eq-tabs';
      const subs = kind === 'armas' ? [...new Set(lista.map(id => def(id).s))] : kind === 'armaduras' ? ['escudo', 'armadura', 'capa', 'zapatos'] : ['sombrero', 'acc'];
      const nombreSub = k => SUB[k] || TIPO[k] || k;
      if (!subs.includes(tiendaFiltro) && tiendaFiltro !== 'vender') tiendaFiltro = subs[0];
      for (const k of [...subs, 'vender']) { const b = document.createElement('button'); b.textContent = k === 'vender' ? 'Vender' : nombreSub(k); if (k === tiendaFiltro) b.className = 'activo'; b.onclick = () => { tiendaFiltro = k; repintar2(); }; tabs.appendChild(b); }
      c.appendChild(tabs);
      const l = document.createElement('div'); l.className = 'lista-inv'; c.appendChild(l);
      if (tiendaFiltro === 'vender') {
        if (!p.inventory.length) l.innerHTML = '<div class="k-txt" style="padding:8px">No llevas nada para vender en la mochila.</div>';
        p.inventory.forEach((it, i) => { if (hechos(it)) { const v = Math.floor(precio(it.id) / 2) + it.r * 40; fila(l, it, descr(it), [[`Vender ${fmt(v)} z`, () => { p.inventory.splice(i, 1); CUENTA.datos.zeny += v; GUARDADO.guardar(); AUDIO.sfx('ef_coin.wav', 0.8); repintar2(); }]]); } });
        return;
      }
      for (const id of lista.filter(id => (kind === 'armas' ? def(id).s : def(id).t) === tiendaFiltro).sort((a, b) => def(a).p - def(b).p)) {
        const it = nuevo(id), pr = precio(id), ck = puede(it);
        fila(l, it, descr(it) + (ck.ok ? '' : ' · ✖ ' + ck.motivo), [[`Comprar ${fmt(pr)} z`, () => {
          if (CUENTA.datos.zeny < pr) return aviso('No te alcanza el zeny');
          if (p.inventory.length >= MAX_MOCHILA) return aviso('La mochila está llena');
          CUENTA.datos.zeny -= pr; p.inventory.push(nuevo(id)); GUARDADO.guardar(); AUDIO.sfx('ef_coin.wav', 0.8); repintar2();
        }, CUENTA.datos.zeny < pr]]);
      }
    }, alCerrar: null });
  }

  // ---- Hollegren: refina cualquier pieza equipada ----
  function herrero(n) {
    const p = asegurar();
    const vol = () => { PANEL.cerrar(); herrero(n); };
    PANEL.abrir({ titulo: `Hollegren · ${fmt(CUENTA.datos.zeny)} z`, sprite: n && n.sprite, texto: 'Refino lo que lleves puesto. Hasta +4 es seguro; desde +5 puede fallar y la pieza vuelve a +0.', cuerpo: c => {
      c.classList.add('lista-inv');
      const vistos = [];
      for (const s of SLOTS) {
        const it = p.equipment[s]; if (!it || vistos.includes(it)) continue; vistos.push(it);
        const d = def(it.id), costo = costoRefino(s), maxi = it.r >= MAX_REF || !d.r;
        fila(c, it, d.r ? (maxi ? 'Refinamiento máximo' : `Probabilidad ${Math.round(PROB[it.r] * 100)}% · ${d.t === 'arma' ? '+3% de daño y ATK extra' : '+1 DEF'} por nivel`) : 'No se puede refinar',
          [[maxi ? '—' : `+${it.r + 1} · ${fmt(costo)} z`, () => {
            const ok = refinar(s); if (ok === null) return;
            AUDIO.sfx(ok ? 'bs_refine_success.wav' : 'bs_refine_failed.wav', 0.9); aviso(ok ? '¡Éxito! Brilla con más fuerza.' : '¡El refinamiento falló…', 2.5);
            vol();
          }, maxi || CUENTA.datos.zeny < costo]]);
      }
      if (!vistos.length) c.innerHTML = '<div class="k-txt" style="padding:8px">No llevas nada equipado.</div>';
    }, alCerrar: null });
  }
  function hud() { const b = $('h-eq'); if (b) b.classList.toggle('puntos', false); }
  return { SLOTS, abrir, tienda, herrero, equipar, quitar, asegurar, alCambiarClase, mods, soltar, recibir, recibirCarta, insertar, refinar, costoRefino, quitarRefinoArma,
           nombre, icono, descr, precio, puede, piezas, atkArma, claveClase, nuevo, sync, STOCK, MAX_MOCHILA, def, hud };
})();
