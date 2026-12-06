/* ============================================================
   CENSO 1991 · CASA 4 · O SÉTIMO FILHO (Mato Grosso, sítio no cerrado, agosto de 1991)
   (colado depois das ferramentas e personagens do censo1.js)
   quinta, 15 de agosto de 1991: o Tonico faz treze anos; a noite é de quinta pra sexta
   ============================================================ */
const CIDA_TALK = [[0.2, 2.6], [13.9, 17.2], [36.3, 44.8], [124.1, 127.8]];
const DOR_TALK = [[65.3, 68.8], [70.5, 74.4]];
const NILO_TALK = [[92.7, 95.8], [115.7, 118.4]];
const TON_TALK = [[33.7, 35.9], [102.1, 104.8], [145.1, 148.3]];
const VAL_TALK = [[11.3, 13.6], [69.0, 70.3], [118.7, 120.4]];
const PRATOS = [26.5, 26.85, 27.2, 27.55, 27.9, 28.25, 28.6, 28.95, 29.5];   // os nove pratos indo pra mesa (o nono, sozinho, na ponta)
const pratoN = t => PRATOS.filter(v => t >= v).length;
const BATIDAS = [99.6, 100.1, 100.6];
const TIROS = [93.0, 94.5];
const SITIOS = [56.5, 56.9, 57.3, 57.7, 58.1, 58.5, 58.9];
const CADEADO = 75.6;

const CIDA = { skin: '#9c6a4c', skinSh: '#7a4e36', hair: '#1e1612', hairSh: '#0e0a08', style: 'bun', shirt: '#6a7a5a', shirtSh: '#4e5a42', apron: '#e2d8c4' };
const TIAO = { skin: '#8e5e40', skinSh: '#6e4630', hair: '#1a1410', hairSh: '#0c0a08', style: 'cap', shirt: '#7a6a5a', shirtSh: '#5a4e42', mustache: 1 };
const DORINHA = { skin: '#a87456', skinSh: '#86583e', hair: '#1a1210', hairSh: '#0c0808', style: 'bun', shirt: '#a8506a', shirtSh: '#84384e' };
const MENINAS = [
  { skin: '#a87456', skinSh: '#86583e', hair: '#1a1210', hairSh: '#0c0808', style: 'bun', shirt: '#6a8aa8', shirtSh: '#4e6a86' },
  { skin: '#9c6a4c', skinSh: '#7a4e36', hair: '#241812', hairSh: '#120c08', style: 'bun', shirt: '#c8a050', shirtSh: '#a07e38' },
  { skin: '#a87456', skinSh: '#86583e', hair: '#1a1210', hairSh: '#0c0808', style: 'bun', kid: 1, shirt: '#7a9a6a', shirtSh: '#5a7a4e' },
  { skin: '#9c6a4c', skinSh: '#7a4e36', hair: '#241812', hairSh: '#120c08', style: 'bun', kid: 1, shirt: '#c87a6a', shirtSh: '#a05a4c' },
  { skin: '#a87456', skinSh: '#86583e', hair: '#1a1210', hairSh: '#0c0808', style: 'bun', kid: 1, shirt: '#9a7aa8', shirtSh: '#7a5a88' },
];
const TONICO = { skin: '#9a6a4a', skinSh: '#7a4e34', hair: '#141010', hairSh: '#0a0707', style: 'kid', kid: 1, shirt: '#b8402a', shirtSh: '#8a2e1e' };
const TONICO_PO = Object.assign({}, TONICO, { skin: '#a8704e', skinSh: '#86503a', shirt: '#8a4a32', shirtSh: '#6a3624' });   // coberto de terra vermelha
const NILO = { skin: '#c49270', skinSh: '#9c6e52', hair: '#2a201a', hairSh: '#16110d', style: 'cap', shirt: '#5a6a4a', shirtSh: '#424e36', mustache: 1, old: 1 };
const COMADRE = { skin: '#c49270', skinSh: '#9c6e52', hair: '#3a2a20', hairSh: '#241912', style: 'bun', shirt: '#d8d0c0', shirtSh: '#b0a898' };
const COLETE = { vest: '#b9a37a', vestSh: '#96825c' };

/* ---------- objetos ---------- */
function lampiao(B, id) {   // lampião de querosene; a chama fica em (0,-58), como a da vela
  cel(B.map(dn([[-16, 0], [16, 0], [12, -14], [-12, -14]], 4)), '#6a5a3a', '#4a3e26', id, { sh: 2, lw: 1.6 });
  cel(B.map(dn([[-11, -14], [11, -14], [9, -44], [-9, -44]], 4)), '#8a8a7a', null, id + 1, { lw: 1.4 });
  cel(B.map(dn([[-7, -44], [7, -44], [5, -76], [-5, -76]], 4)), 'rgba(210,210,190,.5)', null, id + 2, { lw: 1.2 });
  stroke(B.map([[-14, -40], [-20, -60], [-14, -82], [0, -88], [14, -82], [20, -60], [14, -40]]), 1.4, id + 3);   // alça
}
function prato(x, y, s, id, cheio = 1) {
  cel(circ(x, y, 26 * s, 8 * s, 12), '#eee8dc', '#c6bfaf', id, { sh: 2, lw: 1.4 });
  if (cheio) { cel(circ(x, y - 1, 15 * s, 4.5 * s, 10), '#e8dcc0', null, id + 1, { lw: .6, j: .2 }); for (let i = 0; i < 3; i++) cel(circ(x - 8 * s + i * 8 * s, y - 2, 3.2 * s, 2.2 * s, 6), '#e0a830', null, id + 2 + i, { lw: .5, j: .1 }); }   // arroz com pequi
}
function cachorro(x, y, s, id, tr = 0) {   // vira-lata caramelo deitado, encolhido
  const B = new M().t(x + tr, y).s(s);
  cel(B.map(circ(4, 0, 46, 24, 14)), '#a87440', '#845830', id, { sh: 3, lw: 1.6 });
  cel(B.map(dn([[-40, 14], [-66, 18], [-66, 24], [-36, 24]], 4)), '#a87440', '#845830', id + 5, { lw: 1.4 });     // patas da frente
  cel(B.map(circ(-44, -12, 22, 18, 12)), '#b07c46', '#8a5c34', id + 1, { sh: 2, lw: 1.6 });
  cel(B.map(dn([[-60, -10], [-80, -4], [-80, 4], [-58, 4]], 3)), '#b07c46', '#8a5c34', id + 3, { lw: 1.4 });      // focinho
  cel(B.map(circ(-81, -1, 4, 3.4, 8)), '#1a1210', null, id + 6, { lw: .8 });                                     // nariz
  cel(B.map(dn([[-38, -26], [-26, -20], [-30, 0], [-40, -6]], 3)), '#6e4a28', null, id + 2, { lw: 1.2 });       // orelha caída, colada
  stroke(B.map([[44, 10], [30, 22], [6, 24]]), 6, id + 4, '#845830');                                           // rabo entre as pernas
  return B;
}
function burroDeitado(x, y, s, id) {
  const B = new M().t(x, y).s(s);
  cel(B.map(circ(0, 0, 70, 24, 16)), '#a89e94', '#7e766e', id, { sh: 4 });
  cel(B.map(dn([[-60, -8], [-90, -40], [-100, -36], [-74, 0]], 5)), '#a89e94', '#7e766e', id + 1, { sh: 2 });   // pescoço
  cel(B.map(circ(-104, -40, 18, 11, 10, -.4)), '#a89e94', '#7e766e', id + 2, { sh: 2 });
  [[-98, -54], [-90, -56]].forEach(([ex, ey], i) => cel(B.map(dn([[ex, ey + 4], [ex - 3, ey - 26], [ex + 4, ey + 2]], 3)), '#8a8078', null, id + 3 + i, { lw: 1 }));   // orelhas compridas
}
function arvoreCerrado(x, y, s, id, col = '#2a2418') {   // galho torto, poucas folhas
  const B = new M().t(x, y).s(s);
  stroke(B.map([[0, 0], [6, -30], [-4, -60], [10, -90]]), 6, id, col, .6);
  stroke(B.map([[-4, -60], [-30, -80], [-40, -100]]), 3.6, id + 1, col, .6);
  stroke(B.map([[6, -78], [34, -96], [40, -112]]), 3.2, id + 2, col, .6);
  [[-40, -104], [10, -96], [40, -116], [-18, -92]].forEach(([fx, fy], i) => cel(B.map(circ(fx, fy, 18, 10, 9)), col, null, id + 3 + i, { lw: .6 }));
}
function fumaca(t, y0 = 40, k = 1, col = '170,150,130') {   // fumaça de queimada atravessando o céu
  c.save();
  for (let i = 0; i < 6; i++) { const x = ((h2(i, 4) * 700 + t * (6 + i * 2)) % 860) - 160, y = y0 + h2(i, 5) * 90, r = 90 + h2(i, 6) * 80;
    const g2 = c.createRadialGradient(x, y, 0, x, y, r); g2.addColorStop(0, `rgba(${col},${.35 * k})`); g2.addColorStop(1, `rgba(${col},0)`); c.fillStyle = g2; c.fillRect(x - r, y - r, r * 2, r * 2); }
  c.restore();
}
function tabuas(x0, x1, y0, y1, id, cor = '#4a3828', sh = '#36281c', larg = 64) {
  for (let i = 0; x0 + i * larg < x1; i++) cel(dn([[x0 + i * larg, y0], [x0 + (i + 1) * larg - 6, y0], [x0 + (i + 1) * larg - 6, y1], [x0 + i * larg, y1]], 14), cor, sh, id + i, { sh: 3, lw: 1.4 });
}
function braco(B, p, side, hx, hy, id, o = {}) {   // braço de verdade: sai do ombro, dobra no cotovelo, mão no lugar
  const sc = Math.hypot(B.a, B.b), sh = B.p(side * 60, 26), mx = (sh[0] + hx) / 2 + side * (o.out ?? 14) * sc, my = (sh[1] + hy) / 2 + (o.down ?? 16) * sc;
  cel(limb([sh, [mx, my], [hx, hy]], [19 * sc, 15 * sc, 12 * sc]), p.vest || p.shirt, p.vestSh || p.shirtSh, id, { sh: 3 });
  cel(circ(hx, hy, 8.5 * sc, 7.5 * sc, 10), p.skin, p.skinSh, id + 1, { sh: 2, lw: 1.6 });
}
function risco(B, k = 1) {   // o arranhão do tiro de raspão no ombro: um risco fino, sem gore
  c.save(); c.globalAlpha = .85 * k; stroke(B.map([[34, 12], [50, 6], [58, 4]]), 2.2, 9100, '#b81c24', .2); c.restore();
}
function mancha(B, k = 1) {   // a mancha de sangue no colete
  c.save(); c.globalAlpha = .55 * k; c.fillStyle = '#7a1018';   // mancha irregular, de pano que bebeu sangue
  [[-46, 58, 9, 7], [-40, 64, 7, 6], [-52, 64, 6, 5], [-44, 70, 5, 6], [-38, 55, 4, 3], [-50, 52, 3, 3], [-42, 76, 2.5, 4]].forEach(([x, y, rx, ry]) => { const q = B.p(x, y), sc = Math.hypot(B.a, B.b); c.beginPath(); c.ellipse(q[0], q[1], rx * sc, ry * sc, .4, 0, 7); c.fill(); });
  c.restore();
}
function olhosAmar(H, k = 1, r = 2.2) {
  c.save(); c.globalCompositeOperation = 'lighter';
  [[-11, -6], [11, -6]].forEach(([x, y]) => { const p = H.p(x, y); glow(p[0], p[1], 9 * k, 'rgba(255,200,60,.55)'); c.fillStyle = 'rgba(255,225,120,.9)'; c.beginPath(); c.arc(p[0], p[1], r * k, 0, 7); c.fill(); });
  c.restore();
}

/* ---------- cenários ---------- */
// 1) o paiol por dentro: a porta de tábua, as frestas com luar, o lampião no chão
function drawPaiol(d, f, o, pass) {
  const t = d / FPS;
  let dx = 0;
  BATIDAS.forEach(b => { const a = t - b; if (a >= 0 && a < .3) dx += Math.sin(a * 60) * 3 * (1 - a / .3); });
  if (o.scratch !== undefined) dx += Math.sin(d * 2.7) * 1.2;
  const sx = o.sombra ? lerp(-140, 680, sat((t - o.sombra) / 3.2)) : -999;
  if (pass === 'base') {
    rect(-80, -80, 700, 560, '#1a140e');
    tabuas(-80, 160, -80, 410, 5000); tabuas(380, 640, -80, 410, 5010);
    // as frestas: luar azul passando (some onde a sombra passa por trás)
    for (let i = 0; i < 9; i++) { const x = (i < 4 ? -80 + (i + 1) * 64 - 6 : 380 + (i - 3) * 64 - 6); if (Math.abs(x - sx) < 70) continue; rect(x, -80, 6, 490, o.open ? '#5a6a8a' : '#4a5c80'); }
    // a porta
    if (!o.open) {
      c.save(); c.translate(dx, 0);
      tabuas(160, 380, 30, 404, 5020, '#56402c', '#3e2e20', 55);
      stroke([[166, 90], [372, 90]], 7, 5030, '#3a2a1c'); stroke([[166, 330], [372, 330]], 7, 5031, '#3a2a1c'); stroke([[172, 324], [366, 96]], 6, 5032, '#3a2a1c');   // travessas em Z
      cel(dn([[360, 200], [392, 200], [392, 212], [360, 212]], 4), '#2a2a2a', null, 5033, { lw: 1.4 });   // tranca
      if (o.scratch !== undefined || o.marcas) {   // os arranhões aparecendo, de cima pra baixo, na altura de um homem
        const n = o.marcas ? 1 : sat((t - o.scratch) / 1.4);
        for (let i = 0; i < 4; i++) { stroke([[246 + i * 14, 110], [254 + i * 14, 110 + 130 * n]], 3.2, 5040 + i, '#e8d2a0', .3); stroke([[248 + i * 14, 112], [255 + i * 14, 110 + 130 * n]], 1.2, 5044 + i, 'rgba(60,40,20,.6)', .2); }   // madeira nova aparecendo
      }
      if (o.garras) for (let i = 0; i < 3; i++) { const y = 196 + i * 13, k = sat((d / FPS - .3) / .5); cel(dn([[150, y], [150 + 26 * k, y - 4], [150 + 34 * k, y + 3], [150 + 22 * k, y + 5], [150, y + 6]], 3), '#1a1410', null, 5048 + i, { lw: 1.2, j: .1 }); }   // pontas de garra entrando pela fresta
      c.restore();
      rect(160, 404, 220, 6, o.dedos ? '#3a4a66' : '#0a0806');   // a fresta de baixo da porta
      if (o.dedos && t > o.dedos) for (let i = 0; i < 4; i++) { const x = 250 + i * 10, l = 6 + sat((t - o.dedos) / .8) * 8; cel(limb([[x, 410], [x + 1, 410 - l * .6], [x + 2, 410 - l]], [3.6, 3, 2.4]), '#a8704e', '#86503a', 5050 + i, { lw: 1.2, j: .2 }); }   // dedinhos por baixo da porta
    } else {
      rect(160, 30, 220, 380, '#7a8aa0');                            // lá fora, quase amanhecendo
      rect(160, 300, 220, 110, '#8a5a3a');                           // terra vermelha
      cel(dn([[160, 30], [110, 10], [110, 430], [160, 404]], 10), '#56402c', '#3e2e20', 5060, { sh: 3 });   // a folha aberta
      if (o.nilo) {   // o Nilo na porta: espingarda, chapéu, a lanterna na cara da gente
        const N = new M().t(270, 290).s(1.25);
        bust(N, Object.assign({}, NILO, { d, talk: talkingIn(d, NILO_TALK), look: -.2, lookY: .4, brow: 2 }), 5100);
        stroke([[170, 404], [392, 318]], 7, 5160, '#1a1816'); cel(dn([[160, 400], [204, 384], [212, 404], [168, 420]], 4), '#4a3020', null, 5161, { lw: 1.4 });   // a espingarda: coronha embaixo, cano pro alto
        braco(N, NILO, -1, 214, 390, 5162, { out: -8 }); braco(N, NILO, 1, 318, 348, 5164, { out: 8 });
      } else {
        const T = new M().t(270, 330).s(1.0);
        bust(T, Object.assign({}, TONICO_PO, { d, talk: talkingIn(d, TON_TALK), eye: .9, look: .4, lookY: .5, tilt: -.15 }, o.colete ? COLETE : {}), 5200);
        cel(circ(246, 404, 30, 24, 12), TONICO_PO.skin, TONICO_PO.skinSh, 5250, { sh: 3 }); cel(circ(298, 406, 30, 24, 12), TONICO_PO.skin, TONICO_PO.skinSh, 5251, { sh: 3 });   // os joelhos dobrados
        braco(T, Object.assign({}, TONICO_PO, o.colete ? COLETE : {}), -1, 262, 392, 5252, { out: -4, down: 4 }); braco(T, Object.assign({}, TONICO_PO, o.colete ? COLETE : {}), 1, 282, 394, 5254, { out: 4, down: 4 });   // os braços em volta dos joelhos
        for (let i = 0; i < 40; i++) { const p = T.p(-60 + h2(i, 3) * 120, -90 + h2(i, 4) * 200); c.fillStyle = 'rgba(150,70,40,.35)'; c.fillRect(p[0], p[1], 2, 2); }   // terra
      }
    }
    // chão: sacos de milho, palha e o lampião
    rect(-80, 404, 700, 80, '#3a2c1e');
    [[40, 380], [90, 392], [480, 386]].forEach(([x, y], i) => cel(circ(x, y, 44, 30, 12), '#b8a47a', '#8a7a56', 5300 + i, { sh: 3 }));
    lampiao(new M().t(440, 418).s(.9), 5310);
  } else if (pass === 'light') {
    litW(440, 360, o.open ? 300 : 380, 'rgba(255,180,100,.55)');
    if (!o.open) litW(250, 190, 260, 'rgba(255,200,140,.28)');
    if (o.open) litW(270, 200, 360, 'rgba(170,190,225,.3)');
    if (o.nilo) litW(250, 140, 200, 'rgba(255,250,220,.5)');
    if (o.dedos) litW(270, 410, 160, 'rgba(150,170,220,.35)');
  } else {
    chama(new M().t(440, 418).s(.9), f, 1.1);
    if (o.open && !o.nilo) { const T = new M().t(270, 330).s(1.0); risco(T); if (o.colete) mancha(T, sat((d / FPS - 112.0) / 1.5)); }
    if (o.eye && t > (o.eyeIn || 0) && t < (o.eyeOut || 1e9)) {   // um olho amarelo na fresta da esquerda, na altura de um homem
      const blink = (t % 2.6) > 2.45;
      if (!blink) { c.save(); c.globalCompositeOperation = 'lighter'; glow(157, 150, 16, 'rgba(255,200,60,.7)'); c.fillStyle = 'rgba(255,232,130,.95)'; c.beginPath(); c.ellipse(157, 150, 2.6, 3.4, 0, 0, 7); c.fill(); c.restore(); }
    }
    if (o.nilo) { c.save(); c.globalCompositeOperation = 'lighter'; glow(250, 140, 60, 'rgba(255,250,220,.7)'); c.restore(); }
  }
}

// 2) a estrada de terra vermelha, queimada no horizonte, céu cor de ferrugem
function drawEstradaSeca(d, f, o, pass) {
  const t = d / FPS, walk = t * 5.2;
  if (pass === 'base') {
    const g2 = c.createLinearGradient(0, -80, 0, 200); g2.addColorStop(0, '#7a5a48'); g2.addColorStop(1, '#c8946a'); c.fillStyle = g2; c.fillRect(-80, -80, 700, 290);
    cel(dn([[-80, 170], [80, 140], [220, 156], [360, 132], [520, 150], [620, 140], [620, 240], [-80, 240]], 14), '#8a7a4a', '#6e6038', 5400, { sh: 6 });
    cel(dn([[-80, 190], [140, 178], [300, 184], [620, 172], [620, 500], [-80, 500]], 14), '#a8945a', '#8a7842', 5401, { sh: 5 });   // capim seco
    cel(dn([[250, 182], [292, 182], [560, 500], [-20, 500]], 10), '#a44a2a', '#86381e', 5402, { sh: 4 });                         // estrada vermelha
    for (let i = 0; i < 9; i++) { const k = i / 8, y = lerp(186, 480, k * k); stroke([[lerp(262, 120, k * k), y], [lerp(268, 160, k * k), y + 2]], 1.4, 5403 + i, 'rgba(70,25,10,.45)', .5); }
    arvoreCerrado(80, 200, .9, 5420); arvoreCerrado(470, 190, .7, 5430); arvoreCerrado(560, 230, 1.2, 5440);
    stroke([[-80, 150], [620, 146]], 2, 5450, 'rgba(60,30,20,.4)', 2);   // a linha da queimada no horizonte
    if (o.near) {   // o sítio: casa de pau-a-pique caiada, o paiol de tábua, o curral
      const Hm = new M().t(330, 176).s(2.0);
      cel(Hm.map(dn([[-30, 0], [30, 0], [30, -24], [-30, -24]], 6)), '#e0d4bc', '#bcae94', 5460, { sh: 2, lw: 2 });
      cel(Hm.map(dn([[-36, -22], [36, -22], [24, -40], [-24, -40]], 6)), '#9a4a2a', '#7a3620', 5461, { sh: 2, lw: 2 });
      cel(Hm.map(dn([[-6, 0], [6, 0], [6, -16], [-6, -16]], 4)), '#4a3a2a', null, 5462, { lw: 1.6 });
      cel(Hm.map(dn([[44, 0], [70, 0], [70, -20], [44, -20]], 5)), '#6a5038', '#4e3a28', 5463, { sh: 2, lw: 1.6 });   // o paiol
      cel(Hm.map(dn([[40, -18], [74, -18], [57, -30]], 4)), '#4a4a44', null, 5464, { lw: 1.4 });
      for (let i = 0; i < 5; i++) stroke(Hm.map([[-70 + i * 8, 0], [-70 + i * 8, -10]]), 1.4, 5465 + i, '#3a2c20');
    }
    const V = new M().t(300 + Math.sin(walk) * 2, 330 + Math.abs(Math.sin(walk)) * -3).s(o.near ? 1.25 : 1);
    [-1, 1].forEach((sd, i) => { const sw = Math.sin(walk) * sd; cel(V.map(limb([[sd * 10, -40], [sd * 11 + sw * 5, -18], [sd * 12 + sw * 8, 4]], [12, 11, 10])), '#3a4048', '#2a2e34', 5480 + i, { lw: 2 }); });
    cel(V.map(dn([[-24, -96], [24, -96], [26, -36], [-26, -36]], 6)), '#b9a37a', '#96825c', 5482, { sh: 4 });
    cel(V.map(circ(0, -112, 14, 16, 12)), '#2b2220', '#181210', 5483, { sh: 3 });
    cel(V.map(dn([[-15, -118], [15, -118], [12, -130], [-12, -130]], 5)), '#6a6450', '#4a4638', 5484, { lw: 2 });
    cel(V.map(limb([[22, -90], [30, -64], [26, -46]], [9, 8, 7])), '#b9a37a', '#96825c', 5485, { lw: 2 });
    cel(V.map(dn([[18, -78], [40, -84], [44, -40], [22, -36]], 5)), '#8a6a44', '#6a5032', 5486, { lw: 2 });
    cel(V.map(limb([[-22, -90], [-32, -62], [-30, -44]], [9, 8, 7])), '#b9a37a', '#96825c', 5487, { lw: 2 });
    for (let i = 0; i < 14; i++) { const k = ((t * .6 + h2(i, 9)) % 1); c.fillStyle = `rgba(170,80,40,${.25 * (1 - k)})`; c.beginPath(); c.arc(300 + (h2(i, 2) - .5) * 60, 330 - k * 30, 3 + k * 8, 0, 7); c.fill(); }   // poeira dos passos
  } else if (pass === 'light') {
    litW(470, 120, 520, 'rgba(255,150,80,.3)');
  } else {
    c.save(); c.globalCompositeOperation = 'lighter'; glow(470, 128, 70, 'rgba(255,140,60,.55)'); c.fillStyle = 'rgba(255,170,90,.95)'; c.beginPath(); c.arc(470, 128, 16, 0, 7); c.fill(); c.restore();   // o sol laranja
    fumaca(t, 30, 1);
  }
}

// 3) a varanda: a Dona Cida na frente; as seis meninas atrás
function drawVaranda(d, f, o, pass) {
  const t = d / FPS;
  if (pass === 'base') {
    rect(-80, -80, 700, 560, '#d8cdb4');
    for (let i = 0; i < 30; i++) { c.fillStyle = 'rgba(150,70,40,.07)'; c.beginPath(); c.ellipse(h2(i, 1) * 640 - 40, 300 + h2(i, 2) * 120, 40, 14, 0, 0, 7); c.fill(); }   // a terra vermelha subindo na parede
    cel(dn([[60, 40], [200, 40], [200, 400], [60, 400]], 10), '#2a2018', null, 5500, { lw: 3 });   // a porta aberta, escuro lá dentro
    cel(dn([[400, 90], [500, 90], [500, 190], [400, 190]], 8), '#5a7a8a', '#46606e', 5501, { lw: 2.4 });   // janela de madeira pintada
    // as meninas (da mais velha à mais nova), atrás
    const pos = [[350, 214, .82, DORINHA], [430, 222, .78, MENINAS[0]], [500, 230, .74, MENINAS[1]], [390, 262, .66, MENINAS[2]], [460, 270, .62, MENINAS[3]], [530, 278, .58, MENINAS[4]]];
    pos.forEach(([x, y, s, p], i) => bust(new M().t(x, y).s(s), Object.assign({}, p, { d, look: -.8, lookY: .1 + (i % 2) * .1 }), 5520 + i * 40));
    cel(dn([[250, 296], [620, 296], [620, 480], [250, 480]], 12), '#e6dcc6', '#c8bca4', 5590, { sh: 4 }); rect(244, 288, 380, 12, '#b8a888');   // a mureta caiada da varanda
    bust(new M().t(230, 300).s(1.2), Object.assign({}, CIDA, { d, talk: talkingIn(d, CIDA_TALK), look: -.3, lookY: .1, brow: o.close ? 1 : 0 }), 5800);
    rect(-80, 420, 700, 60, '#8a5a3a');
  } else if (pass === 'light') {
    litW(420, -40, 600, 'rgba(255,190,130,.22)');
  } else fumaca(t, -60, .5);
}

// 4) o varal: seis vestidinhos e uma camisa de menino (vermelha)
function drawVaral(d, f, o, pass) {
  const t = d / FPS, sw = i => Math.sin(t * 1.3 + i) * 3;
  const lineY = x => 66 + (x + 80) / 700 * 8 + Math.sin((x + 80) / 700 * Math.PI) * 10;   // o varal cede no meio
  const roupas = [[10, '#c8b8a0'], [80, '#a8b8c8'], [150, '#c8a8b0'], [220, '#b8c8a8'], [430, '#d0c0a0'], [500, '#b0a0c0']];
  const pino = (x, id) => { const y = lineY(x); cel(dn([[x - 2.5, y - 7], [x + 2.5, y - 7], [x + 2.5, y + 7], [x - 2.5, y + 7]], 3), '#8a6a3a', null, id, { lw: 1 }); };
  const camisa = (glowOnly) => {   // a camisa presa pelos ombros; o calção ao lado, preso pelo cós
    const x = 300, y = lineY(x), s = sw(9), x2 = 372, y2 = lineY(x2), s2 = sw(4);
    const P1 = dn([[x - 30, y], [x + 30, y + 1], [x + 46, y + 18], [x + 34, y + 30], [x + 27, y + 22], [x + 27 + s * .5, y + 86 + s], [x - 27 + s * .5, y + 86 + s], [x - 27, y + 22], [x - 34, y + 30], [x - 46, y + 18]], 6);
    const P2 = dn([[x2 - 26, y2], [x2 + 26, y2 + 1], [x2 + 28 + s2 * .4, y2 + 50 + s2], [x2 + 4 + s2 * .4, y2 + 52 + s2], [x2 + s2 * .3, y2 + 26], [x2 - 4 + s2 * .4, y2 + 52 + s2], [x2 - 28 + s2 * .4, y2 + 50 + s2]], 6);
    if (glowOnly) { c.save(); c.fillStyle = 'rgba(184,64,42,.9)'; trace(c, P1, true); c.fill(); c.restore(); }
    else { cel(P1, '#b8402a', '#8a2e1e', 5960, { sh: 3 }); cel(P2, '#4a4a5a', '#363644', 5961, { sh: 2 }); stroke([[x2 - 26, y2 + 6], [x2 + 26, y2 + 7]], 1.4, 5962, 'rgba(20,20,30,.6)'); }
  };
  if (pass === 'base') {
    const g2 = c.createLinearGradient(0, -80, 0, 260); g2.addColorStop(0, '#8a6a58'); g2.addColorStop(1, '#c8a080'); c.fillStyle = g2; c.fillRect(-80, -80, 700, 340);
    rect(-80, 250, 700, 230, '#9a5a36'); arvoreCerrado(580, 260, 1.1, 5900);
    stroke([[-60, 40], [-60, 300]], 6, 5911, '#4a3a2a'); stroke([[600, 50], [600, 300]], 6, 5912, '#4a3a2a');   // os mourões do varal
    const L = []; for (let i = 0; i <= 28; i++) { const x = -60 + i * 660 / 28; L.push([x, lineY(x)]); } stroke(L, 1.6, 5910, '#2a2018');
    roupas.forEach(([x, col], i) => { const s = sw(i), y = lineY(x + 25); cel(dn([[x, y], [x + 50, y + 1], [x + 60 + s, y + 122], [x - 8 + s, y + 120]], 8), col, null, 5920 + i, { lw: 1.4 }); cel(dn([[x + 12, y], [x + 38, y + 1], [x + 34, y + 18], [x + 16, y + 18]], 4), 'rgba(0,0,0,.08)', null, 5930 + i, { lw: .6 }); pino(x + 6, 5940 + i * 2); pino(x + 44, 5941 + i * 2); });   // vestidinhos
    camisa(false); pino(272, 5954); pino(328, 5955); pino(350, 5956); pino(394, 5957);
  } else if (pass === 'light') {
    litW(300, 40, 520, 'rgba(255,190,130,.3)');
  } else { camisa(true); fumaca(t, -40, .6); }
}

// 5) a janta: a família atrás da mesa; os nove pratos indo pra mesa
function drawMesa4(d, f, o, pass) {
  const t = d / FPS, n = pratoN(t);
  const lugares = [[40, 348], [100, 362], [160, 350], [220, 362], [280, 350], [340, 362], [400, 350], [460, 362], [560, 356]];
  if (pass === 'base') {
    rect(-80, -80, 700, 560, '#7a6a56');
    cel(dn([[420, 40], [510, 40], [510, 150], [420, 150]], 8), '#141820', null, 6000, { lw: 3 });   // janela pra noite
    const fam = [[40, TIAO, .9], [110, CIDA, .9], [180, DORINHA, .85], [245, MENINAS[0], .82], [305, MENINAS[1], .8], [365, MENINAS[2], .72], [420, MENINAS[3], .7], [475, MENINAS[4], .68]];
    fam.forEach(([x, p, s], i) => bust(new M().t(x, 232 + (1 - s) * 60).s(s), Object.assign({}, p, { d, look: i === 1 ? .9 : (i % 2 ? .3 : -.3), lookY: .4 }), 6010 + i * 40));
    rect(530, 220, 60, 120, '#5a4434');   // a ponta da mesa: cadeira vazia
    cel(dn([[-80, 320], [620, 320], [620, 480], [-80, 480]], 16), '#6a4630', '#4e3422', 6340, { sh: 6 });
    cel(circ(250, 330, 50, 14, 14), '#3a3a3a', '#222', 6350, { sh: 3 }); cel(circ(250, 326, 40, 10, 14), '#e8dcc0', null, 6351, { lw: 1.4 });
    for (let i = 0; i < 9; i++) cel(circ(222 + h2(i, 1) * 56, 325 + h2(i, 2) * 4, 4, 3, 6), '#e0a830', null, 6352 + i, { lw: .5, j: .1 });   // pequi no arroz
    lugares.forEach(([x, y], i) => { if (i < n) prato(x, y, i === 8 ? 1.05 : .9, 6370 + i * 6, 1); });
    vela(new M().t(140, 334).s(.7), 6430);
  } else if (pass === 'light') {
    litW(140, 290, 340, 'rgba(255,190,120,.55)');
  } else {
    chama(new M().t(140, 334).s(.7), f);
    if (n >= 9) { c.save(); c.globalCompositeOperation = 'lighter'; glow(560, 356, 40, 'rgba(255,220,160,.25)'); c.restore(); }
  }
}

// 6) o quartinho dos fundos: porta pequena, cadeado por fora; a Dona Cida com o prato
function drawQuartinho(d, f, o, pass) {
  const t = d / FPS, caiu = o.noite && t >= CADEADO;
  if (pass === 'base') {
    rect(-80, -80, 700, 560, o.noite ? '#3a3a40' : '#9a8a78');
    for (let i = 0; i < 26; i++) { c.fillStyle = 'rgba(60,40,30,.12)'; c.beginPath(); c.ellipse(h2(i, 3) * 640 - 40, h2(i, 4) * 420, 30, 10, 0, 0, 7); c.fill(); }
    cel(dn([[250, 80], [390, 80], [390, 410], [250, 410]], 10), '#5a4430', '#40301e', 6500, { sh: 4 });   // a portinha
    for (let i = 0; i < 4; i++) stroke([[284 + i * 30, 84], [284 + i * 30, 406]], 1.2, 6501 + i, 'rgba(30,20,10,.6)', .3);
    if (caiu) cel(dn([[250, 80], [276, 86], [276, 404], [250, 410]], 8), '#060504', null, 6506, { lw: 1 });   // entreaberta: escuro lá dentro
    stroke([[372, 230], [404, 230]], 5, 6510, '#4a4a4a');                      // a aldraba
    if (!caiu) { cel(dn([[384, 232], [402, 232], [402, 254], [384, 254]], 4), '#a8843a', '#7a5e24', 6511, { sh: 2, lw: 1.4 }); stroke([[386, 232], [388, 220], [398, 220], [400, 232]], 2.4, 6512, '#6a6a6a'); }   // o cadeado
    else { const k = sat((t - CADEADO) / .35); cel(dn([[384, 232 + k * 170], [402, 232 + k * 170], [402, 254 + k * 170], [384, 254 + k * 170]], 4), '#a8843a', '#7a5e24', 6511, { sh: 2, lw: 1.4 }); for (let i = 0; i < 6; i++) stroke([[400, 236 + i * 22], [404, 254 + i * 22]], 2, 6513 + i, '#6a6a6a'); }   // caiu; a corrente pendurada
    rect(-80, 410, 700, 70, '#7a4a2e');
    if (o.cida) {
      const B = new M().t(140, 300).s(1.15);
      bust(B, Object.assign({}, CIDA, { d, look: .9, lookY: .3 }), 6600);
      braco(B, CIDA, -1, 176, 380, 6690, { out: -10 }); braco(B, CIDA, 1, 236, 382, 6692, { out: 8 });
      prato(206, 374, 1.1, 6680, 1);
      cel(circ(178, 380, 9, 8, 10), CIDA.skin, CIDA.skinSh, 6694, { sh: 2 }); cel(circ(234, 382, 9, 8, 10), CIDA.skin, CIDA.skinSh, 6695, { sh: 2 });   // os dedos na beira do prato
    }
  } else if (pass === 'light') {
    if (o.noite) litW(320, -60, 520, 'rgba(160,180,230,.25)'); else litW(300, -40, 560, 'rgba(255,180,120,.3)');
  } else {
    if (!caiu) { c.save(); c.globalCompositeOperation = 'lighter'; glow(393, 243, 18, 'rgba(255,200,90,.35)'); c.restore(); }
  }
}

// 7) a Dona Cida de perfil, na luz da lamparina, sem olhar pra ele
function drawCida(d, f, o, pass) {
  if (pass === 'base') {
    rect(-80, -80, 700, 560, '#2a2018');
    bust(new M().t(250, 310).s(o.close ? 2.0 : 1.6), Object.assign({}, CIDA, { d, talk: talkingIn(d, CIDA_TALK), look: -1, lookY: .3, eye: .85, brow: 1 }), 6700);
    vela(new M().t(450, 420).s(.8), 6780);
  } else if (pass === 'light') litW(450, 360, 420, 'rgba(255,180,100,.6)');
  else chama(new M().t(450, 420).s(.8), f, 1.2);
}

// 8) a lua cheia vermelha de fumaça sobre o cerrado; os sete sítios acendendo no horizonte
function drawLua(d, f, o, pass) {
  const t = d / FPS;
  if (pass === 'base') {
    const g2 = c.createLinearGradient(0, -80, 0, 300); g2.addColorStop(0, '#120c0c'); g2.addColorStop(1, '#3a2018'); c.fillStyle = g2; c.fillRect(-80, -80, 700, 380);
    rect(-80, 280, 700, 200, '#0c0a08');
    arvoreCerrado(90, 300, 1.4, 6800, '#060404'); arvoreCerrado(450, 300, 1.8, 6810, '#060404'); arvoreCerrado(300, 300, .8, 6820, '#060404');
    for (let i = 0; i < 6; i++) stroke([[-80 + i * 140, 294], [-20 + i * 140, 290]], 2, 6830 + i, '#060404');
  } else if (pass === 'light') {
    litW(380, 90, 300, 'rgba(255,120,70,.22)');
  } else {
    c.save(); c.globalCompositeOperation = 'lighter'; glow(380, 90, 110, 'rgba(255,110,60,.35)'); c.fillStyle = 'rgba(230,120,80,.95)'; c.beginPath(); c.arc(380, 90, 46, 0, 7); c.fill();
    c.fillStyle = 'rgba(180,70,50,.5)'; [[366, 78, 10], [394, 104, 7], [372, 108, 5]].forEach(([x, y, r]) => { c.beginPath(); c.arc(x, y, r, 0, 7); c.fill(); }); c.restore();   // a lua
    fumaca(t, 60, .8, '60,40,35');
    c.save(); c.globalCompositeOperation = 'lighter'; for (let i = 0; i < 40; i++) { const x = -80 + i * 18, fl = .5 + .5 * Math.sin(t * 3 + i); glow(x, 290, 12 + fl * 6, `rgba(255,110,40,${.18 + fl * .1})`); } c.restore();   // a queimada lá longe
    if (o.sitios) { c.save(); c.globalCompositeOperation = 'lighter'; SITIOS.forEach((s, i) => { if (t < s) return; const x = 40 + i * 74, a = t - s, pop = a < .3 ? 1 + .6 * Math.sin(a / .3 * Math.PI) : 1; glow(x, 270, 14 * pop, 'rgba(255,220,150,.7)'); c.fillStyle = '#ffe9b0'; c.beginPath(); c.arc(x, 270, 2.4 * pop, 0, 7); c.fill(); }); c.restore(); }
  }
}

// 9) o curral: o burro deitado no lugar de espojar; de noite, alguma coisa rolando na poeira
function drawCurral(d, f, o, pass) {
  const t = d / FPS;
  if (pass === 'base') {
    rect(-80, -80, 700, 560, o.rola ? '#141416' : '#2a2a30');
    rect(-80, 250, 700, 230, o.rola ? '#2a1a12' : '#3a2a20');
    for (let i = 0; i < 8; i++) { const x = -60 + i * 96; cel(dn([[x, 150], [x + 12, 150], [x + 12, 300], [x, 300]], 6), '#3a2c20', null, 6900 + i, { lw: 1.4 }); }
    stroke([[-80, 190], [620, 186]], 6, 6910, '#3a2c20'); stroke([[-80, 240], [620, 236]], 6, 6911, '#3a2c20');
    cel(circ(280, 350, 160, 46, 18), o.rola ? '#4a2a1c' : '#6a3a24', null, 6912, { lw: .6 });   // a terra batida onde o burro deita
    if (!o.rola) burroDeitado(330, 350, 1.5, 6920);
    else {
      const up = sat((t - 84.0) / 1.4);
      for (let i = 0; i < 30; i++) { const a = (t * 2 + h2(i, 1) * 6) % 1, x = 280 + (h2(i, 2) - .5) * 260, y = 350 - a * 80 * (1 - up * .4); c.fillStyle = `rgba(150,80,50,${.4 * (1 - a)})`; c.beginPath(); c.arc(x, y, 4 + a * 14, 0, 7); c.fill(); }   // poeira
      if (up < .5) { c.save(); c.translate(280, 340); c.rotate(t * 2.2); cel(circ(0, 0, 70, 30, 16), '#0a0808', null, 6940, { lw: .8 }); c.restore(); }   // rolando
      else { const h = lerp(120, 230, up); cel(dn([[230, 360], [330, 360], [312, 360 - h * .7], [300, 360 - h], [262, 360 - h], [248, 360 - h * .7]], 8), '#060505', null, 6941, { lw: .8 }); cel(dn([[262, 360 - h], [256, 360 - h - 22], [272, 360 - h - 6]], 3), '#060505', null, 6942, { lw: .6 }); cel(dn([[300, 360 - h], [306, 360 - h - 22], [290, 360 - h - 6]], 3), '#060505', null, 6943, { lw: .6 }); o._h = [281, 360 - h + 14]; }   // levantou maior
    }
  } else if (pass === 'light') {
    litW(480, -40, 420, 'rgba(170,150,150,.2)');
    litW(290, 320, 260, o.rola ? 'rgba(200,170,160,.16)' : 'rgba(220,200,190,.32)');
  } else if (o._h) { c.save(); c.globalCompositeOperation = 'lighter'; [[-8, 0], [8, 0]].forEach(([x]) => { glow(o._h[0] + x, o._h[1], 8, 'rgba(255,200,60,.6)'); c.fillStyle = '#ffe080'; c.beginPath(); c.arc(o._h[0] + x, o._h[1], 1.8, 0, 7); c.fill(); }); c.restore(); }
}

// 10) a foto do batizado (agosto de 1978): a comadre com o nenê, a Cida; a Dorinha com doze anos, no canto
function drawBatizado(d, f, o, pass) {
  if (pass === 'base') {
    rect(-80, -80, 700, 560, '#2a2018');
    cel(dn([[60, -10], [480, -10], [480, 420], [60, 420]], 12), '#efe6d2', '#d8ccb2', 7000, { sh: 3 });   // a foto, com borda branca
    rect(80, 10, 380, 330, '#9a9080');
    c.save(); c.beginPath(); c.rect(80, 10, 380, 330); c.clip();
    bust(new M().t(330, 260).s(.95), Object.assign({}, CIDA, { d, look: -.6, lookY: .3, smile: 1 }), 7010);
    const Cm = new M().t(230, 250).s(1.0);
    bust(Cm, Object.assign({}, COMADRE, { d, look: .2, lookY: .6, smile: 1 }), 7060);
    cel(circ(232, 316, 52, 20, 14, -.08), '#faf6ec', '#d8d0c0', 7110, { sh: 3 });   // a manta branca do nenê
    cel(circ(190, 310, 13, 11, 10), '#c49270', '#9c6e52', 7111, { sh: 2 });
    braco(Cm, COMADRE, -1, 214, 336, 7112, { out: -6, down: 6 }); braco(Cm, COMADRE, 1, 262, 330, 7114, { out: 6, down: 6 });   // os braços embalando
    bust(new M().t(410, 300).s(.62), Object.assign({}, DORINHA, { d, kid: 1, look: -1, lookY: 1, eye: .7 }), 7120);   // a Dorinha, doze anos, olhando pro chão
    c.restore();
    c.save(); c.font = '16px "Permanent Marker", cursive'; c.fillStyle = '#5a4a3a'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('batizado do Antônio · ago. 1978', 270, 384); c.restore();
  } else if (pass === 'light') litW(270, 100, 520, 'rgba(255,240,210,.25)');
}

// 11) a Dorinha na porta do paiol, ao entardecer, entregando o lampião
function drawDorinha(d, f, o, pass) {
  if (pass === 'base') {
    rect(-80, -80, 700, 560, '#5a3a2a');
    tabuas(-80, 640, -80, 480, 7200, '#4a3828', '#36281c');
    cel(dn([[330, 20], [520, 20], [520, 480], [330, 480]], 10), '#120c08', null, 7230, { lw: 2.6 });   // a porta do paiol, aberta
    bust(new M().t(o.close ? 260 : 220, 300).s(o.close ? 1.8 : 1.35), Object.assign({}, DORINHA, { d, talk: talkingIn(d, DOR_TALK), look: o.close ? -1 : .6, lookY: o.close ? .2 : .1, eye: .9 }), 7240);
    if (!o.close) { lampiao(new M().t(338, 414).s(1.1), 7300); braco(new M().t(220, 300).s(1.35), DORINHA, 1, 338, 318, 7310, { out: 10, down: 22 }); }
  } else if (pass === 'light') {
    litW(o.close ? 400 : 338, o.close ? 300 : 352, 360, 'rgba(255,170,100,.5)');
  } else if (!o.close) chama(new M().t(338, 414).s(1.1), f, 1.1);
}

// 12) o Valdir de perto, no lampião; a luz da lanterna do vizinho varrendo as frestas
function drawValdir(d, f, o, pass) {
  const t = d / FPS;
  if (pass === 'base') {
    rect(-80, -80, 700, 560, '#1a140e');
    tabuas(-80, 640, -80, 480, 7400, '#2e2218', '#22180e');
    bust(new M().t(270, 310).s(2.0), Object.assign({}, VALDIR, { d, talk: talkingIn(d, VAL_TALK), eye: o.medo ? 1.25 : 1, brow: o.medo ? 2.5 : 1, look: o.medo ? -.8 : .3, lookY: -.1 }), 7430);
  } else if (pass === 'light') {
    litW(440, 420, 380, 'rgba(255,180,100,.55)');
    if (o.varre) { const x = lerp(-60, 640, sat((t - o.varre) / 3.0)); litW(x, 200, 120, 'rgba(255,250,220,.6)'); }
  } else if (o.varre) {   // faixas de luz entrando pelas frestas
    const x = lerp(-60, 640, sat((t - o.varre) / 3.0));
    c.save(); c.globalCompositeOperation = 'lighter'; for (let i = 0; i < 10; i++) { const fx = -80 + i * 64 + 58; if (Math.abs(fx - x) < 90) { c.fillStyle = `rgba(255,250,220,${.4 * (1 - Math.abs(fx - x) / 90)})`; c.fillRect(fx, -80, 6, 560); } } c.restore();
  }
}

// 13) a cozinha: os cachorros tremendo embaixo do fogão a lenha
function drawFogao(d, f, o, pass) {
  const t = d / FPS, tr = Math.sin(d * 3.1) * 1.6;
  if (pass === 'base') {
    rect(-80, -80, 700, 560, '#2a2420');
    cel(dn([[60, 140], [480, 140], [480, 300], [60, 300]], 12), '#8a5a3e', '#6a4430', 7500, { sh: 5 });   // o fogão de tijolo
    rect(60, 130, 420, 16, '#2a2a2a');                                                                   // a chapa
    cel(dn([[100, 180], [180, 180], [180, 240], [100, 240]], 6), '#1a1210', null, 7501, { lw: 2 });     // a boca da lenha
    stroke([[380, 130], [380, -80]], 18, 7502, '#3a3634');                                               // a chaminé
    rect(60, 300, 420, 120, '#0a0806');                                                                  // o vão de baixo
    rect(-80, 420, 700, 60, '#4a3a2e');
    o._c1 = cachorro(220, 380, .9, 7510, tr); o._c2 = cachorro(360, 392, .8, 7530, -tr);
  } else if (pass === 'light') {
    litW(140, 210, 260, 'rgba(255,120,50,.5)');
  } else {
    c.save(); c.globalCompositeOperation = 'lighter'; for (let i = 0; i < 6; i++) glow(110 + h2(i, 1) * 60, 220 + h2(i, 2) * 14, 14, `rgba(255,${90 + h2(f, i) * 60 | 0},30,.55)`); c.restore();   // a brasa
    [o._c1, o._c2].forEach(B => { if (!B) return; const p = B.p(-54, -16); c.save(); c.globalCompositeOperation = 'lighter'; glow(p[0], p[1], 5, 'rgba(200,230,180,.6)'); c.restore(); });   // o olho de bicho assustado
  }
}

// 14) o pasto de madrugada: as lanternas, o Nilo com a espingarda, o clarão dos tiros
function drawPasto(d, f, o, pass) {
  const t = d / FPS;
  const lan = [[120, 250, 0], [300, 262, 1.7], [460, 246, 3.1]].map(([x, y, ph]) => [x + Math.sin(t * .8 + ph) * 30, y + Math.sin(t * 1.7 + ph) * 3]);
  const tiro = TIROS.some(s => t >= s && t < s + .12);
  if (pass === 'base') {
    rect(-80, -80, 700, 560, '#0e0e14'); rect(-80, 270, 700, 210, '#141210');
    for (let i = 0; i < 9; i++) arvoreCerrado(-60 + i * 80, 280, .6 + h2(i, 3) * .4, 7600 + i * 10, '#050505');
    if (o.nilo) { const N = new M().t(330, 330).s(1.6); bust(N, Object.assign({}, NILO, { d, talk: talkingIn(d, NILO_TALK), look: -.9, lookY: -.1, brow: 2 }), 7700); stroke([[170, 470], [470, 372]], 9, 7760, '#141210'); braco(N, NILO, -1, 236, 448, 7762, { out: -8 }); braco(N, NILO, 1, 368, 406, 7764, { out: 8 }); }
  } else if (pass === 'light') {
    lan.forEach(([x, y]) => litW(x, y, 130, 'rgba(255,240,200,.3)'));
    if (o.nilo) litW(260, 330, 220, 'rgba(255,240,200,.3)');
  } else {
    c.save(); c.globalCompositeOperation = 'lighter';
    lan.forEach(([x, y]) => { glow(x, y, 26, 'rgba(255,245,210,.6)'); c.fillStyle = '#fffbe8'; c.beginPath(); c.arc(x, y, 3, 0, 7); c.fill(); });
    if (tiro) { c.fillStyle = 'rgba(255,230,180,.35)'; c.fillRect(-80, -80, 700, 560); glow(o.nilo ? 470 : 300, o.nilo ? 372 : 262, 60, 'rgba(255,220,140,.9)'); }
    c.restore();
  }
}

// 15) o amanhecer: a Dona Cida abraçando o Tonico (no colete do censo); a Dorinha cobre ele com o casaco
function drawAmanhecer(d, f, o, pass) {
  const t = d / FPS;
  const casaco = (glowOnly) => {   // o casaco por cima dos ombros, aberto na frente
    const P = new M().t(270, 300).s(1.1).map(dn([[-64, 0], [-24, -6], [-12, 4], [12, 4], [24, -6], [64, 0], [82, 30], [88, 130], [52, 130], [40, 36], [-40, 36], [-52, 130], [-88, 130], [-82, 30]], 6));
    if (glowOnly) { c.save(); c.fillStyle = 'rgba(200,90,120,.85)'; trace(c, P, true); c.fill(); c.restore(); } else cel(P, '#c85a78', '#9a405a', 7990, { sh: 4 });
  };
  if (pass === 'base') {
    const g2 = c.createLinearGradient(0, -80, 0, 260); g2.addColorStop(0, '#6a7a90'); g2.addColorStop(1, '#e0b090'); c.fillStyle = g2; c.fillRect(-80, -80, 700, 340);
    rect(-80, 260, 700, 220, '#8a4a2c');
    tabuas(380, 640, 0, 400, 7800, '#4a3828', '#36281c');   // o paiol
    const T = new M().t(270, 300).s(1.1);
    bust(T, Object.assign({}, TONICO_PO, COLETE, { d, eye: .7, look: .2, lookY: .5, tilt: -.1 }), 7820);
    bust(new M().t(o.close ? 150 : 170, 290).s(o.close ? 1.4 : 1.15).r(.15), Object.assign({}, CIDA, { d, talk: talkingIn(d, CIDA_TALK), eye: .55, brow: 2, look: .8, lookY: .3 }), 7870);
    if (o.casaco) { bust(new M().t(400, 250).s(1.05), Object.assign({}, DORINHA, { d, look: -.9, lookY: .6 }), 7940); casaco(false); }
    if (!o.close) { const Cb = new M().t(170, 290).s(1.15).r(.15); const sh = Cb.p(60, 26), hand = T.p(50, 16), el = T.p(-36, 10); cel(limb([sh, el, hand], [20, 16, 13]), CIDA.shirt, CIDA.shirtSh, 7930, { sh: 3 }); cel(circ(hand[0], hand[1], 9, 8, 10), CIDA.skin, CIDA.skinSh, 7931, { sh: 2 }); }   // o braço por cima do ombro dele
  } else if (pass === 'light') {
    litW(500, 60, 560, 'rgba(255,200,150,.35)');
  } else { const T = new M().t(270, 300).s(1.1); if (o.casaco) casaco(true); else { risco(T); mancha(new M().t(270 + 92 * 1.1, 300).s(1.1)); } }
}

// 16) o Tonico de perto, de manhã: os olhos ainda amarelos
function drawTonico(d, f, o, pass) {
  const B = new M().t(270, 320).s(2.0);
  if (pass === 'base') {
    const g2 = c.createLinearGradient(0, -80, 0, 400); g2.addColorStop(0, '#8a8a90'); g2.addColorStop(1, '#d0a080'); c.fillStyle = g2; c.fillRect(-80, -80, 700, 560);
    bust(B, Object.assign({}, TONICO_PO, COLETE, { d, talk: talkingIn(d, TON_TALK), eye: 1.05, look: 0, lookY: 0, iris: '#8a6a20' }), 8000);
  } else if (pass === 'light') litW(450, 60, 520, 'rgba(255,210,160,.3)');
  else { const t = d / FPS; if (t > 146.6) olhosAmar(B.t(0, -50), 1.0, 1.8); risco(B); }
}

// 17) o colete do censo pendurado num prego do paiol, de manhã: o crachá e a mancha de sangue
function drawColete(d, f, o, pass) {
  const t = d / FPS, B = new M().t(270, 120).s(1.6);
  const P1 = dn([[-60, 4], [-14, 6], [-20, 150], [-82, 150], [-76, 40]], 6), P2 = dn([[60, 4], [14, 6], [20, 150], [82, 150], [76, 40]], 6);
  if (pass === 'base') {
    rect(-80, -80, 700, 560, '#7a5a3e'); tabuas(-80, 640, -80, 480, 9200, '#8a6a4a', '#6e523a');
    cel(circ(270, 112, 4, 4, 6), '#3a3a3a', null, 9220, { lw: 1 });                       // o prego
    stroke([[270, 112], [B.p(-40, 4)[0], B.p(-40, 4)[1]]], 1.6, 9224, '#4a3a2a'); stroke([[270, 112], [B.p(40, 4)[0], B.p(40, 4)[1]]], 1.6, 9225, '#4a3a2a');   // pendurado pela gola
    cel(B.map(dn([[-60, 4], [60, 4], [76, 40], [82, 150], [-82, 150], [-76, 40]], 6)), '#5e5040', '#4a3e30', 9226, { sh: 3, lw: 2 });   // o forro de dentro (as costas)
    cel(B.map(P1), '#b9a37a', '#96825c', 9221, { sh: 4, lw: 2.4 }); cel(B.map(P2), '#b9a37a', '#96825c', 9222, { sh: 4, lw: 2.4 });
    c.save(); const q = B.p(28, 40); c.translate(q[0], q[1]); c.rotate(-.08);               // o crachá preso no colete
    cel(dn([[0, 0], [70, 0], [70, 44], [0, 44]], 6), '#f4f2ea', '#d8d4c8', 9223, { sh: 2, lw: 1.6 }); rect(3, 3, 64, 10, '#3a6a4a');
    c.font = 'bold 8px "Courier New", monospace'; c.fillStyle = '#fff'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('CENSO 1991', 35, 8);
    c.fillStyle = '#222'; c.font = 'bold 9px "Courier New", monospace'; c.fillText('VALDIR R.', 35, 26); c.fillText('SOUZA', 35, 37); c.restore();
  } else if (pass === 'light') {
    litW(420, 40, 560, 'rgba(255,215,170,.4)');
  } else mancha(B, 1);
}
const ENVS = { colete: drawColete,  ficha: drawFicha, mapa: drawMapa, paiol: drawPaiol, estradaSeca: drawEstradaSeca, varanda: drawVaranda, varal: drawVaral, mesa4: drawMesa4, quartinho: drawQuartinho, cida: drawCida, lua: drawLua, curral: drawCurral, batizado: drawBatizado, dorinha: drawDorinha, valdir: drawValdir, fogao: drawFogao, pasto: drawPasto, amanhecer: drawAmanhecer, tonico: drawTonico };
const S = (a, b, env, cam, o = {}) => ({ a: sec(a), b: sec(b), env, cam, o });
const D1 = 'AUG 15 1991', D2 = 'AUG 16 1991';
const SHOTS = [
  // gancho: a porta do paiol, as unhas, o olho na fresta
  S(0, 1.3, 'paiol', [1.6, 240, 190, 1.8, 235, 180], { hook: 1, scratch: 0.0, garras: 1, eye: 1, clock: 4 * 60 + 2, date: D2 }),
  S(1.3, 2.7, 'paiol', [3.4, 170, 155, 4.0, 160, 152], { hook: 1, marcas: 1, eye: 1, clock: 4 * 60 + 2, date: D2 }),
  S(2.7, 3.5, 'lua', [1.0, 270, 205, 1.0, 270, 205], { card11: 1, noosd: 1 }),
  // a chegada
  S(3.5, 7.3, 'estradaSeca', [1.0, 270, 200, 1.12, 280, 205], { day: 1, sat: .25, clock: 16 * 60 + 58, date: D1 }),
  S(7.3, 11.2, 'estradaSeca', [1.5, 300, 200, 1.85, 330, 180], { day: 1, sat: .25, near: 1, clock: 17 * 60 + 4, date: D1 }),
  S(11.2, 13.8, 'varanda', [1.0, 290, 230, 1.08, 300, 225], { day: 1, sat: .3, clock: 17 * 60 + 9, date: D1 }),
  S(13.8, 17.4, 'varanda', [1.8, 235, 230, 2.0, 235, 225], { day: 1, sat: .3, close: 1, clock: 17 * 60 + 10, date: D1 }),
  S(17.4, 20.6, 'ficha', [1.1, 270, 230, 1.2, 270, 245], { day: 1, t0: 17.5, dur: 2.8, clock: 17 * 60 + 11, date: D1 }),
  S(20.6, 24.0, 'varal', [1.0, 270, 160, 1.12, 280, 150], { day: 1, sat: .55, clock: 17 * 60 + 20, date: D1 }),
  S(24.0, 26.0, 'varal', [2.4, 310, 140, 2.8, 310, 135], { day: 1, sat: .55, clock: 17 * 60 + 20, date: D1 }),
  S(26.0, 30.0, 'mesa4', [1.0, 270, 260, 1.1, 300, 270], { pratos: 1, clock: 19 * 60 + 12, date: D1 }),
  S(30.0, 33.6, 'quartinho', [1.0, 260, 240, 1.1, 270, 240], { day: 1, sat: .4, cida: 1, clock: 19 * 60 + 20, date: D1 }),
  S(33.6, 36.2, 'quartinho', [2.6, 380, 240, 3.0, 390, 242], { day: 1, sat: .4, clock: 19 * 60 + 21, date: D1 }),
  S(36.2, 40.2, 'cida', [1.0, 270, 240, 1.15, 260, 230], { clock: 19 * 60 + 30, date: D1 }),
  S(40.2, 45.0, 'cida', [1.0, 260, 230, 1.25, 250, 215], { close: 1, clock: 19 * 60 + 31, date: D1 }),
  // a lenda
  S(45.0, 49.0, 'lua', [1.0, 270, 190, 1.2, 330, 150], { keyword: 1, clock: 21 * 60 + 40, date: D1 }),
  S(49.0, 52.4, 'lua', [1.6, 380, 100, 2.0, 380, 95], { clock: 21 * 60 + 41, date: D1 }),
  S(52.4, 56.0, 'curral', [1.0, 280, 260, 1.2, 280, 300], { clock: 21 * 60 + 45, date: D1 }),
  S(56.0, 59.6, 'lua', [1.0, 270, 240, 1.1, 270, 250], { sitios: 1, clock: 21 * 60 + 46, date: D1 }),
  S(59.6, 65.2, 'batizado', [1.0, 270, 200, 1.25, 330, 260], { sat: 1, sepia: 1, noosd: 1 }),
  S(65.2, 69.0, 'dorinha', [1.0, 270, 240, 1.1, 260, 230], { day: 1, sat: .35, clock: 21 * 60 + 58, date: D1 }),
  S(69.0, 70.4, 'valdir', [1.0, 270, 240, 1.1, 270, 235], { clock: 21 * 60 + 58, date: D1 }),
  S(70.4, 74.6, 'dorinha', [1.0, 260, 230, 1.15, 260, 225], { day: 1, sat: .35, close: 1, clock: 21 * 60 + 59, date: D1 }),
  // a noite
  S(74.6, 78.0, 'quartinho', [1.2, 330, 260, 1.5, 390, 330], { noite: 1, clock: 0 * 60 + 0, date: D2 }),
  S(78.0, 81.4, 'fogao', [1.1, 290, 330, 1.35, 290, 360], { clock: 0 * 60 + 1, date: D2 }),
  S(81.4, 86.0, 'curral', [1.0, 280, 260, 1.3, 280, 280], { rola: 1, clock: 0 * 60 + 4, date: D2 }),
  S(86.0, 89.4, 'paiol', [1.0, 270, 230, 1.12, 270, 220], { sombra: 86.0, clock: 0 * 60 + 9, date: D2 }),
  S(89.4, 92.6, 'paiol', [3.0, 165, 155, 3.4, 160, 152], { eye: 1, eyeOut: 91.2, marcas: 1, clock: 0 * 60 + 10, date: D2 }),
  S(92.6, 96.0, 'pasto', [1.0, 290, 240, 1.15, 300, 250], { clock: 3 * 60 + 40, date: D2 }),
  S(96.0, 98.8, 'pasto', [1.0, 290, 260, 1.2, 300, 270], { nilo: 1, clock: 3 * 60 + 52, date: D2 }),
  S(98.8, 102.0, 'paiol', [1.0, 270, 230, 1.1, 270, 240], { marcas: 1, clock: 4 * 60 + 0, date: D2 }),
  S(102.0, 105.0, 'paiol', [2.6, 270, 380, 3.0, 270, 390], { marcas: 1, dedos: 102.3, clock: 4 * 60 + 1, date: D2 }),
  S(105.0, 109.0, 'valdir', [1.0, 270, 240, 1.2, 270, 230], { medo: 1, varre: 105.6, clock: 4 * 60 + 1, date: D2 }),
  S(109.0, 110.4, 'paiol', [1.4, 270, 240, 1.0, 270, 230], { open: 1, clock: 4 * 60 + 2, date: D2 }),
  S(110.4, 115.6, 'paiol', [1.6, 270, 270, 1.9, 270, 280], { open: 1, colete: 1, clock: 4 * 60 + 2, date: D2 }),
  S(115.6, 118.6, 'paiol', [1.2, 270, 230, 1.35, 270, 220], { open: 1, nilo: 1, clock: 4 * 60 + 3, date: D2 }),
  S(118.6, 120.6, 'valdir', [1.3, 270, 220, 1.5, 270, 210], { clock: 4 * 60 + 3, date: D2 }),
  // a manhã
  S(120.6, 124.0, 'amanhecer', [1.0, 270, 240, 1.1, 260, 245], { day: 1, sat: .3, clock: 6 * 60 + 5, date: D2 }),
  S(124.0, 128.0, 'amanhecer', [1.6, 180, 240, 1.9, 170, 230], { day: 1, sat: .3, close: 1, clock: 6 * 60 + 6, date: D2 }),
  S(128.0, 132.0, 'amanhecer', [1.0, 300, 240, 1.15, 310, 240], { day: 1, sat: .3, casaco: 1, clock: 6 * 60 + 7, date: D2 }),
  S(132.0, 137.0, 'colete', [1.1, 260, 230, 1.45, 230, 250], { day: 1, sat: .3, clock: 6 * 60 + 12, date: D2 }),
  S(137.0, 142.0, 'ficha', [1.3, 270, 250, 1.6, 260, 300], { day: 1, nove: 1, t0: 137.6, clock: 6 * 60 + 20, date: D2 }),
  S(142.0, 145.0, 'ficha', [1.6, 260, 330, 2.2, 290, 380], { day: 1, nove: 1, dez: 1, t0: 137.6, clock: 6 * 60 + 21, date: D2 }),
  S(145.0, 148.6, 'tonico', [1.0, 270, 230, 1.25, 270, 215], { day: 1, sat: .3, clock: 6 * 60 + 22, date: D2 }),
  S(148.6, 153.0, 'mapa', [1.0, 270, 205, 1.05, 260, 200], { day: 1, sat: .1, noosd: 1, teaser: 1 }),
];
const shotAt = t => SHOTS.find(s => t >= s.a && t < s.b) || SHOTS[SHOTS.length - 1];
const TAPE_ON = t => false;
