// 0.52.3: mide cuánto tarda en caer un jefe y cuánto daño hace: node tools/jefes.cjs [clase] [mundo] [id jefe] [segundos...]

const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const WWW = path.resolve(__dirname, '../app/src/main/assets/www'), HOST = 'https://ragnarok.offline/';
const MIME = { html: 'text/html', js: 'text/javascript', css: 'text/css', png: 'image/png', json: 'application/json', mp3: 'audio/mpeg', wav: 'audio/wav', webp: 'image/webp' };
const clase = process.argv[2] || 'wizard', mundo = process.argv[3] || 'pay_fild08', jefe = process.argv[4] || 'baphomet', tiempos = (process.argv.slice(5).length ? process.argv.slice(5) : [300, 900, 1500]).map(Number);
(async () => {
  const b = await chromium.launch(); const page = await (await b.newContext({ viewport: { width: 1280, height: 576 } })).newPage();
  page.on('pageerror', e => console.log('error:', e.message));
  await page.route('**/*', r => { const u = new URL(r.request().url()); if (u.origin + '/' !== HOST) return r.abort();
    const f = path.join(WWW, decodeURIComponent(u.pathname === '/' ? '/index.html' : u.pathname)); if (!fs.existsSync(f)) return r.fulfill({ status: 404, body: '' });
    r.fulfill({ status: 200, contentType: MIME[path.extname(f).slice(1)] || 'application/octet-stream', body: fs.readFileSync(f) }); });
  await page.goto(HOST); await page.waitForSelector('#m-jugar', { state: 'visible' });
  await page.click('#m-jugar'); await page.waitForSelector('#seleccion', { state: 'visible' });
  await page.click('#s-jugar'); await page.waitForSelector('#crear', { state: 'visible' });
  await page.fill('#c-nombre', 'Perf'); await page.click('#c-listo');
  await page.waitForFunction(() => G && G.ciudad === 'prontera' && MAPA.listo && G.t > 0.3, null, { timeout: 60000 });
  await page.evaluate(([clase, mundo]) => {
    const pj = GUARDADO.pj; pj.class = clase; pj.baseLevel = 100; pj.jobLevel = 50; pj.auto = true; OPC.poner('auto', true);
    pj.stats = { str: 1, agi: 1, vit: 1, int: 1, dex: 1, luk: 1 }; pj.statPoints = 0; for (let l = 2; l <= 100; l++) pj.statPoints += puntosPorNivel(l); pj.repartir = 'auto'; pj.meta = '';
    pj.skills = {}; pj.skillPoints = 0; for (const id of CLASES[clase].habs) pj.skills[id] = HABILIDADES[id].max;
    UI.irAMundo(mundo);
  }, [clase, mundo]);
  await page.waitForFunction(() => MAPA.listo && G && !G.ciudad && G.t >= 0, null, { timeout: 60000 });
  for (const tm of tiempos) {
    const r = await page.evaluate(([tm, jefe]) => {
      G.pausa = true; const dt = 1 / 30; let n = 0;
      while (G.t < tm && !G.fin && n < 120000) { if (G.modal) G.modal = null; G.P.vida = G.D.vidaMax; actualizar(dt); n++; }
      G.enemigos = G.enemigos.filter(e => e.m.jefe); const nivel = G.P.nivel;
      const e = crearMonstruo(jefe); if (!e) return { err: 'sin punto' };
      e.x = G.P.x + 150; e.y = G.P.y; const vm = e.vidaMax; let t = 0, perd = 0, pico = 0, ult = G.D.vidaMax;
      G.P.vida = G.D.vidaMax * 1e6; const base = G.P.vida;
      while (e.vida > 0 && t < 300) { G.P.vida = base; actualizar(dt); t += dt; perd += base - G.P.vida; }
      return { t: tm, nivel, vidaJefe: Math.round(vm), segundosParaMatarlo: +t.toFixed(1), dañoRecibido: Math.round(perd), dañoPorSeg: +(perd / Math.max(t, 0.1)).toFixed(0), vidaJugador: Math.round(G.D.vidaMax) };
    }, [tm, jefe]);
    console.log(JSON.stringify(r));
  }
  await b.close();
})();
