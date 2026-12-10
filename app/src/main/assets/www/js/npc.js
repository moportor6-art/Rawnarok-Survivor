'use strict';
// NPCs de Prontera (0.10.3): los 84 originales (posiciones de rAthena, sprites del cliente) + los servicios cerca de la plaza.
// Los que aún no tienen función dicen "Próximamente". También: la ventana de diálogo (PANEL) que usan NPC, inventario y Navegación.
const PANEL = (() => {
  let alCerrar = null;
  function abrir(o) {   // { titulo, sprite, texto, cuerpo(div), opciones: [{ txt, fn, off }], cerrar: texto del botón de salir }
    if (!G) return;
    G.modal = 'panel'; ENTRADA.soltar(); alCerrar = o.alCerrar || null;
    $('pn-titulo').textContent = o.titulo || '';
    const cv = $('pn-ret'); cv.style.display = o.sprite ? '' : 'none';
    if (o.sprite) RENDER.miniatura(cv, o.sprite, 0);
    $('pn-texto').textContent = o.texto || ''; $('pn-texto').style.display = o.texto ? '' : 'none';
    const c = $('pn-cuerpo'); c.innerHTML = ''; if (o.cuerpo) o.cuerpo(c);
    const pie = $('pn-pie'); pie.innerHTML = '';
    for (const op of o.opciones || []) {
      const b = document.createElement('button'); b.textContent = op.txt; b.disabled = !!op.off; b.onclick = op.fn; pie.appendChild(b);
    }
    const x = document.createElement('button'); x.textContent = o.cerrar || 'Cerrar'; x.onclick = cerrar; x.dataset.enter = ''; pie.appendChild(x);
    UI.ver('panel');
  }
  function cerrar() {
    if (!G || G.modal !== 'panel') return;
    const f = alCerrar; alCerrar = null;
    G.modal = null; UI.ver(null); ENTRADA.soltar();
    if (f) f();
  }
  return { abrir, cerrar };
})();

const NPC = (() => {
  const CX = c => c * 19.2 + 19.2, CY = c => 5439 - 13.56 * c;   // celda de rAthena → coordenadas del juego (Prontera)
  const clienteDir = d => (((4 - d) % 8) + 8) % 8;
  // Servicios añadidos junto a la plaza (celdas de rAthena; se ajustan a la celda caminable más cercana)
  const EXTRA = [
    { nombre: 'Hollegren', sprite: 'npc_4_m_repair', c: [140, 194], rol: 'herrero', cat: 'Servicios', dir: 4 },
    { nombre: 'Estilista', sprite: 'npc_4_m_barber', c: [148, 194], rol: 'estilista', cat: 'Servicios', dir: 4 },
    { nombre: 'Instructor', sprite: 'npc_4_m_job_knight1', c: [164, 194], rol: 'instructor', cat: 'Servicios', dir: 4 },
    { nombre: 'Kafra de la plaza', sprite: 'npc_4_f_kafra1', c: [170, 194], rol: 'kafra', cat: 'Servicios', dir: 4 },
    { nombre: 'Criador de mascotas', sprite: 'npc_4_m_teleporter', c: [134, 194], rol: 'mascotas', cat: 'Servicios', dir: 4 },
    { nombre: 'Mercader de la plaza', sprite: 'npc_1_m_merchant', c: [176, 194], rol: 'vendedor', cat: 'Comerciantes', dir: 4 },
    { nombre: 'Armero', sprite: 'npc_1_m_smith', c: [146, 199], rol: 'armas', cat: 'Comerciantes', dir: 4 },
    { nombre: 'Armadurera', sprite: 'npc_4_f_job_blacksmith', c: [154, 199], rol: 'armaduras', cat: 'Comerciantes', dir: 4 },
    { nombre: 'Sombrerera y joyera', sprite: 'npc_1_f_merchant_01', c: [162, 199], rol: 'sombreros', cat: 'Comerciantes', dir: 4 },
    { nombre: 'Maestro Caballero', sprite: 'npc_1_m_knightmaster', c: [142, 186], rol: 'maestro', cat: 'Cambio de clase', dir: 4, clase: 'Caballero', k1: 'swordman' },
    { nombre: 'Maestra Maga', sprite: 'npc_2_f_magicmaster', c: [149, 186], rol: 'maestro', cat: 'Cambio de clase', dir: 4, clase: 'Mago', k1: 'mage' },
    { nombre: 'Maestra Cazadora', sprite: 'npc_4_f_job_hunter', c: [156, 186], rol: 'maestro', cat: 'Cambio de clase', dir: 4, clase: 'Arquero', k1: 'archer' },
    { nombre: 'Maestro Sacerdote', sprite: 'npc_1_m_pastor', c: [163, 186], rol: 'maestro', cat: 'Cambio de clase', dir: 4, clase: 'Acólito', k1: 'acolyte' },
    { nombre: 'Maestro Ladrón', sprite: 'npc_2_m_thiefmaster', c: [170, 186], rol: 'maestro', cat: 'Cambio de clase', dir: 4, clase: 'Ladrón', k1: 'thief' },
    { nombre: 'Maestro Mercader', sprite: 'npc_1_m_merchant', c: [177, 186], rol: 'maestro', cat: 'Cambio de clase', dir: 4, clase: 'Mercader', k1: 'merchant' },
  ];
  const PROXIMAMENTE = [
    'Todavía no tengo nada que ofrecerte. ¡Vuelve en una próxima versión!',
    'Estoy ocupado… Próximamente podré ayudarte.',
    'Mi servicio estará disponible en una próxima versión.',
  ];
  const rol_txt = r => r === 'armas' ? 'Armas de todo tipo: dagas, espadas, arcos, báculos, lanzas…' : r === 'armaduras' ? 'Armaduras, escudos, capas y zapatos para cada clase.' : 'Sombreros, anillos y colgantes: lo último en Prontera.';
  function rolDe(n) {
    if (n.rol) return n;
    if (n.nombre === 'Kafra Employee') n.rol = 'kafra', n.cat = 'Servicios';
    else if (n.nombre === 'Merchant') n.rol = 'vendedor', n.cat = 'Comerciantes';
    else if (n.nombre === 'Pet Groomer') n.rol = 'mascotas', n.cat = 'Servicios';
    else if (n.nombre === 'Mailbox') n.rol = 'correo', n.cat = 'Servicios';
    else if (n.nombre === 'Bulletin Board' || n.nombre === 'Information Post') n.rol = 'misiones', n.cat = 'Servicios';
    else if (n.nombre === 'Auction Hall Guide') n.rol = 'subasta', n.cat = 'Servicios';
    else if (n.nombre === 'Chef Assistant') n.rol = 'cocinero', n.cat = 'Servicios';
    else if (n.nombre === 'Mercenary Manager') n.rol = 'mercenario', n.cat = 'Servicios';
    else n.rol = 'proximamente', n.cat = 'Otros';
    return n;
  }
  function construir() {
    const pts = MAPA.datos.puntos || {}, lista = [];
    for (const d of window.NPC_PRONTERA || []) {
      const p = pts[d.punto]; if (!p) continue;
      lista.push(rolDe({ nombre: d.nombre, sprite: d.sprite, dir: clienteDir(d.dir), x: p[0], y: p[1] }));
    }
    for (const e of EXTRA) {
      const [x, y] = MAPA.puntoLibre(CX(e.c[0]), CY(e.c[1]));
      lista.push(Object.assign({}, e, { x, y, dir: clienteDir(e.dir) }));
    }
    G.npcs = lista;
    G.hablar = null;
  }
  // ¿A quién tengo al lado? (el más cercano a menos de ~80 px)
  function actualizar() {
    let m = null, md = 80;
    for (const n of G.npcs || []) { const d = Math.hypot(n.x - G.P.x, n.y - G.P.y); if (d < md) { md = d; m = n; } }
    G.hablar = m;
    if (typeof NAV !== 'undefined') NAV.actualizar();
  }

  // ---- Diálogos ----
  function hablar(n) {
    if (!n || !G || G.modal) return;
    const base = { titulo: n.nombre, sprite: n.sprite };
    const kafraDe = (tabs, tab, titulo, img) => () => { PANEL.cerrar(); UI.kafraDe(tabs, tab, titulo, img); };
    switch (n.rol) {
      case 'kafra':
        return PANEL.abrir(Object.assign(base, { texto: '¡Bienvenido a los Servicios Kafra! ¿En qué puedo ayudarte?', opciones: [
          { txt: 'Mejoras permanentes', fn: kafraDe(['mejoras', 'renacer'], 'mejoras', 'Servicios Kafra', true) },
          { txt: 'Renacer', fn: kafraDe(['mejoras', 'renacer'], 'renacer', 'Servicios Kafra', true) },
          { txt: 'Teletransporte', fn: () => { PANEL.cerrar(); G.modal = 'mundos'; UI.mundos(); } },
          { txt: 'Almacén', fn: () => { PANEL.cerrar(); SERV.almacen(n); } },
          { txt: 'Guardar posición', fn: () => { SERV.guardarPosicion(); } },
        ] }));
      case 'herrero':
        return PANEL.abrir(Object.assign(base, { texto: 'Soy Hollegren, el herrero. Refino tu arma y tus armaduras, pero desde +5 pueden fallar.', opciones: [
          { txt: 'Refinar mi equipo', fn: () => { PANEL.cerrar(); EQUIPO.herrero(n); } },
        ] }));
      case 'armas': case 'armaduras': case 'sombreros':
        return PANEL.abrir(Object.assign(base, { texto: rol_txt(n.rol), opciones: [
          { txt: 'Comprar y vender', fn: () => { PANEL.cerrar(); EQUIPO.tienda(n, n.rol); } },
          { txt: 'Mi equipo', fn: () => { PANEL.cerrar(); EQUIPO.abrir(); } },
        ] }));
      case 'correo': case 'misiones': case 'subasta': case 'cocinero': case 'mercenario':
        return SERV.hablar(n.rol, n);
      case 'mascotas':
        return PANEL.abrir(Object.assign(base, { texto: 'Estas mascotas buscan dueño. Solo puedes llevar una contigo.', opciones: [
          { txt: 'Ver mascotas', fn: kafraDe(['mascotas'], 'mascotas', n.nombre, false) },
        ] }));
      case 'estilista':
        return PANEL.abrir(Object.assign(base, { texto: '¿Quieres cambiar de look? Puedo cambiarte el nombre, el peinado y los colores.', opciones: [
          { txt: 'Cambiar mi aspecto', fn: () => { PANEL.cerrar(); UI.estilista(); } },
        ] }));
      case 'instructor':
        return PANEL.abrir(Object.assign(base, { texto: 'Te ayudo a elegir tu camino. ¿Qué clase meta quieres seguir? El Auto y las recomendaciones la usarán.', opciones: [
          { txt: 'Elegir clase meta', fn: () => { PANEL.cerrar(); instructor(n); } },
          { txt: 'Reiniciar atributos', fn: () => reinicio(n, base) },
        ] }));
      case 'vendedor':
        return PANEL.abrir(Object.assign(base, { texto: '¡Bienvenido! Tengo pociones y alas para tus aventuras.', opciones: [
          { txt: 'Comprar', fn: () => { PANEL.cerrar(); INV.tienda(n); } },
          { txt: 'Mi inventario', fn: () => { PANEL.cerrar(); INV.abrir(); } },
          { txt: 'Mi equipo', fn: () => { PANEL.cerrar(); EQUIPO.abrir(); } },
        ] }));
      case 'maestro': return maestro(n, base);
      default:
        return PANEL.abrir(Object.assign(base, { texto: PROXIMAMENTE[(n.nombre.length + Math.floor(n.x)) % PROXIMAMENTE.length] }));
    }
  }
  // El Instructor devuelve tus puntos de estadística por zeny (nivel base × 100)
  function reinicio(n, base) {
    const pj = GUARDADO.pj, costo = pj.baseLevel * 100, ok = CUENTA.datos.zeny >= costo;
    PANEL.cerrar();
    PANEL.abrir(Object.assign({}, base, { texto: `Puedo devolverte todos tus puntos de atributo para que los repartas de nuevo. Cuesta ${costo.toLocaleString('es-MX')} zeny (tienes ${Math.floor(CUENTA.datos.zeny).toLocaleString('es-MX')}).`,
      opciones: [{ txt: `Reiniciar (${costo} z)`, off: !ok, fn: () => { CUENTA.datos.zeny -= costo; reiniciarStats(); PANEL.cerrar(); PANEL.abrir(Object.assign({}, base, { texto: 'Hecho: tus atributos volvieron a 1 y tienes los puntos libres. Ábrelos en Status (tecla T).' })); } }] }));
  }
  // Maestros de clase: el cambio también se puede hacer aquí (nivel 10 → 1ª clase, nivel 40 → 2ª)
  function maestro(n, base) {
    const pj = GUARDADO.pj, k1 = n.k1, c1 = CLASES[k1], c2k = c1.segunda, actual = pj.class || 'novice';
    let texto, lista = null, segunda = false;
    if (actual === 'novice') {
      if (pj.jobLevel >= NIVEL_CAMBIO_CLASE) { texto = `Tienes nivel de Job ${pj.jobLevel}: ya puedes ser ${c1.nombre}.`; lista = [k1]; }
      else texto = `Vuelve con nivel de Job ${NIVEL_CAMBIO_CLASE} y te enseñaré el camino del ${c1.nombre}. Ahora tienes ${pj.jobLevel}.`;
    } else if (actual === k1) {
      if (pj.jobLevel >= NIVEL_SEGUNDA_CLASE) { texto = `Tienes nivel de Job ${pj.jobLevel}: puedes avanzar a ${CLASES[c2k].nombre}.`; lista = [CUENTA.datos.renacer ? CLASES[c2k].trans : c2k]; segunda = true; }
      else texto = `Ya eres ${c1.nombre}. Vuelve con nivel de Job ${NIVEL_SEGUNDA_CLASE} para la segunda clase (tienes ${pj.jobLevel}).`;
    } else texto = `Tu clase es ${CLASES[actual].nombre}. Yo solo enseño el camino del ${c1.nombre}.`;
    PANEL.abrir(Object.assign(base, { texto, opciones: lista ? [{ txt: 'Cambiar de clase', fn: () => { PANEL.cerrar(); UI.cambioClase(lista, segunda); } }] : [] }));
  }
  function instructor(n) {
    const act = typeof metaActual === 'function' ? metaActual() : '';
    PANEL.abrir({ titulo: 'Instructor · Clase meta', sprite: n.sprite, texto: 'Elige a dónde quieres llegar (tu clase meta actual está marcada).',
      cuerpo: c => {
        const mk = (k, txt) => {
          const b = document.createElement('button'); b.textContent = (act === k ? '✔ ' : '') + txt; b.style.margin = '2px';
          b.onclick = () => { OPC.poner('meta', k); instructor(n); }; c.appendChild(b);
        };
        mk('', 'Sin elegir (según mi clase)');
        for (const k in METAS) mk(k, `${CLASES[METAS[k].base].nombre} → ${CLASES[k].nombre} (${METAS[k].build})`);
      }, cerrar: 'Listo' });
  }
  return { construir, actualizar, hablar, clienteDir, get lista() { return G.npcs || []; }, CX, CY };
})();
