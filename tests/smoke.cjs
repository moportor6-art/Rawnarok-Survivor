// Prueba automática del juego sin internet: menú, partida, subir de nivel, cambio de clase, jefes y fin.
// Uso: node tests/smoke.cjs <carpeta www> <carpeta capturas>
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const WWW = path.resolve(process.argv[2] || 'app/src/main/assets/www'), OUT = process.argv[3] || 'capturas';
const HOST = 'https://ragnarok.offline/';
const MIME = { html: 'text/html', js: 'text/javascript', css: 'text/css', png: 'image/png', json: 'application/json', ogg: 'audio/ogg', mp3: 'audio/mpeg', wav: 'audio/wav', webp: 'image/webp' };

(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const browser = await chromium.launch({ channel: 'chrome' }).catch(() => chromium.launch());
  const page = await browser.newPage({ viewport: { width: 915, height: 412 }, hasTouch: true });
  const errores = [];
  page.on('pageerror', e => errores.push('error: ' + e.message));
  page.on('console', m => { if (m.type() === 'error') errores.push('consola: ' + m.text()); });
  // Igual que la APK: el juego se sirve desde la carpeta y nada sale a internet
  await page.route('**/*', r => {
    const u = new URL(r.request().url());
    if (u.origin + '/' !== HOST) { errores.push('intentó salir a internet: ' + u.href); return r.abort(); }
    const f = path.join(WWW, decodeURIComponent(u.pathname === '/' ? '/index.html' : u.pathname));
    if (!f.startsWith(WWW) || !fs.existsSync(f)) { errores.push('falta archivo: ' + u.pathname); return r.fulfill({ status: 404, body: '' }); }
    r.fulfill({ status: 200, contentType: MIME[path.extname(f).slice(1)] || 'application/octet-stream', body: fs.readFileSync(f) });
  });
  const CLASES_SEGUNDA = c => ['knight', 'wizard', 'hunter', 'priest', 'assassin', 'blacksmith'].includes(c);
  const paso = async (nombre, fn) => { await fn(); console.log('ok ·', nombre); };

  await page.goto(HOST);
  await paso('menú', async () => { await page.waitForSelector('#m-jugar', { state: 'visible' }); await page.screenshot({ path: `${OUT}/1-menu.png` }); });
  await paso('empezar partida', async () => {
    await page.click('#m-jugar');
    // la primera vez pide crear el personaje
    await page.waitForSelector('#crear', { state: 'visible' });
    await page.click('#c-sexo-f'); await page.click('#c-pelo-s'); await page.click('#c-cpelo-s'); await page.click('#c-ropa-s');
    await page.waitForTimeout(600);
    await page.screenshot({ path: `${OUT}/1b-crear.png` });
    await page.click('#c-listo');
    // elegir mundo: el primero (Campo de Prontera)
    await page.waitForSelector('#mundos', { state: 'visible' });
    await page.waitForTimeout(400);
    await page.screenshot({ path: `${OUT}/1c-mundos.png` });
    await page.click('#mundos-ops button');
    await page.waitForFunction(() => G && G.t > 0);
    const x0 = await page.evaluate(() => G.P.x);
    await page.keyboard.down('KeyD'); await page.waitForTimeout(1500); await page.keyboard.up('KeyD');
    if (!(await page.evaluate(x0 => G && G.t > 0.5 && G.P.x > x0 + 20, x0))) throw new Error('el jugador no se movió');
    if (!(await page.evaluate(() => MAPA.libre(G.P.x, G.P.y)))) throw new Error('el jugador quedó en un lugar no pisable');
    await page.waitForTimeout(500);
    await page.screenshot({ path: `${OUT}/2-partida.png` });
  });
  // Simula la partida a toda velocidad eligiendo siempre la primera opción en cada ventana
  const simular = segs => page.evaluate(segs => {
    const cerrar = () => { if (G.modal === 'clase') document.querySelector('#clase-ops button').click(); else if (G.modal === 'subir') document.querySelector('#subir-ops button').click(); };
    for (let i = 0; i < segs * 30 && !G.fin; i++) {
      cerrar();
      G.P.vida = G.D.vidaMax;   // inmortal para llegar al final
      actualizar(1 / 30);
    }
    cerrar();   // no dejar una ventana de mejora abierta al terminar
    return { t: G.t, nivel: G.P.nivel, clase: G.P.clase, enemigos: G.enemigos.length, habs: Object.keys(G.P.habs).length };
  }, segs);
  await paso('subir de nivel y cambiar de clase', async () => {
    const r = await simular(200);
    console.log('   ', JSON.stringify(r));
    if (r.nivel < 10 || r.clase === 'novice') throw new Error('no llegó al cambio de clase');
    await page.screenshot({ path: `${OUT}/3-clase.png` });
  });
  await paso('segunda clase a nivel 40', async () => {
    await page.evaluate(() => { const P = G.P; P.exp = 0; while (P.nivel < 40) { P.nivel++; } G.pendientes = 0; });
    const r = await simular(2);
    if (!CLASES_SEGUNDA(r.clase)) throw new Error('no cambió a 2ª clase: ' + r.clase);
    await page.screenshot({ path: `${OUT}/3b-segunda.png` });
  });
  await paso('jefe Baphomet', async () => {
    await page.evaluate(() => { G.t = 719; });
    await simular(3);
    if (!(await page.evaluate(() => G.jefe && G.jefe.id === 'baphomet'))) throw new Error('no apareció el MVP');
    await page.evaluate(() => { G.jefe.x = G.P.x + 60; G.jefe.y = G.P.y; });
    await page.evaluate(() => RENDER.dibujar());
    await page.screenshot({ path: `${OUT}/4-mvp.png` });
  });
  await paso('pausa', async () => { await page.click('#h-pausa'); await page.waitForSelector('#pausa', { state: 'visible' }); await page.screenshot({ path: `${OUT}/5-pausa.png` }); await page.click('#p-seguir'); });
  await paso('los 6 mundos cargan y se juegan', async () => {
    for (const id of await page.evaluate(() => MUNDOS.map(m => m.id))) {
      const r = await page.evaluate(async id => {
        UI.jugarEn(id);
        await new Promise(ok => setTimeout(ok, 700));
        for (let i = 0; i < 20 * 30; i++) { if (G.modal === 'subir') document.querySelector('#subir-ops button').click(); else if (G.modal === 'clase') document.querySelector('#clase-ops button').click(); G.P.vida = G.D.vidaMax; actualizar(1 / 30); }
        G.t = G.mundo.jefes[2].t - 1; for (let i = 0; i < 60; i++) { G.P.vida = G.D.vidaMax; actualizar(1 / 30); }
        RENDER.dibujar();
        return { id, libre: MAPA.libre(G.P.x, G.P.y), enemigos: G.enemigos.length, mvp: !!(G.jefe && G.jefe.m.mvp) };
      }, id);
      if (!r.libre || !r.enemigos || !r.mvp) throw new Error('mundo con problemas: ' + JSON.stringify(r));
      await page.waitForTimeout(300);
      await page.screenshot({ path: `${OUT}/7-${id}.png` });
      console.log('   ', JSON.stringify(r));
    }
  });
  await paso('Kafra: mejoras, refinar, mascotas y partida con mascota', async () => {
    await page.evaluate(() => { CUENTA.ganar(60000); G = null; UI.kafra('mejoras'); });
    await page.waitForSelector('#kafra', { state: 'visible' });
    await page.click('#k-lista .k-fila button');
    await page.click('.k-tabs button[data-tab="refinar"]');
    await page.click('#k-lista .k-fila button');
    await page.waitForTimeout(400);
    await page.screenshot({ path: `${OUT}/8-kafra-refinar.png` });
    await page.click('.k-tabs button[data-tab="mascotas"]');
    await page.click('#k-lista .k-fila button');
    await page.waitForTimeout(500);
    await page.screenshot({ path: `${OUT}/8-kafra-mascotas.png` });
    const c = await page.evaluate(() => ({ mejoras: Object.keys(CUENTA.datos.mejoras).length, mascota: CUENTA.datos.mascota }));
    if (!c.mejoras || !c.mascota) throw new Error('la Kafra no guardó: ' + JSON.stringify(c));
    const r = await page.evaluate(async () => {
      UI.jugarEn('prt_fild08'); await new Promise(ok => setTimeout(ok, 600));
      G.botin.push({ x: G.P.x + 5, y: G.P.y, tipo: 'carta', id: 'poring' });
      for (let i = 0; i < 90; i++) { G.P.vida = G.D.vidaMax; actualizar(1 / 30); }
      RENDER.dibujar();
      return { mascota: !!G.mascota, poring: G.P.cartas.poring || 0, zeny: G.zeny };
    });
    if (!r.mascota || !r.poring) throw new Error('partida sin mascota o sin carta: ' + JSON.stringify(r));
    await page.waitForTimeout(300);
    await page.screenshot({ path: `${OUT}/8-mascota.png` });
  });
  await paso('victoria', async () => {
    await page.evaluate(() => { G.t = DURACION - 1; });
    await simular(3);
    await page.waitForSelector('#fin', { state: 'visible' });
    await page.screenshot({ path: `${OUT}/6-fin.png` });
  });
  await browser.close();
  if (errores.length) { console.error(errores.join('\n')); process.exit(1); }
  console.log('Todo bien');
})().catch(e => { console.error(e); process.exit(1); });
