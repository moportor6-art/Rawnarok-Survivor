'use strict';
// Datos del juego: clases, habilidades, cartas, monstruos y oleadas.
// El arte real (sprites del data.grf) se conecta después; mientras, cada monstruo tiene color y forma de relleno.

// Tipos de habilidad (los mueve juego.js):
//  cerca: golpe al enemigo más cercano · arco: golpe en abanico al frente · aura: pulso alrededor
//  proyectil: dispara a los más cercanos · lluvia: área sobre un enemigo · muro: zona fija que daña
//  curar: recupera vida · pasiva: solo modificadores
const HABILIDADES = {
  golpe:        { nombre: 'Ataque básico',      tipo: 'cerca', fis: true, dano: 20, cd: 0.7, alcance: 70, max: 5, impacto: 'hit', escImp: 0.45, sonImp: 'ef_hit2.wav', desc: 'Golpea al enemigo más cercano.' },
  primeros:     { nombre: 'Primeros auxilios',  tipo: 'curar', cura: 4, cd: 6, max: 5, efecto: 'cure', esc: 0.6, sonido: '_heal_effect.wav', desc: 'Recupera vida cada pocos segundos.' },
  // Espadachín
  bash:         { nombre: 'Bash',               tipo: 'arco', fis: true, dano: 22, cd: 1.1, alcance: 85, angulo: 1.6, max: 5, impacto: 'hit', escImp: 0.8, sonido: 'ef_bash.wav', desc: 'Golpe fuerte en abanico al frente.' },
  magnum:       { nombre: 'Magnum Break',       tipo: 'aura', dano: 18, cd: 3.5, radio: 95, color: '#ff7a2a', empuje: 60, max: 5, efecto: 'firehit1', esc: 1.3, sonido: 'ef_magnumbreak.wav', desc: 'Explosión de fuego a tu alrededor que empuja.' },
  maestria:     { nombre: 'Maestría con espada', tipo: 'pasiva', mods: { danoFis: 0.08 }, max: 5, desc: '+8% de daño físico por nivel.' },
  // Mago
  firebolt:     { nombre: 'Fire Bolt',          tipo: 'proyectil', dano: 14, cd: 1.3, n: 1, vel: 330, color: '#ff5a1f', max: 5, vuelo: 'fire', escVuelo: 0.3, impacto: 'firehit2', escImp: 0.45, sonido: 'ef_firearrow.wav', desc: 'Lanza 1 rayo de fuego más por nivel.' },
  coldbolt:     { nombre: 'Cold Bolt',          tipo: 'proyectil', dano: 10, cd: 1.6, n: 1, vel: 300, color: '#7fd4ff', lento: 0.5, max: 5, impacto: 'icecrash', escImp: 0.35, sonido: 'ef_icearrow.wav', desc: 'Rayos de hielo que ralentizan.' },
  firewall:     { nombre: 'Fire Wall',          tipo: 'muro', dano: 8, cd: 5, dura: 3, largo: 110, color: '#ff8c1a', max: 5, efecto: 'firewall', esc: 0.55, sonido: 'ef_firewall.wav', desc: 'Muro de fuego frente a ti.' },
  // Arquero
  doble:        { nombre: 'Double Strafe',      tipo: 'proyectil', fis: true, dano: 12, cd: 0.9, n: 2, vel: 480, color: '#e8d9a0', max: 5, flecha: true, sonido: 'arrow.wav', sonImp: '_hit_arrow.wav', desc: 'Dos flechas rápidas al más cercano.' },
  lluvia:       { nombre: 'Arrow Shower',       tipo: 'lluvia', fis: true, dano: 16, cd: 2.4, radio: 70, color: '#e8d9a0', max: 5, efecto: 'arrowstorm', esc: 0.7, sonido: 'arrowstorm.wav', desc: 'Lluvia de flechas sobre un grupo.' },
  carga:        { nombre: 'Charge Arrow',       tipo: 'proyectil', fis: true, dano: 20, cd: 2.2, n: 1, vel: 420, color: '#ffe066', empuje: 90, max: 5, flecha: true, impacto: 'windhit', escImp: 0.6, sonido: 'charge.wav', desc: 'Flecha que empuja lejos.' },
  // Acólito
  luz:          { nombre: 'Holy Light',         tipo: 'proyectil', dano: 16, cd: 1.4, n: 1, vel: 360, color: '#fff6b0', max: 5, impacto: 'holyhit', escImp: 0.55, sonido: 'cru_holy cross.wav', desc: 'Rayo de luz sagrada.' },
  heal:         { nombre: 'Heal',               tipo: 'curar', cura: 10, cd: 5, max: 5, efecto: 'recovery', esc: 0.45, sonido: '_heal_effect.wav', desc: 'Curación poderosa.' },
  ruwach:       { nombre: 'Ruwach',             tipo: 'aura', dano: 9, cd: 1.8, radio: 80, color: '#bfe6ff', max: 5, efecto: 'spell', esc: 1.1, sonido: 'ef_ruwach.wav', desc: 'Aura sagrada que quema a los cercanos.' },
  // Ladrón
  envenenar:    { nombre: 'Envenom',            tipo: 'cerca', fis: true, dano: 12, cd: 0.6, alcance: 70, veneno: 6, max: 5, impacto: 'invenom', escImp: 0.5, sonido: 'thief_invenom.wav', desc: 'Golpe rápido que envenena.' },
  doblegolpe:   { nombre: 'Double Attack',      tipo: 'pasiva', mods: { doble: 0.1 }, max: 5, desc: '10% por nivel de golpear dos veces.' },
  piedra:       { nombre: 'Throw Stone',        tipo: 'proyectil', fis: true, dano: 8, cd: 0.7, n: 1, vel: 400, color: '#a89c8a', max: 5, impacto: 'earthhit', escImp: 0.45, sonImp: '_stone.wav', desc: 'Lanza piedras sin parar.' },
  // Mercader
  mammonite:    { nombre: 'Mammonite',          tipo: 'cerca', fis: true, dano: 40, cd: 1.8, alcance: 75, max: 5, impacto: 'steal_coin', escImp: 0.6, sonido: 'ef_coin.wav', desc: 'Golpe enorme pagado con zeny.' },
  carro:        { nombre: 'Cart Revolution',    tipo: 'arco', fis: true, dano: 20, cd: 2, alcance: 110, angulo: 6.3, empuje: 50, max: 5, efecto: 'cartrevolution', esc: 0.9, sonido: 'bowling_bash.wav', desc: 'Gira el carro y golpea todo alrededor.' },
  descuento:    { nombre: 'Descuento',          tipo: 'pasiva', mods: { botin: 0.1 }, max: 5, desc: '+10% de experiencia y botín por nivel.' },
};

const CLASES = {
  novice:   { nombre: 'Novato',      color: '#d9b38c', habs: ['golpe', 'primeros'] },
  swordman: { nombre: 'Espadachín',  color: '#5b7bd5', habs: ['bash', 'magnum', 'maestria'], desc: 'Cuerpo a cuerpo y mucha vida.', mods: { vidaMax: 40 } },
  mage:     { nombre: 'Mago',        color: '#9b59d0', habs: ['firebolt', 'coldbolt', 'firewall'], desc: 'Magia a distancia y en área.' },
  archer:   { nombre: 'Arquero',     color: '#4caf50', habs: ['doble', 'lluvia', 'carga'], desc: 'Flechas rápidas y lejanas.' },
  acolyte:  { nombre: 'Acólito',     color: '#f0e6c8', habs: ['luz', 'heal', 'ruwach'], desc: 'Luz sagrada y curación.' },
  thief:    { nombre: 'Ladrón',      color: '#6d6d6d', habs: ['envenenar', 'doblegolpe', 'piedra'], desc: 'Rápido, veneno y golpes dobles.', mods: { vel: 0.1 } },
  merchant: { nombre: 'Mercader',    color: '#c9873a', habs: ['mammonite', 'carro', 'descuento'], desc: 'Golpes caros y más botín.' },
};
const NIVEL_CAMBIO_CLASE = 10;

// Atributos de Ragnarok: cada elección suma +3 puntos.
const ATRIBUTOS = {
  str: { nombre: 'FUE (STR)', desc: '+3% daño físico por punto' },
  agi: { nombre: 'AGI',       desc: '+3% velocidad de ataque y +1% de movimiento por punto' },
  vit: { nombre: 'VIT',       desc: '+8 vida máxima y regeneración por punto' },
  int: { nombre: 'INT',       desc: '+3% daño mágico y +2% área por punto' },
  dex: { nombre: 'DES (DEX)', desc: '+2% daño y +3% vel. de proyectil por punto' },
  luk: { nombre: 'SUE (LUK)', desc: '+1.5% de crítico por punto' },
};
const PUNTOS_ATRIBUTO = 3;

// Cartas: mejoras pasivas (hasta 3 de cada una).
const CARTAS = {
  poring:   { nombre: 'Carta Poring',   mods: { luk: 2, vidaMax: 10 },      desc: '+2 SUE, +10 vida' },
  fabre:    { nombre: 'Carta Fabre',    mods: { vit: 1, vidaMax: 25 },      desc: '+1 VIT, +25 vida' },
  lunatic:  { nombre: 'Carta Lunatic',  mods: { crit: 0.04 },               desc: '+4% de crítico' },
  andre:    { nombre: 'Carta Andre',    mods: { danoFis: 0.12 },            desc: '+12% daño físico' },
  hydra:    { nombre: 'Carta Hydra',    mods: { dano: 0.08 },               desc: '+8% todo el daño' },
  chonchon: { nombre: 'Carta Chonchon', mods: { agi: 1, vel: 0.06 },        desc: '+1 AGI, +6% movimiento' },
  pupa:     { nombre: 'Carta Pupa',     mods: { vidaMax: 50 },              desc: '+50 vida máxima' },
  whisper:  { nombre: 'Carta Whisper',  mods: { esquiva: 0.06 },            desc: '+6% de esquivar golpes' },
  drops:    { nombre: 'Carta Drops',    mods: { dex: 2 },                   desc: '+2 DES' },
  rocker:   { nombre: 'Carta Rocker',   mods: { dex: 1, danoFis: 0.05 },    desc: '+1 DES, +5% daño físico' },
  zerom:    { nombre: 'Carta Zerom',    mods: { dex: 3 },                   desc: '+3 DES' },
  mantis:   { nombre: 'Carta Mantis',   mods: { str: 3 },                   desc: '+3 FUE' },
  marc:     { nombre: 'Carta Marc',     mods: { iman: 0.3 },                desc: '+30% radio para recoger' },
  smokie:   { nombre: 'Carta Smokie',   mods: { area: 0.1 },                desc: '+10% área de habilidades' },
};
const MAX_CARTA = 3;

// Monstruos. forma: dibujo de relleno hasta tener los sprites reales.
const MONSTRUOS = {
  poring:    { nombre: 'Poring',     vida: 18,  vel: 42, dano: 4,  exp: 1, tam: 14, color: '#ff9cc2', forma: 'gota' },
  lunatic:   { nombre: 'Lunatic',    vida: 22,  vel: 62, dano: 5,  exp: 1, tam: 13, color: '#f4f4f4', forma: 'conejo' },
  fabre:     { nombre: 'Fabre',      vida: 30,  vel: 34, dano: 5,  exp: 2, tam: 13, color: '#9ccc4a', forma: 'gusano' },
  drops:     { nombre: 'Drops',      vida: 40,  vel: 45, dano: 7,  exp: 2, tam: 14, color: '#ffa94a', forma: 'gota' },
  chonchon:  { nombre: 'Chonchon',   vida: 30,  vel: 85, dano: 6,  exp: 2, tam: 11, color: '#3a3a3a', forma: 'insecto' },
  pupa:      { nombre: 'Pupa',       vida: 110, vel: 18, dano: 6,  exp: 4, tam: 15, color: '#c9b27a', forma: 'gusano' },
  rocker:    { nombre: 'Rocker',     vida: 75,  vel: 58, dano: 9,  exp: 3, tam: 15, color: '#8fae3a', forma: 'insecto' },
  poporing:  { nombre: 'Poporing',   vida: 95,  vel: 48, dano: 10, exp: 4, tam: 15, color: '#7bd36b', forma: 'gota' },
  savage:    { nombre: 'Savage Babe', vida: 120, vel: 72, dano: 11, exp: 5, tam: 15, color: '#9a6a44', forma: 'bestia' },
  wolf:      { nombre: 'Lobo',       vida: 170, vel: 88, dano: 14, exp: 6, tam: 17, color: '#8d8d9a', forma: 'bestia' },
  // Jefes
  angeling:  { nombre: 'Angeling',   vida: 1800,  vel: 50, dano: 18, exp: 60,  tam: 30, color: '#ffd6e8', forma: 'gota', alas: '#ffffff', jefe: true },
  deviling:  { nombre: 'Deviling',   vida: 4500,  vel: 58, dano: 26, exp: 120, tam: 32, color: '#5a4a6a', forma: 'gota', alas: '#2a1a2a', jefe: true },
  baphomet:  { nombre: 'Baphomet',   vida: 14000, vel: 62, dano: 40, exp: 400, tam: 44, color: '#3b2a24', forma: 'demonio', jefe: true, mvp: true },
};

// Oleadas por tiempo (segundos): qué monstruos salen en cada tramo.
const OLEADAS = [
  { desde: 0,   ids: ['poring', 'lunatic'] },
  { desde: 60,  ids: ['poring', 'lunatic', 'fabre'] },
  { desde: 150, ids: ['fabre', 'drops', 'chonchon'] },
  { desde: 270, ids: ['drops', 'chonchon', 'pupa', 'rocker'] },
  { desde: 420, ids: ['rocker', 'poporing', 'pupa'] },
  { desde: 540, ids: ['poporing', 'savage', 'rocker'] },
  { desde: 660, ids: ['savage', 'wolf', 'poporing'] },
];
const JEFES = [ { t: 240, id: 'angeling' }, { t: 480, id: 'deviling' }, { t: 720, id: 'baphomet' } ];
const DURACION = 900;   // sobrevivir 15 minutos = victoria
