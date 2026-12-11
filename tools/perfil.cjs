// 0.52.2: perfil de rendimiento: avanza una salida larga con un mago y mide actualizar() y dibujar() + perfil de CPU.
// Uso: node tools/perfil.cjs [clase] [segundos] [mundo]   (ej. node tools/perfil.cjs wizard 1500 pay_fild08)
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const WWW = path.resolve(__dirname, '../app/src/main/assets/www'), HOST = 'https://ragnarok.offline/';
const MIME = { html: 'text/html', js: 'text/javascript', css: 'text/css', png: 'image/png', json: 'application/json', mp3: 'audio/mpeg', wav: 'audio/wav', webp: 'image/webp' };
const clase = process.argv[2] || 'wizard', tmax = +process.argv[3] || 1500, mundo = process.argv[4] || 'pay_fild08';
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
  const r1 = await page.evaluate(tmax => {
    G.pausa = true; const dt = 1 / 30; let n = 0, tAct = 0;
    while (G.t < tmax && !G.fin && n < 120000) { if (G.modal) G.modal = null; G.P.vida = G.D.vidaMax; const t0 = performance.now(); actualizar(dt); tAct += performance.now() - t0; n++; }
    G.pausa = false; return { t: Math.round(G.t), enemigos: G.enemigos.length, fx: G.fx.length, nivel: G.P.nivel, area: G.D.area, msActualizar: +(tAct / n).toFixed(2), clima: G.clima || (typeof MUNDO !== 'undefined' && MUNDO.estado ? MUNDO.estado() : '') };
  }, tmax);
  console.log('estado', JSON.stringify(r1));
  const exp = await page.evaluate(() => {
    const med = () => { let t = 0; for (let i = 0; i < 30; i++) { G.P.vida = G.D.vidaMax; actualizar(1 / 30); const t0 = performance.now(); RENDER.dibujar(); t += performance.now() - t0; } return +(t / 30).toFixed(1); };
    const o = {}; for (const f of [1, 0.5, 0.25, 0.05]) { window.FXESC = f; o['FXESC ' + f] = med(); } window.FXESC = 1;
    const fx = G.fx; const oc = OPC.datos.efectos; G.fx = []; o['sin efectos (G.fx vacío; vuelven a nacer)'] = med(); return o;
  });
  console.log('experimentos ms/dibujar', JSON.stringify(exp));
  const topImg = await page.evaluate(() => {   // tiempo de drawImage por origen
    const T = {}, orig = CanvasRenderingContext2D.prototype.drawImage; CanvasRenderingContext2D.prototype.drawImage = function (im, ...a) {
      const t0 = performance.now(); const r = orig.call(this, im, ...a); const k = (im.src ? im.src.replace(/^.*\/assets\//, '').replace(/\?.*/, '') : (im.tagName || 'canvas') + (im.width ? im.width + 'x' + im.height : ''));
      const o = T[k] || (T[k] = { ms: 0, n: 0 }); o.ms += performance.now() - t0; o.n++; return r; };
    for (let i = 0; i < 60; i++) { G.P.vida = G.D.vidaMax; actualizar(1 / 30); RENDER.dibujar(); }
    CanvasRenderingContext2D.prototype.drawImage = orig;
    return Object.entries(T).sort((a, b) => b[1].ms - a[1].ms).slice(0, 14).map(([k, v]) => (v.ms / 60).toFixed(2) + 'ms/frame ' + v.n / 60 + ' llamadas ' + k);
  });
  console.log('drawImage por origen:\n' + topImg.join('\n'));
  const cdp = await page.context().newCDPSession(page); await cdp.send('Profiler.enable'); await cdp.send('Profiler.start');
  const r2 = await page.evaluate(async () => {
    const o = { dib: 0, act: 0, n: 0 }; G.pausa = true;
    for (let i = 0; i < 90; i++) { G.P.vida = G.D.vidaMax; let t0 = performance.now(); actualizar(1 / 30); o.act += performance.now() - t0; t0 = performance.now(); RENDER.dibujar(); o.dib += performance.now() - t0; o.n++; }
    return { msAct: +(o.act / o.n).toFixed(2), msDibujar: +(o.dib / o.n).toFixed(2), fx: G.fx.length, enemigos: G.enemigos.length, tipos: Object.entries(G.fx.reduce((m, f) => (m[f.tipo === 'ro' ? 'ro:' + f.ef : f.tipo] = (m[f.tipo === 'ro' ? 'ro:' + f.ef : f.tipo] || 0) + 1, m), {})).sort((a, b) => b[1] - a[1]).slice(0, 12) };
  });
  const { profile } = await cdp.send('Profiler.stop');
  console.log('frames', JSON.stringify(r2));
  const self = {}, dt = profile.timeDeltas; const nodos = new Map(profile.nodes.map(n => [n.id, n]));
  profile.samples.forEach((id, i) => { const n = nodos.get(id); const k = n.callFrame.functionName + ' ' + path.basename(n.callFrame.url) + ':' + n.callFrame.lineNumber; self[k] = (self[k] || 0) + (dt[i] || 0); });
  const tot = Object.values(self).reduce((a, b) => a + b, 0);
  console.log(Object.entries(self).sort((a, b) => b[1] - a[1]).slice(0, 18).map(([k, v]) => (v / tot * 100).toFixed(1) + '% ' + k).join('\n'));
  await b.close();
})();
