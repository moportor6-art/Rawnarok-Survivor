'use strict';
// Menús, ventanas y HUD (HTML encima del canvas).
const NATIVO = window.BRNative || null;   // puente de la APK (actualizador, salir); en el navegador no está
const $ = id => document.getElementById(id);
const mmss = s => { s = Math.floor(s); return String(Math.floor(s / 60)).padStart(2, '0') + ':' + String(s % 60).padStart(2, '0'); };

const UI = (() => {
  const VENTANAS = ['menu', 'opciones', 'subir', 'clase', 'pausa', 'fin', 'salir'];
  function ver(id) { for (const v of VENTANAS) $(v).style.display = v === id ? 'flex' : 'none'; $('hud').style.display = G && id !== 'menu' && id !== 'opciones' ? 'block' : 'none'; }

  function menu() {
    G = null; ver('menu'); AUDIO.tema('01');
    let r = {}; try { r = JSON.parse(localStorage.getItem('ro-record') || '{}'); } catch (e) { /* nada */ }
    $('record').textContent = r.t ? `Mejor partida: ${mmss(r.t)} · Nv. ${r.nivel} ${CLASES[r.clase] ? CLASES[r.clase].nombre : ''} · ${r.muertes} monstruos` : '';
  }
  function empezar() { nuevaPartida(); ver(null); AUDIO.tema('12'); }   // 12: música del campo de Prontera (prt_fild08)

  function tarjeta(titulo, sub, desc, alElegir) {
    const b = document.createElement('button'); b.className = 'tarjeta';
    b.innerHTML = `<b></b><small></small><span></span>`;
    b.children[0].textContent = titulo; b.children[1].textContent = sub; b.children[2].textContent = desc;
    b.onclick = alElegir;
    return b;
  }
  function subida(ops) {
    G.modal = 'subir'; ENTRADA.soltar();
    $('subir-titulo').textContent = `¡Nivel base ${G.P.nivel}!`;
    const l = $('subir-ops'); l.innerHTML = '';
    if (!ops.length) ops = [{ tipo: 'nada', titulo: 'Poción blanca', sub: 'Todo al máximo', desc: 'Recupera toda la vida.' }];
    for (const o of ops) l.appendChild(tarjeta(o.titulo, o.sub, o.desc, () => {
      if (o.tipo === 'nada') G.P.vida = G.D.vidaMax; else aplicarOpcion(o);
      G.modal = null; ver(null);
    }));
    ver('subir');
  }
  function cambioClase() {
    G.modal = 'clase'; ENTRADA.soltar();
    const l = $('clase-ops'); l.innerHTML = '';
    for (const id in CLASES) {
      if (id === 'novice') continue;
      const c = CLASES[id];
      const t = tarjeta(c.nombre, HABILIDADES[c.habs[0]].nombre, c.desc, () => { cambiarClase(id); G.modal = null; ver(null); });
      t.style.borderColor = c.color;
      l.appendChild(t);
    }
    ver('clase');
  }
  function pausa() {
    if (!G || G.fin) return;
    if (G.modal === 'pausa') { G.modal = null; G.pausa = false; ver(null); return; }
    if (G.modal) return;   // no se pausa encima de elegir mejora
    G.modal = 'pausa'; G.pausa = true; ENTRADA.soltar();
    const P = G.P, a = G.D.a;
    $('pausa-info').textContent = `${CLASES[P.clase].nombre} · Nv. ${P.nivel} · FUE ${a.str} AGI ${a.agi} VIT ${a.vit} INT ${a.int} DES ${a.dex} SUE ${a.luk}`;
    const l = $('pausa-lista'); l.innerHTML = '';
    for (const id in P.habs) l.insertAdjacentHTML('beforeend', `<li>${HABILIDADES[id].nombre} <b>Nv. ${P.habs[id]}</b></li>`);
    for (const id in P.cartas) l.insertAdjacentHTML('beforeend', `<li>${CARTAS[id].nombre} <b>x${P.cartas[id]}</b></li>`);
    ver('pausa');
  }
  function fin(victoria, record) {
    ENTRADA.soltar();
    $('fin-titulo').textContent = victoria ? '¡Sobreviviste!' : 'Has muerto';
    $('fin-info').textContent = `${mmss(G.t)} · Nv. ${G.P.nivel} ${CLASES[G.P.clase].nombre} · ${G.muertes} monstruos${record ? ' · ¡Nuevo récord!' : ''}`;
    ver('fin');
  }

  function opciones() {
    let info = {};
    try { info = NATIVO ? JSON.parse(NATIVO.updInfo()) : {}; } catch (e) { info = {}; }
    $('op-version').textContent = NATIVO ? `App build ${info.app || '?'} · contenido ${info.active || info.base || '?'}` : 'Versión web';
    $('op-musica').value = AUDIO.vol.musica; $('op-efectos').value = AUDIO.vol.efectos;
    $('op-upd').style.display = NATIVO && info.enabled !== false ? '' : 'none';
    ver('opciones');
  }

  // HUD: se refresca unas 10 veces por segundo
  let hudT = 0;
  function hud(dt) {
    if (!G || (hudT -= dt) > 0) return; hudT = 0.1;
    const P = G.P;
    $('h-vida').style.width = (P.vida / G.D.vidaMax * 100) + '%';
    $('h-vida-txt').textContent = `${Math.ceil(P.vida)} / ${G.D.vidaMax}`;
    $('h-exp').style.width = (P.exp / P.expSig * 100) + '%';
    $('h-nivel').textContent = `Nv. ${P.nivel} · ${CLASES[P.clase].nombre}`;
    $('h-tiempo').textContent = mmss(G.t);
    $('h-muertes').textContent = G.muertes;
    const j = G.jefe && G.jefe.vida > 0 ? G.jefe : null;
    $('h-jefe').style.display = j ? 'block' : 'none';
    if (j) { $('h-jefe-nombre').textContent = (j.m.mvp ? 'MVP ' : '') + j.m.nombre; $('h-jefe-vida').style.width = (j.vida / j.vidaMax * 100) + '%'; }
    $('h-aviso').textContent = G.aviso ? G.aviso.txt : '';
  }

  // Botones
  $('m-jugar').onclick = empezar;
  $('m-opciones').onclick = opciones;
  $('m-salir').onclick = () => { $('salir-web').textContent = NATIVO ? '' : 'En el navegador, cierra la pestaña para salir.'; ver('salir'); };
  $('salir-si').onclick = () => { try { if (NATIVO && NATIVO.salir) return NATIVO.salir(); } catch (e) { /* nada */ } window.close(); };
  $('salir-no').onclick = menu;
  $('op-buscar').onclick = () => NATIVO && NATIVO.updCheck();
  $('op-reset').onclick = () => NATIVO && NATIVO.updReset();
  $('op-volver').onclick = menu;
  $('op-musica').oninput = e => AUDIO.volumen('musica', +e.target.value);
  $('op-efectos').oninput = e => AUDIO.volumen('efectos', +e.target.value);
  $('h-pausa').onclick = pausa;
  $('p-seguir').onclick = pausa;
  $('p-salir').onclick = menu;
  $('f-otra').onclick = empezar;
  $('f-menu').onclick = menu;

  return { menu, pausa, subida, cambioClase, fin, hud, ver };
})();
