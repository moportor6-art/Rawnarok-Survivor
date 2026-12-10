// Simulador de balance (0.15.6): un bot juega salidas sin render y avanza el juego a mano. Uso: node tools/simular.cjs '[["knight",60,"pay_fild08"]]' 900   (opcional 4º dato: id de jefe para un duelo)
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const WWW = require('path').resolve(__dirname, '../app/src/main/assets/www'), HOST = 'https://ragnarok.offline/';
const MIME = { html: 'text/html', js: 'text/javascript', css: 'text/css', png: 'image/png', json: 'application/json', ogg: 'audio/ogg', mp3: 'audio/mpeg', wav: 'audio/wav', webp: 'image/webp' };
const casos = JSON.parse(process.argv[2]);   // [[clase, nivelBase, mundo], ...]
const maxT = +process.argv[3] || 1500;
(async () => {
  const b = await chromium.launch(); const page = await (await b.newContext({ viewport: { width: 960, height: 540 } })).newPage();
  page.on('pageerror', e => console.log('error:', e.message));
  await page.route('**/*', r => { const u = new URL(r.request().url()); if (u.origin + '/' !== HOST) return r.abort();
    const f = path.join(WWW, decodeURIComponent(u.pathname === '/' ? '/index.html' : u.pathname)); if (!fs.existsSync(f)) return r.fulfill({ status: 404, body: '' });
    r.fulfill({ status: 200, contentType: MIME[path.extname(f).slice(1)] || 'application/octet-stream', body: fs.readFileSync(f) }); });
  await page.goto(HOST); await page.waitForSelector('#m-jugar', { state: 'visible' });
  await page.click('#m-jugar'); await page.waitForSelector('#seleccion', { state: 'visible' });
  await page.click('#s-jugar'); await page.waitForSelector('#crear', { state: 'visible' });
  await page.fill('#c-nombre', 'Sim'); await page.click('#c-listo');
  await page.waitForFunction(() => G && G.ciudad === 'prontera' && MAPA.listo && G.t > 0.3, null, { timeout: 60000 });
  for (const [clase, nivel, mundo, jefeId] of casos) {
    await page.evaluate(([clase, nivel, mundo]) => {
      const pj = GUARDADO.pj; pj.class = clase; pj.baseLevel = nivel; pj.jobLevel = Math.min(50, 10 + Math.floor(nivel / 2)); pj.auto = true; OPC.poner('auto', true);
      // puntos de estadística como los repartiría Auto: todos los de nivel
      pj.stats = { str: 1, agi: 1, vit: 1, int: 1, dex: 1, luk: 1 }; pj.statPoints = 0; for (let l = 2; l <= nivel; l++) pj.statPoints += puntosPorNivel(l); pj.repartir = 'auto'; pj.meta = ''; repartirAuto();
      pj.skills = {}; pj.skillPoints = 0; for (const id of CLASES[clase].habs) pj.skills[id] = Math.min(HABILIDADES[id].max, Math.ceil(nivel / 15));
      pj.equipment = {}; pj.inventory = []; pj.armaDada = false; EQUIPO.asegurar();
      // el mejor equipo que sus tiendas darían al nivel (sin gastar zeny): se usa lo mejor de la tienda usable
      const todo = [].concat(...Object.values(EQUIPO.STOCK)); for (const id of todo) pj.inventory.push(EQUIPO.nuevo(id)); EQUIPO.equiparMejor(); pj.inventory = [];
      GUARDADO.guardar();
      UI.irAMundo(mundo);
    }, [clase, nivel, mundo]);
    await page.waitForFunction(() => MAPA.listo && G && !G.ciudad && G.t >= 0, null, { timeout: 60000 });
    const r = await page.evaluate(([maxT, jefeId]) => {
      G.pausa = true;
      if (jefeId) { G.aparecer = -1e9; G.mundo = Object.assign({}, G.mundo, { jefes: [] }); G.t = 700; window.__j = crearMonstruo(jefeId); }   // el bucle real se detiene: se avanza a mano
      const dtv = 1 / 30; let visto = 0, minVida = 1;
      const base = CLASES[GUARDADO.pj.class].base || GUARDADO.pj.class;
      const dist = ['mage', 'wizard', 'archer', 'hunter', 'acolyte', 'priest', 'highwizard', 'sniper', 'highpriest'].includes(base) || ['mage','archer','acolyte'].includes(GUARDADO.pj.class) || ['wizard','hunter','priest','highwizard','sniper','highpriest'].includes(GUARDADO.pj.class);
      ENTRADA.dir = () => {   // bot: los de distancia huyen; los de cuerpo a cuerpo se acercan mientras tengan vida
        let x = 0, y = 0, cerca = null, cd = 1e9; const f = G.P.vida / G.D.vidaMax;
        for (const e of G.enemigos) { const dx = G.P.x - e.x, dy = G.P.y - e.y, d = Math.hypot(dx, dy); if (d < cd) { cd = d; cerca = e; } if (d < 230 && d > 0.1) { const w = 1 / (d * d); x += dx / d * w * 9000; y += dy / d * w * 9000; } }
        if (!dist && cerca && f > 0.45 && cd < 400) { if (cd > 55) { x = cerca.x - G.P.x; y = cerca.y - G.P.y; } else { x = 0; y = 0; } }
        else if (!x && !y) { let m = null, md = 1e9; for (const b of G.botin) { const d = Math.hypot(b.x - G.P.x, b.y - G.P.y); if (d < md) { md = d; m = b; } } if (m) { x = m.x - G.P.x; y = m.y - G.P.y; } else { x = Math.cos(G.t * 0.3); y = Math.sin(G.t * 0.21); } }
        const l = Math.hypot(x, y); return l ? { x: x / l, y: y / l } : { x: 0, y: 0 };
      };
      const out = { t: 0, nivel: 0, zeny: 0, muertes: 0, jefes: 0, mvps: 0, vidaMin: 1, ciclo: 0, fin: null, vidaMax: 0 };
      let pasos = 0;
      const t0 = G.t; const jt = {};
      while (!G.fin && G.t < (jefeId ? t0 + 150 : maxT) && pasos < 200000 && !(jefeId && window.__j.vida <= 0)) {
        if (G.modal) { G.modal = null; }
        actualizar(dtv); pasos++;
        for (const e of G.enemigos) if (e.m.jefe && !jt[e.id + (e.spr||'')]) jt[e.id + (e.spr||'')] = { o: e, t0: Math.round(G.t) };
        for (const k in jt) if (!jt[k].t1 && jt[k].o.vida <= 0) jt[k].t1 = Math.round(G.t);
        const f = G.P.vida / G.D.vidaMax; if (f < out.vidaMin) out.vidaMin = f;
      }
      out.t = Math.round(G.t); out.nivel = G.P.nivel; out.zeny = G.zeny; out.muertes = G.muertes; out.mvps = G.mvps; out.ciclo = G.ciclo; out.fin = G.fin; out.vidaMax = Math.round(G.D.vidaMax); out.vidaMin = +out.vidaMin.toFixed(2);
      out.dano = +(G.D.fis || 0).toFixed(2); out.jefes = Object.entries(jt).map(([k, v]) => k + '@' + v.t0 + (v.t1 ? '→' + (v.t1 - v.t0) + 's' : '✗')).join(' ');
      if (jefeId) { out.ttk = window.__j.vida <= 0 ? Math.round(G.t - t0) : null; out.vidaJefe = Math.round(window.__j.vida / window.__j.vidaMax * 100); out.hpJefe = Math.round(window.__j.vidaMax); }
      return out;
    }, [maxT, jefeId]);
    console.log(clase, nivel, mundo, jefeId || '', JSON.stringify(r));
    await page.evaluate(() => { G.fin = G.fin || 'derrota'; UI.aCiudad('prontera', 'plaza'); });
    await page.waitForFunction(() => G && G.ciudad === 'prontera' && MAPA.listo && G.t > 0.1, null, { timeout: 60000 });
  }
  await b.close();
})();
