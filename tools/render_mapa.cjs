// Renderiza un mapa preparado por mapa_prep.py: mosaicos del suelo y una imagen por objeto (árbol, roca, muralla…).
// Uso: node render_mapa.cjs <carpeta de mapa_prep> <salida>
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const DIR = path.resolve(process.argv[2]), OUT = path.resolve(process.argv[3]);
const TAM = 1024;
const K = +process.env.RO_K || 1;   // 0.31: factor de resolución (1 = normal; 1.5 / 2 = mapas en alta definición). Las coordenadas del JSON siguen siendo las de 1×.

const PAGINA = `<!DOCTYPE html><script>const K = ${K};</script><canvas id=c width=${TAM} height=${TAM}></canvas><script>
const c = document.getElementById('c');
const gl = c.getContext('webgl2', { preserveDrawingBuffer: true, premultipliedAlpha: false, antialias: true, alpha: true });
const VS = \`#version 300 es
in vec3 p; in vec2 uv; in vec2 lm; in vec3 n;
uniform vec4 vp; uniform vec2 zr; uniform vec3 cam;
out vec2 vuv; out vec2 vlm; out vec3 vn;
void main(){
  float sx = p.x * cam.x, sy = (cam.z * p.y - cam.y * p.z) * cam.x, d = cam.y * p.y + cam.z * p.z;
  gl_Position = vec4((sx - vp.x) / vp.z * 2.0 - 1.0, 1.0 - (sy - vp.y) / vp.w * 2.0, (d - zr.x) / (zr.y - zr.x) * 2.0 - 1.0, 1.0);
  vuv = uv; vlm = lm; vn = n;
}\`;
const FS = \`#version 300 es
precision highp float;
in vec2 vuv; in vec2 vlm; in vec3 vn;
uniform sampler2D tex; uniform sampler2D lmt; uniform int modo; uniform vec3 L, dif, amb; uniform float op, alfa;
out vec4 color;
void main(){
  vec4 t = texture(tex, vuv);
  if (t.a < 0.5) discard;
  float w = modo == 1 ? abs(dot(normalize(vn), L)) : max(dot(normalize(vn), L), 0.0);
  vec3 luz = amb * op + dif * w;
  if (modo == 0) { vec4 m = texture(lmt, vlm); color = vec4(t.rgb * clamp(m.a * luz, 0.0, 1.0) + m.rgb, 1.0); }
  else if (modo == 1) color = vec4(t.rgb * clamp(luz, 0.0, 1.0), 1.0);
  else color = vec4(t.rgb, alfa);
}\`;
function sh(t, s) { const o = gl.createShader(t); gl.shaderSource(o, s); gl.compileShader(o); if (!gl.getShaderParameter(o, gl.COMPILE_STATUS)) throw gl.getShaderInfoLog(o); return o; }
const pr = gl.createProgram(); gl.attachShader(pr, sh(gl.VERTEX_SHADER, VS)); gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, FS)); gl.linkProgram(pr); gl.useProgram(pr);
const U = n => gl.getUniformLocation(pr, n);
let INFO, TEXS = [], LMT;
function cargarImg(src) { return new Promise((ok, mal) => { const i = new Image(); i.onload = () => ok(i); i.onerror = mal; i.src = src; }); }
function subir(img, repetir) {
  const t = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, t);
  gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, img);
  gl.generateMipmap(gl.TEXTURE_2D);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, repetir ? gl.LINEAR_MIPMAP_LINEAR : gl.LINEAR);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
  const w = repetir ? gl.REPEAT : gl.CLAMP_TO_EDGE;
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, w); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, w);
  return t;
}
window.iniciar = async () => {
  INFO = await (await fetch('/geo.json')).json();
  const buf = await (await fetch('/geo.bin')).arrayBuffer();
  const vb = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, vb); gl.bufferData(gl.ARRAY_BUFFER, buf, gl.STATIC_DRAW);
  const at = (n, k, o) => { const l = gl.getAttribLocation(pr, n); gl.enableVertexAttribArray(l); gl.vertexAttribPointer(l, k, gl.FLOAT, false, 40, o * 4); };
  at('p', 3, 0); at('uv', 2, 3); at('lm', 2, 5); at('n', 3, 7);
  for (let i = 0; i < INFO.texturas; i++) TEXS.push(subir(await cargarImg('/tex/' + i + '.png'), true));
  LMT = subir(await cargarImg('/lightmap.png'), false);
  gl.uniform1i(U('tex'), 0); gl.uniform1i(U('lmt'), 1);
  gl.uniform3fv(U('cam'), [INFO.cam.S * K, INFO.cam.sen, INFO.cam.cos]);
  gl.uniform2f(U('zr'), INFO.pant.z0 - 10, INFO.pant.z1 + 10);
  const L = INFO.luz.dir, l = Math.hypot(...L); gl.uniform3fv(U('L'), L.map(v => v / l));
  gl.uniform3fv(U('dif'), INFO.luz.dif); gl.uniform3fv(U('amb'), INFO.luz.amb); gl.uniform1f(U('op'), INFO.luz.op);
  gl.activeTexture(gl.TEXTURE1); gl.bindTexture(gl.TEXTURE_2D, LMT); gl.activeTexture(gl.TEXTURE0);
  gl.enable(gl.DEPTH_TEST); gl.depthFunc(gl.LEQUAL);
  return { objetos: INFO.objetos, pant: INFO.pant };
};
function dibujar(capaOk, modo, alfa = 1) {
  gl.uniform1i(U('modo'), modo); gl.uniform1f(U('alfa'), alfa);
  for (const g of INFO.grupos) if (capaOk(g.capa)) { gl.bindTexture(gl.TEXTURE_2D, TEXS[g.tex]); gl.drawArrays(gl.TRIANGLES, g.ini, g.n); }
}
function vista(x, y, w, h) { const W = Math.ceil(w * K), H = Math.ceil(h * K); c.width = W; c.height = H; gl.viewport(0, 0, W, H); gl.uniform4f(U('vp'), x * K, y * K, W, H); }
const esSuelo = k => k === 'suelo' || k === 'suelo_obj';
window.mosaico = (x, y, w, h) => {
  vista(x, y, w, h); gl.clearColor(0, 0, 0, 1);   // fuera del suelo, negro como en RO gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
  gl.disable(gl.BLEND); gl.depthMask(true);
  dibujar(k => k === 'suelo', 0); dibujar(k => k === 'suelo_obj', 1);
  gl.enable(gl.BLEND); gl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA); gl.depthMask(false);
  dibujar(k => k === 'agua', 2, 0.6);
  gl.depthMask(true);
  return c.toDataURL('image/png');
};
window.objeto = (capa, x, y, w, h) => {
  vista(x, y, w, h); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
  gl.disable(gl.BLEND); gl.depthMask(true);
  gl.colorMask(false, false, false, false); dibujar(esSuelo, 0); gl.colorMask(true, true, true, true);   // el suelo tapa lo que queda enterrado
  dibujar(k => k === capa, 1);
  return c.toDataURL('image/png');
};
</script>`;

(async () => {
  fs.mkdirSync(path.join(OUT, 'suelo'), { recursive: true }); fs.mkdirSync(path.join(OUT, 'obj'), { recursive: true });
  const browser = await chromium.launch({ channel: 'chrome', args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const page = await browser.newPage();
  page.on('pageerror', e => console.error('error página:', e.message));
  page.on('console', m => console.log('página:', m.text()));
  await page.route('http://mapa.local/**', r => {
    const u = new URL(r.request().url()).pathname;
    if (u === '/') return r.fulfill({ contentType: 'text/html', body: PAGINA });
    const f = path.join(DIR, decodeURIComponent(u));
    r.fulfill({ body: fs.readFileSync(f), contentType: u.endsWith('.png') ? 'image/png' : u.endsWith('.json') ? 'application/json' : 'application/octet-stream' });
  });
  await page.goto('http://mapa.local/');
  const { objetos, pant } = await page.evaluate(() => iniciar());
  const guardar = (url, f) => fs.writeFileSync(f, Buffer.from(url.split(',')[1], 'base64'));
  const X0 = Math.floor(pant.x0), Y0 = Math.floor(pant.y0);
  const cols = Math.ceil((pant.x1 - X0) / TAM), filas = Math.ceil((pant.y1 - Y0) / TAM);
  for (let j = 0; j < filas; j++) for (let i = 0; i < cols; i++)
    guardar(await page.evaluate(a => mosaico(...a), [X0 + i * TAM, Y0 + j * TAM, TAM, TAM]), path.join(OUT, 'suelo', `${i}_${j}.png`));
  console.log(`suelo: ${cols}x${filas} mosaicos`);
  const lista = [];
  for (const o of objetos) {
    const x = Math.floor(o.x0) - 2, y = Math.floor(o.y0) - 2, w = Math.min(4096, Math.ceil(o.x1 - x) + 4), h = Math.min(4096, Math.ceil(o.y1 - y) + 4);
    guardar(await page.evaluate(a => objeto(...a), [o.capa, x, y, w, h]), path.join(OUT, 'obj', o.capa + '.png'));
    lista.push({ ...o, x, y, w, h });
  }
  fs.writeFileSync(path.join(OUT, 'objetos.json'), JSON.stringify({ X0, Y0, cols, filas, tam: TAM, pant, objetos: lista }));
  console.log(`${lista.length} objetos`);
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
