/* ============================================================
   CENSO 1991 · CASA 3 · A MATINTA PERERA (Pará, beira de rio, julho de 1991) — versão sombria
   (colado depois das ferramentas e personagens do censo1.js)
   ============================================================ */
const RAI_TALK = [[12.0, 14.0], [14.6, 19.8], [48.3, 50.8]];
const VEL_TALK = [[43.2, 46.8], [53.0, 56.5]];
const ZE_TALK = [[0.4, 1.4], [47.0, 48.1]];
const VAL_TALK = [[37.2, 39.8]];
const VOLTAS = [20.6, 22.9, 25.1, 27.4, 30.2, 33.6, 37.1];
const voltaN = t => VOLTAS.filter(v => t >= v).length;
const RAIMUNDA = { skin: '#8e5e40', skinSh: '#6e4630', hair: '#151010', hairSh: '#0a0707', style: 'bun', shirt: '#3c4a3e', shirtSh: '#2a362c', old: 0 };
const ZEZINHO = { skin: '#9a6a4a', skinSh: '#7a4e34', hair: '#141010', hairSh: '#0a0707', style: 'kid', kid: 1, shirt: '#8a8478', shirtSh: '#6a645a' };
const VELHA = { skin: '#8a6a56', skinSh: '#6a4e3e', hair: '#d8d2c8', hairSh: '#aaa498', style: 'white', shirt: '#2e2a30', shirtSh: '#1e1a20', shawl: '#3a3438', shawlSh: '#2a2428', old: 1 };
function lenco(B, id, glow) {   // lenço de pano amarrado embaixo do queixo (cor de destaque)
  const H = B.t(0, -50);
  const cap = H.map(dn([[-34, 8], [-36, -14], [-30, -34], [-14, -46], [6, -48], [24, -42], [34, -26], [36, -4], [33, 14], [27, -6], [24, -24], [10, -33], [-8, -34], [-22, -26], [-28, -8], [-29, 12]], 5));
  const lap = H.map(dn([[-30, 10], [-18, 30], [-4, 36], [-10, 26], [-22, 14]], 4));            // a aba que desce do lado do rosto até o nó
  const lap2 = H.map(dn([[30, 10], [18, 30], [4, 36], [10, 26], [22, 14]], 4));
  const knot = H.map(circ(0, 38, 7, 5, 8));
  const tail1 = H.map(dn([[-2, 40], [-12, 58], [-6, 60], [2, 44]], 4)), tail2 = H.map(dn([[2, 40], [14, 56], [8, 59], [-1, 44]], 4));
  if (glow) {   // a cor por cima do cinza, com as dobras mais escuras
    c.save();
    [[cap, 'rgba(168,26,36,.9)'], [lap, 'rgba(150,22,32,.9)'], [lap2, 'rgba(150,22,32,.9)'], [tail1, 'rgba(140,20,30,.9)'], [tail2, 'rgba(140,20,30,.9)'], [knot, 'rgba(120,16,26,.95)']].forEach(([P, col]) => { c.fillStyle = col; trace(c, P, true); c.fill(); });
    c.strokeStyle = 'rgba(70,6,12,.75)'; c.lineWidth = 1.4 * ZK;   // dobras do pano
    [[[8, -44], [18, -38], [26, -30]], [[-20, -42], [-28, -32]], [[30, -24], [33, -8], [32, 8]], [[-31, -20], [-33, -4], [-31, 10]], [[-6, -46], [4, -44]]].forEach(L => { trace(c, H.map(L), false); c.stroke(); });
    c.fillStyle = 'rgba(240,210,170,.55)';   // estampa miúda de bolinhas
    for (let i = 0; i < 26; i++) { const x = -28 + h2(i, 91) * 58, y = -44 + h2(i, 92) * 44; if (Math.hypot(x / 34, (y + 14) / 32) > 1 || (Math.abs(x) < 25 && y > -32)) continue; const p = H.p(x, y); c.beginPath(); c.arc(p[0], p[1], 1.1, 0, 7); c.fill(); }
    c.restore();
  } else {
    cel(cap, '#8e1a26', '#5e1018', id, { sh: 4 }); cel(lap, '#7e1622', null, id + 1, { lw: 1.4 }); cel(lap2, '#7e1622', null, id + 2, { lw: 1.4 });
    cel(tail1, '#741420', null, id + 3, { lw: 1.2 }); cel(tail2, '#741420', null, id + 4, { lw: 1.2 }); cel(knot, '#64101a', null, id + 5, { lw: 1.4 });
    stroke(H.map([[-26, -24], [-14, -30], [0, -31], [14, -30], [24, -24]]), 2.6, id + 6, 'rgba(216,210,200,.9)');   // a franja de cabelo branco aparecendo
  }
}
function pena(x, y, s, a, id) {   // pena preta
  c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s);
  cel(dn([[0, -14], [5, -6], [4, 8], [0, 14], [-4, 8], [-5, -6]], 4), '#141214', null, id, { lw: 1, j: .2 });
  stroke([[0, -14], [0, 16]], .8, id + 1, 'rgba(90,86,90,.8)', .1);
  c.restore();
}
function passaro(B, d, id, open = 0) {   // o pássaro preto (asas fechadas ou abertas)
  const t = d / FPS, bob = Math.sin(t * 2.1) * 2;
  if (open > 0) {
    [-1, 1].forEach((sd, i) => cel(B.map(dn([[0, -10], [sd * 70 * open, -40], [sd * 120 * open, -20], [sd * 90 * open, 4], [sd * 40, 6]], 6)), '#0e0c0e', null, id + i, { lw: 1.2 }));
  }
  cel(B.map(dn([[-22, 0 + bob], [-18, -36 + bob], [0, -48 + bob], [18, -36 + bob], [22, 0 + bob], [10, 30], [-10, 30]], 6)), '#121012', '#080608', id + 3, { sh: 3, lw: 1.4 });
  cel(B.map(circ(0, -58 + bob, 16, 15, 12)), '#141214', null, id + 4, { lw: 1.4 });
  cel(B.map([[-4, -52 + bob], [4, -52 + bob], [0, -40 + bob]]), '#4a4038', null, id + 5, { lw: 1 });   // bico
  for (let i = 0; i < 4; i++) stroke(B.map([[-8 + i * 5, 30], [-12 + i * 7, 46]]), 2, id + 6 + i, '#0a080a');   // cauda
  return B.t(0, -60 + bob);
}
function olhosAmarelos(H, k = 1) {
  c.save(); c.globalCompositeOperation = 'lighter';
  [[-6, 0], [6, 0]].forEach(([x, y]) => { const p = H.p(x, y); glow(p[0], p[1], 10 * k, 'rgba(255,210,60,.6)'); c.fillStyle = 'rgba(255,230,120,.95)'; c.beginPath(); c.arc(p[0], p[1], 2.2 * k, 0, 7); c.fill(); });
  c.restore();
}
function rede(B, cor, id) {   // rede de dormir, de lado
  cel(B.map(dn([[-150, -20], [-80, 30], [0, 46], [80, 30], [150, -20], [80, 6], [0, 18], [-80, 6]], 10)), cor, '#3a2a20', id, { sh: 4 });
  stroke(B.map([[-150, -20], [-200, -70]]), 2, id + 1, '#2a2018'); stroke(B.map([[150, -20], [200, -70]]), 2, id + 2, '#2a2018');
}

/* ---------- cenários da casa 3 ---------- */
// 1) a palafita em cima do rio preto, na chuva fina
function drawPalafita(d, f, o, pass) {
  const t = d / FPS;
  if (pass === 'base') {
    rect(-80, -80, 700, 300, '#8a949a');
    for (let i = 0; i < 7; i++) { const x = -40 + i * 100, s = .8 + h2(i, 3) * .5; stroke([[x, 220], [x + 6, 80 * s]], 3, 3600 + i, '#2a3428'); for (let k = 0; k < 6; k++) stroke([[x + 6, 80 * s], [x + 6 + Math.cos(k) * 40, 80 * s + Math.sin(k) * 24 + 10]], 2, 3610 + i * 6 + k, '#2e3a2c'); }   // açaizeiros
    rect(-80, 210, 700, 270, '#161a1c');                                                          // o rio parado
    for (let i = 0; i < 12; i++) stroke([[-80, 240 + i * 18], [620, 238 + i * 18]], .8, 3700 + i, 'rgba(120,130,140,.18)', 1.4);
    // a palafita
    for (let i = 0; i < 6; i++) cel(dn([[150 + i * 52, 190], [158 + i * 52, 190], [158 + i * 52, 330], [150 + i * 52, 330]], 8), '#3a2c22', null, 3710 + i, { lw: 1.4 });
    cel(dn([[120, 60], [460, 60], [460, 196], [120, 196]], 12), '#5a4636', '#46362a', 3720, { sh: 5 });
    for (let i = 0; i < 14; i++) stroke([[124 + i * 24, 62], [124 + i * 24, 194]], 1, 3721 + i, 'rgba(30,20,14,.5)', .3);
    cel(dn([[100, 64], [290, -10], [480, 64]], 12), '#4a4a44', '#363630', 3740, { sh: 4 });       // telhado de zinco
    cel(dn([[250, 110], [310, 110], [310, 196], [250, 196]], 8), '#120e0c', null, 3741, { lw: 2 });  // porta
    cel(dn([[160, 100], [210, 100], [210, 140], [160, 140]], 6), '#0e0c0e', null, 3742, { lw: 1.6 });
    cel(dn([[100, 196], [480, 196], [480, 206], [100, 206]], 8), '#3a2c22', null, 3743, { lw: 1.4 });   // assoalho
    // a canoa amarrada
    cel(dn([[380, 300], [560, 296], [540, 316], [400, 318]], 8), '#2a2018', null, 3744, { lw: 1.6 }); stroke([[400, 304], [330, 270]], 1.2, 3745, '#1a140e');
    // reflexo da casa no rio
    c.save(); c.globalAlpha = .18; c.translate(0, 410); c.scale(1, -.5); cel(dn([[120, 60], [460, 60], [460, 196], [120, 196]], 12), '#5a4636', null, 3746, { lw: 0 }); c.restore();
  } else if (pass === 'light') {
    litW(300, -80, 600, 'rgba(220,226,232,.18)');
  } else { chuva(f, .8); c.save(); c.globalAlpha = .25; for (let i = 0; i < 4; i++) { const y = 200 + i * 14; const g2 = c.createLinearGradient(0, y - 20, 0, y + 20); g2.addColorStop(0, 'rgba(210,215,220,0)'); g2.addColorStop(.5, 'rgba(210,215,220,.6)'); g2.addColorStop(1, 'rgba(210,215,220,0)'); c.fillStyle = g2; c.fillRect(-80 + Math.sin(t * .3 + i) * 30, y - 20, 760, 40); } c.restore(); }   // neblina
}

// 2) a porta: Raimunda e o Zé; no fundo escuro, por meio segundo, a velha de lenço sentada (o detalhe escondido)
function drawPortaRio(d, f, o, pass) {
  const t = d / FPS;
  if (pass === 'base') {
    rect(-80, -80, 700, 560, '#5a4636');
    for (let i = 0; i < 22; i++) stroke([[-80 + i * 34, -80], [-80 + i * 34, 480]], 1, 3800 + i, 'rgba(30,20,14,.45)', .3);
    cel(dn([[150, 20], [400, 20], [400, 470], [150, 470]], 12), '#0e0b0a', null, 3820, { lw: 2.6 });   // o vão escuro
    if (o.hidden && t >= 10.6 && t < 11.25) {   // ela, sentada lá no fundo
      const V = new M().t(352, 210).s(.42); c.save(); c.globalAlpha = .38; bust(V, Object.assign({}, VELHA, { d, eye: 1, look: -.4 }), 3830); lenco(V, 3880); c.restore();
    }
    bust(new M().t(250, 290).s(1.15), Object.assign({}, RAIMUNDA, { d, talk: talkingIn(d, RAI_TALK), look: .5, lookY: .1 }), 3900);
    bust(new M().t(345, 340).s(.78), Object.assign({}, ZEZINHO, { d, look: -1, lookY: -.2 }), 3950);
  } else if (pass === 'light') {
    litW(200, -40, 520, 'rgba(220,226,232,.2)');
  } else if (o.hidden && t >= 10.6 && t < 11.25) { const V = new M().t(352, 210).s(.42); c.save(); c.globalAlpha = .35; lenco(V, 3880, 1); c.restore(); }
}

// 3) dentro da casa: Raimunda pendurando a rede / falando
function drawRedeDia(d, f, o, pass) {
  const t = d / FPS;
  if (pass === 'base') {
    rect(-80, -80, 700, 560, '#4e3e30');
    for (let i = 0; i < 22; i++) stroke([[-80 + i * 34, -80], [-80 + i * 34, 480]], 1, 4000 + i, 'rgba(30,20,14,.4)', .3);
    cel(dn([[430, 60], [520, 60], [520, 170], [430, 170]], 8), '#9aa4aa', null, 4020, { lw: 2.4 });   // janela com chuva
    rede(new M().t(270, 300).s(1.1), '#7a3a2c', 4030);
    bust(new M().t(180, 270).s(1.2), Object.assign({}, RAIMUNDA, { d, talk: talkingIn(d, RAI_TALK), look: -.6, lookY: .4 }), 4050);
  } else if (pass === 'light') {
    litW(470, 110, 420, 'rgba(210,220,230,.28)');
  } else { c.save(); c.beginPath(); c.rect(430, 60, 90, 110); c.clip(); chuva(f, .9, 420, 40, 120, 140); c.restore(); }
}

// 4) a noite na rede: lamparina, a sombra do pássaro rodando na parede, penas caindo das frestas
function drawRedeNoite(d, f, o, pass) {
  const t = d / FPS, n = voltaN(t);
  if (pass === 'base') {
    rect(-80, -80, 700, 560, '#1c1814');
    for (let i = 0; i < 22; i++) stroke([[-80 + i * 34, -80], [-80 + i * 34, 480]], 1, 4100 + i, 'rgba(0,0,0,.5)', .3);
    // a sombra do pássaro passando na parede (cada volta, mais baixa)
    const last = VOLTAS[Math.max(0, n - 1)], ph = n ? s43c((t - last) / 1.8) : 0;
    if (n && ph < 1) { const y = lerp(40, 260, (n - 1) / 6), x = lerp(-120, 680, ph); c.save(); c.globalAlpha = .55; passaro(new M().t(x, y).s(1.4), d, 4130, 1); c.restore(); }
    if (o.raimunda) { bust(new M().t(300, 300).s(1.15), Object.assign({}, RAIMUNDA, { d, eye: 1.15, look: .3, lookY: -.6, talk: Math.sin(d * .6) > .2 }), 4150); rede(new M().t(300, 330).s(1.1), '#5a3226', 4140); }
    else { rede(new M().t(270, 310).s(1.15), '#7a3a2c', 4160); valdirDeitado(new M().t(200, 300).s(.5), d, { eye: 1.3, sweat: 1 }); }
    // penas caindo
    if (o.penas) for (let i = 0; i < 8; i++) { const k = ((t * .25 + h2(i, 7)) % 1); pena(40 + h2(i, 2) * 460, -60 + k * 520, 1.2, Math.sin(t * 2 + i) * .8, 4170 + i * 2); }
    vela(new M().t(470, 360).s(.7), 4190);
  } else if (pass === 'light') {
    litW(470, 330, 330, 'rgba(255,180,100,.5)');
  } else { chama(new M().t(470, 360).s(.7), f, 1.2); }
}
const s43c = x => Math.max(0, Math.min(1, x));

// 5) a janela: o pássaro pousado, olhos amarelos
function drawJanela(d, f, o, pass) {
  if (pass === 'base') {
    rect(-80, -80, 700, 560, '#141210');
    cel(dn([[120, 40], [420, 40], [420, 360], [120, 360]], 12), '#1a2230', null, 4200, { lw: 3 });      // a janela aberta pra noite
    cel(dn([[100, 350], [440, 350], [440, 376], [100, 376]], 10), '#3a2c22', null, 4201, { lw: 2 });
    o._h = passaro(new M().t(270, 350).s(2.2), d, 4210, 0);
  } else if (pass === 'light') {
    litW(270, 120, 320, 'rgba(140,165,220,.25)');
  } else if (o._h) olhosAmarelos(o._h, 1.6);
}

// 6) o Valdir gritando pro escuro (rosto na luz da lamparina)
function drawGrito(d, f, o, pass) {
  if (pass === 'base') {
    rect(-80, -80, 700, 560, '#0c0a0a');
    bust(new M().t(270, 300).s(2.0), Object.assign({}, VALDIR, { d, eye: 1.3, brow: 3, talk: talkingIn(d, VAL_TALK), look: .6, lookY: -.3 }), 4300);
  } else if (pass === 'light') litW(420, 380, 360, 'rgba(255,180,100,.6)');
}

// 7) entre as tábuas, embaixo da rede: o assobio parou ali
function drawFresta(d, f, o, pass) {
  const t = d / FPS;
  if (pass === 'base') {
    rect(-80, -80, 700, 560, '#2a2018');
    for (let i = 0; i < 9; i++) cel(dn([[-80 + i * 90, -80], [-12 + i * 90, -80], [-12 + i * 90, 480], [-80 + i * 90, 480]], 14), '#4a3828', '#36281c', 4400 + i, { sh: 3 });   // tábuas
    rect(225, -80, 16, 560, '#020202');                                                            // a fresta
    pena(233, 180 + Math.sin(t) * 4, 1.6, .3, 4420);
  } else if (pass === 'light') litW(470, 0, 400, 'rgba(255,180,100,.35)');
  else if (t > 41.2) { const blink = (t % 2.4) > 2.25; if (!blink) { c.save(); c.globalCompositeOperation = 'lighter'; glow(233, 300, 14, 'rgba(255,210,60,.7)'); c.fillStyle = 'rgba(255,235,140,.95)'; c.beginPath(); c.arc(233, 300, 2.6, 0, 7); c.fill(); c.restore(); } }   // um olho amarelo lá embaixo
}

// 8) a manhã: a velha molhada na porta (lenço vermelho, pena no xale), o Zé, a Raimunda com a xícara
function drawManha(d, f, o, pass) {
  const t = d / FPS;
  const V = new M().t(o.cafe ? 200 : 270, o.cafe ? 270 : 280).s(o.cafe ? 1.05 : 1.25);
  if (pass === 'base') {
    rect(-80, -80, 700, 560, o.cafe ? '#4e3e30' : '#b8bcbe');
    if (!o.cafe) { cel(dn([[100, -40], [440, -40], [440, 480], [100, 480]], 12), '#5a4636', null, 4500, { lw: 3 }); rect(130, -20, 280, 500, '#c8ccce'); }   // batente; a neblina lá fora
    bust(V, Object.assign({}, VELHA, { d, talk: talkingIn(d, VEL_TALK), look: o.cafe ? .7 : 0, lookY: o.cafe ? .5 : 0, eye: 1 }), 4510); lenco(V, 4560);
    pena(V.p(30, 40)[0], V.p(30, 40)[1], 1.2, .8, 4570);
    for (let i = 0; i < 6; i++) { const p = V.p(-40 + i * 16, 60 + (i % 2) * 8); c.fillStyle = 'rgba(160,190,220,.6)'; c.fillRect(p[0], p[1], 1.6, 6); }   // pingando
    if (o.cafe) { cel(dn([[330, 300], [380, 300], [374, 340], [336, 340]], 6), '#e8e2d4', '#c8c0aa', 4580, { sh: 2 }); cel(circ(355, 300, 26, 7, 10), '#3a2416', null, 4581, { lw: 1.2 });   // a xícara
      cel(dn([[400, 250], [500, 240], [510, 380], [410, 390]], 8), '#8a6a44', '#6a5032', 4582, { sh: 3 }); rect(412, 262, 86, 112, '#efe9d8'); }   // a prancheta dele
    if (o.ze) { const Z = new M().t(430, 380).s(.9); bust(Z, Object.assign({}, ZEZINHO, { d, talk: talkingIn(d, ZE_TALK), eye: 1.2, look: -1 }), 4600); }
  } else if (pass === 'light') {
    litW(o.cafe ? 300 : 270, o.cafe ? 120 : -20, 520, 'rgba(225,228,232,.28)');
  } else { c.save(); lenco(V, 4560, 1); c.restore(); if (o.flash) { /* o soco de zoom vem da câmera */ } }
}
// 9) a xícara tremendo na mão da Raimunda
function drawXicara(d, f, o, pass) {
  const t = d / FPS, tr = Math.sin(d * 2.3) * 2 + Math.sin(d * 3.7) * 1.4;
  if (pass === 'base') {
    rect(-80, -80, 700, 560, '#4e3e30');
    bust(new M().t(270, 330).s(1.7), Object.assign({}, RAIMUNDA, { d, talk: talkingIn(d, RAI_TALK), eye: 1.25, brow: 2, look: .1 }), 4700);
    c.save(); c.translate(250 + tr, 420); cel(dn([[-30, -30], [30, -30], [24, 20], [-24, 20]], 6), '#e8e2d4', '#c8c0aa', 4750, { sh: 2 }); cel(circ(0, -30, 30, 8, 10), '#3a2416', null, 4751, { lw: 1.2 }); c.restore();
  } else if (pass === 'light') litW(300, 100, 460, 'rgba(225,228,232,.3)');
}

const ENVS = { ficha: drawFicha, mapa: drawMapa, palafita: drawPalafita, portaRio: drawPortaRio, redeDia: drawRedeDia, redeNoite: drawRedeNoite, janela: drawJanela, grito: drawGrito, fresta: drawFresta, manha: drawManha, xicara: drawXicara };
const S = (a, b, env, cam, o = {}) => ({ a: sec(a), b: sec(b), env, cam, o });
const D1 = 'JUL 09 1991', D2 = 'JUL 10 1991';
const SHOTS = [
  S(0, 1.0, 'manha', [1.0, 290, 230, 1.1, 290, 225], { day: 1, ze: 1, flash: 1, hook: 1, clock: 6 * 60 + 2, date: D2 }),
  S(1.0, 2.0, 'manha', [1.55, 280, 200, 1.75, 280, 195], { day: 1, ze: 1, flash: 1, hook: 1, clock: 6 * 60 + 2, date: D2 }),
  S(2.0, 2.7, 'manha', [1.0, 270, 205, 1.0, 270, 205], { card6: 1, noosd: 1 }),
  S(2.7, 6.0, 'palafita', [1.0, 270, 200, 1.12, 290, 195], { day: 1, sat: .3, clock: 16 * 60 + 8, date: D1 }),
  S(6.0, 9.0, 'palafita', [1.7, 420, 290, 1.95, 400, 280], { day: 1, sat: .3, clock: 16 * 60 + 9, date: D1 }),
  S(9.0, 12.0, 'portaRio', [1.0, 280, 230, 1.12, 290, 222], { day: 1, hidden: 1, clock: 16 * 60 + 11, date: D1 }),
  S(12.0, 14.6, 'ficha', [1.3, 270, 170, 1.45, 270, 175], { day: 1, t0: 12.0, dur: 1.4, clock: 16 * 60 + 12, date: D1 }),
  S(14.6, 17.2, 'redeDia', [1.0, 250, 230, 1.15, 230, 220], { day: 1, sat: .4, clock: 18 * 60 + 40, date: D1 }),
  S(17.2, 20.0, 'redeDia', [1.9, 190, 210, 2.2, 185, 205], { day: 1, sat: .4, clock: 18 * 60 + 41, date: D1 }),
  S(20.0, 24.0, 'redeNoite', [1.0, 270, 210, 1.15, 250, 230], { volta: 1, clock: 0 * 60 + 2, date: D2 }),
  S(24.0, 27.0, 'redeNoite', [1.2, 300, 150, 1.4, 320, 160], { volta: 1, penas: 1, clock: 0 * 60 + 5, date: D2 }),
  S(27.0, 31.0, 'redeNoite', [1.8, 330, 230, 2.2, 330, 230], { volta: 1, raimunda: 1, clock: 0 * 60 + 8, date: D2 }),
  S(31.0, 37.0, 'janela', [1.0, 270, 220, 1.5, 270, 270], { volta: 1, keyword: 1, clock: 0 * 60 + 11, date: D2 }),
  S(37.0, 40.0, 'grito', [1.3, 270, 210, 1.7, 270, 200], { volta: 1, clock: 0 * 60 + 14, date: D2 }),
  S(40.0, 43.0, 'fresta', [1.0, 233, 220, 1.6, 233, 280], { clock: 0 * 60 + 15, date: D2 }),
  S(43.0, 47.0, 'manha', [1.0, 270, 220, 1.25, 270, 200], { day: 1, clock: 6 * 60 + 1, date: D2 }),
  S(47.0, 48.2, 'manha', [1.55, 280, 200, 1.75, 280, 195], { day: 1, ze: 1, clock: 6 * 60 + 2, date: D2 }),
  S(48.2, 51.0, 'xicara', [1.2, 270, 260, 1.5, 260, 300], { day: 1, sat: .35, clock: 6 * 60 + 2, date: D2 }),
  S(51.0, 57.0, 'manha', [1.0, 300, 240, 1.4, 260, 220], { day: 1, cafe: 1, sat: .35, clock: 6 * 60 + 4, date: D2 }),
  S(57.0, 66.0, 'ficha', [1.3, 270, 200, 1.85, 285, 250], { day: 1, sempre: 1, t0: 58.0, clock: 6 * 60 + 6, date: D2 }),
  S(66.0, 70.0, 'mapa', [1.0, 270, 205, 1.05, 260, 200], { day: 1, sat: .1, noosd: 1, teaser: 1 }),
];
const shotAt = t => SHOTS.find(s => t >= s.a && t < s.b) || SHOTS[SHOTS.length - 1];
const TAPE_ON = t => false;
