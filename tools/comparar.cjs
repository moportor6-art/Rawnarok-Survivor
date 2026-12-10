// Escena de combate para comparar versiones del juego: capturas y video.
// Uso: node tools/comparar.cjs <carpeta www> <salida> [clase]   (clase: hunter | knight | wizard | priest…)
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const WWW = path.resolve(process.argv[2]), OUT = path.resolve(process.argv[3]), CLASE = process.argv[4] || 'wizard';
const HOST = 'https://ragnarok.offline/';
const MIME = { html: 'text/html', js: 'text/javascript', css: 'text/css', png: 'image/png', json: 'application/json', ogg: 'audio/ogg', mp3: 'audio/mpeg', wav: 'audio/wav', webp: 'image/webp' };
(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const browser = await chromium.launch({ channel: 'chrome' }).catch(() => chromium.launch());
  const ctx = await browser.newContext({ viewport: { width: 1280, height: 720 }, recordVideo: { dir: OUT, size: { width: 1280, height: 720 } } });
  const page = await ctx.newPage();
  page.on('pageerror', e => console.log('error:', e.message));
  await page.route('**/*', r => {
    const u = new URL(r.request().url());
    if (u.origin + '/' !== HOST) return r.abort();
    const f = path.join(WWW, decodeURIComponent(u.pathname === '/' ? '/index.html' : u.pathname));
    if (!fs.existsSync(f)) return r.fulfill({ status: 404, body: '' });
    r.fulfill({ status: 200, contentType: MIME[path.extname(f).slice(1)] || 'application/octet-stream', body: fs.readFileSync(f) });
  });
  await page.goto(HOST);
  await page.waitForSelector('#m-jugar', { state: 'visible' });
  await page.click('#m-jugar'); await page.waitForSelector('#seleccion', { state: 'visible' });
  await page.click('#s-jugar'); await page.waitForSelector('#crear', { state: 'visible' });
  await page.fill('#c-nombre', 'Comparar'); await page.selectOption('#c-meta', CLASE);
  await page.click('#c-listo');
  await page.waitForFunction(() => G && G.ciudad === 'prontera' && MAPA.listo && G.t > 0.3, null, { timeout: 60000 });
  await page.screenshot({ path: `${OUT}/1-prontera.png` });
  await page.evaluate(clase => {
    const pj = GUARDADO.pj; pj.class = clase; pj.baseLevel = 60; pj.jobLevel = 30; pj.skills = {}; pj.skillPoints = 0;
    for (const id of CLASES[clase].habs) pj.skills[id] = 5;
    GUARDADO.guardar(); UI.irAMundo('prt_fild08');
  }, CLASE);
  await page.waitForFunction(() => MAPA.listo && G && !G.ciudad && G.t > 0.2, null, { timeout: 60000 });
  await page.screenshot({ path: `${OUT}/2-entrada.png` });
  await page.evaluate(() => { G.t = 150; });
  const sacar = async n => page.screenshot({ path: `${OUT}/${n}.png` });
  for (let i = 0; i < 8; i++) { await page.waitForTimeout(900); await sacar('3-combate-' + i); }
  await page.evaluate(() => { G.P.vida = G.D.vidaMax; });
  await page.waitForTimeout(1500);
  await ctx.close(); await browser.close();
  const v = fs.readdirSync(OUT).find(f => f.endsWith('.webm'));
  if (v) fs.renameSync(path.join(OUT, v), path.join(OUT, 'video.webm'));
  console.log('listo', OUT);
})().catch(e => { console.error(e); process.exit(1); });
