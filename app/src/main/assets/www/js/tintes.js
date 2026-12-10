'use strict';
// Tintes (0.19.0): la Estilista de Prontera te vende tintes para la ropa y el pelo (se aplican sobre la paleta original,
// solo en la parte de ropa/pelo, conservando las sombras). Cada tinte se compra una vez y es tuyo para siempre.
const TINTES = (() => {
  const LISTA = [
    ['rojo', 'Rojo', '#d83030'], ['naranja', 'Naranja', '#e8862a'], ['amarillo', 'Amarillo', '#e8d84a'], ['verde', 'Verde', '#3cae52'],
    ['turquesa', 'Turquesa', '#30b4b4'], ['azul', 'Azul', '#3a62d8'], ['violeta', 'Violeta', '#8a52c8'], ['rosa', 'Rosa', '#ec78a8'],
    ['negro', 'Negro', '#34343e'], ['blanco', 'Blanco', '#f0f0f0'], ['marron', 'Marrón', '#855a36'], ['dorado', 'Dorado', '#d8b040'],
  ];
  const PRECIO = 1500;
  const duenos = () => { const c = CUENTA.datos; if (!Array.isArray(c.tintes)) c.tintes = []; return c.tintes; };
  const ap = () => GUARDADO.pj.apariencia;
  function comprar(id) {
    const c = CUENTA.datos, t = duenos();
    if (t.includes(id)) return true;
    if (c.zeny < PRECIO) return false;
    c.zeny -= PRECIO; t.push(id); GUARDADO.guardar(); return true;
  }
  function poner(parte, id) {   // parte: 'Ropa' | 'Pelo'; id vacío = sin tinte
    const t = LISTA.find(x => x[0] === id);
    if (t && !comprar(id)) return false;
    ap()['tinte' + parte] = t ? t[2] : ''; GUARDADO.guardar(); return true;
  }
  function abrir(base) {
    if (!GUARDADO.pj) return;
    PANEL.abrir(Object.assign({}, base, { opciones: [], titulo: 'Tintes', texto: `Cada tinte cuesta ${PRECIO.toLocaleString('es-MX')} z y es tuyo para siempre. Tienes ${Math.round(CUENTA.datos.zeny).toLocaleString('es-MX')} z.`, cuerpo: c => {
      for (const parte of ['Ropa', 'Pelo']) {
        const h = document.createElement('div'); h.className = 'k-fila'; h.innerHTML = '<div class="k-txt"><b></b></div>'; h.querySelector('b').textContent = 'Tinte de ' + (parte === 'Ropa' ? 'la ropa' : 'el pelo'); c.appendChild(h);
        const fila = document.createElement('div'); fila.className = 'tn-fila';
        const sin = document.createElement('button'); sin.className = 'tn-q'; sin.textContent = '✖'; sin.title = 'Sin tinte'; sin.onclick = () => { poner(parte, ''); refrescar(base); }; fila.appendChild(sin);
        for (const [id, nombre, hex] of LISTA) {
          const b = document.createElement('button'); b.className = 'tn-c' + (duenos().includes(id) ? '' : ' nuevo') + (ap()['tinte' + parte] === hex ? ' sel' : '');
          b.style.background = hex; b.title = nombre + (duenos().includes(id) ? '' : ` · ${PRECIO} z`);
          b.onclick = () => { if (!poner(parte, id)) { G.aviso = { txt: 'No te alcanza el zeny', t: 2, chico: true }; return; } refrescar(base); };
          fila.appendChild(b);
        }
        c.appendChild(fila);
      }
      const v = document.createElement('canvas'); v.width = 90; v.height = 120; v.className = 'tn-vista'; c.appendChild(v);
      const t0 = performance.now();
      (function anim() { if (!v.isConnected) return; RENDER.miniatura(v, GUARDADO.pj.class || 'novice', (performance.now() - t0) / 1000, ap(), 0, 0); requestAnimationFrame(anim); })();
    } }));
  }
  function refrescar(base) { PANEL.cerrar(); abrir(base); }
  return { LISTA, PRECIO, duenos, comprar, poner, abrir };
})();
