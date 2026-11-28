/* ============================================================
   CENSO 1991 · CASA 2 · O CORPO SECO (Goiás, cerrado, junho de 1991)
   (colado depois das ferramentas e personagens do censo1.js)
   ============================================================ */
const JOQ_TALK = [[11.8, 13.9], [20.1, 23.8], [46.5, 48.0]];
const OFF = o => (o && o.off ? sec(o.off) : 0);
const BOYW = track([[0, 0], [sec(40.5), 0], [sec(46.4), 1, 'l'], [L, 1]]);          // o menino andando dormindo até a árvore
const PULL = track([[0, 0], [sec(49.2), 0], [sec(50.0), 1, 'o'], [L, 1]]);           // o puxão no braço
const TURN = track([[0, 0], [sec(52.0), 0], [sec(52.35), 1, 'o'], [sec(52.9), .9], [L, .9]]);   // o tronco estala e "vira"
const JOAQUIM = { skin: '#9a6a4c', skinSh: '#7a5038', hair: '#d8d2c6', hairSh: '#aaa498', style: 'white', shirt: '#b8ad94', shirtSh: '#958a72', old: 1, mustache: 1 };
const BENTO = { skin: '#b07e5c', skinSh: '#8a5e42', hair: '#241a14', hairSh: '#120d0a', style: 'kid', kid: 1, shirt: '#8aa0b8', shirtSh: '#6a7e96' };
function chapeu(B, id) {   // chapéu de palha do seu Joaquim
  const H = B.t(0, -50);
  cel(H.map(dn([[-52, -20], [52, -20], [44, -12], [-44, -12]], 6)), '#d9c27a', '#b39a52', id, { lw: 2, sh: 2 });
  cel(H.map(dn([[-28, -20], [28, -20], [24, -46], [-24, -46]], 6)), '#d9c27a', '#b39a52', id + 1, { lw: 2, sh: 3 });
  stroke(H.map([[-27, -24], [27, -24]]), 3, id + 2, '#6a3a24');
}

// o pé de pequi seco: tronco torto, galhos como braços, um rosto nos nós da casca
function pequi(B, d, o = {}, id = 2000) {
  const tw = (o.turn || 0);
  const BARK = '#8a8378', BARKS = '#5e5850';
  cel(B.map(dn([[-26, 0], [26, 0], [22, -60], [30, -120], [12, -170], [-14, -170], [-30, -120], [-20, -60]], 8)), BARK, BARKS, id, { sh: 6 });
  for (let i = 0; i < 9; i++) stroke(B.map([[-20 + i * 5, -4], [-18 + i * 5 + Math.sin(i) * 6, -80], [-14 + i * 4, -160]]), 1, id + 1 + i, 'rgba(40,34,28,.45)', .6);
  // galhos (braços)
  [[-1, -150, [[-70, -200], [-120, -210], [-150, -250]]], [1, -140, [[60, -190], [118, -196], [140, -240]]], [-1, -110, [[-60, -130], [-100, -120]]], [1, -100, [[50, -118], [96, -100]]]].forEach(([sd, y0, P], i) => {
    const pts = [[sd * 8, y0], ...P];
    cel(B.map(limb(pts, pts.map((_, k) => 14 - k * 3.6))), BARK, BARKS, id + 12 + i, { sh: 2, lw: 2.2 });
    const e = P[P.length - 1];
    for (let k = 0; k < 3; k++) cel(B.map(limb([e, [e[0] + sd * (10 + k * 6), e[1] - 14 + k * 9], [e[0] + sd * (18 + k * 8), e[1] - 24 + k * 14]], [3.4, 2.2, .8])), BARK, null, id + 20 + i * 3 + k, { lw: 1.4, j: .3 });   // dedos dos galhos
  });
  // o rosto na casca (a "cabeça" gira um pouco quando estala)
  const F = B.t(0, -128).r(tw * .22).t(tw * 6, 0);
  cel(F.map(circ(-9, -4, 6, 8, 10)), '#1a1612', null, id + 40, { lw: 1.8, j: .4 });
  cel(F.map(circ(10, -6, 5, 7, 10)), '#1a1612', null, id + 41, { lw: 1.8, j: .4 });
  cel(F.map([[-12, 16], [-4, 12], [6, 14], [13, 18], [4, 22], [-6, 21]]), '#1a1612', null, id + 42, { lw: 1.6, j: .4 });
  stroke(F.map([[-18, -16], [-6, -18], [0, -14]]), 1.6, id + 43, 'rgba(30,24,20,.7)'); stroke(F.map([[4, -16], [14, -19], [20, -14]]), 1.6, id + 44, 'rgba(30,24,20,.7)');
  if (tw > .05) for (let i = 0; i < 6; i++) stroke(B.map([[-24 + i * 9, -98], [-20 + i * 9 + tw * 8, -110]]), 1.6, id + 50 + i, 'rgba(20,16,12,.9)');   // a casca rachando
  return F;
}
function grama(x0, y0, w, h, col, id, n = 90) {
  for (let i = 0; i < n; i++) { const x = x0 + h2(id, i) * w, y = y0 + h2(id + 1, i) * h, l = 6 + h2(id + 2, i) * 10; stroke([[x, y], [x + (h2(id + 3, i) - .5) * 6, y - l]], 1.1, id + 10 + (i % 40), col, .4); }
}
// o menino de pijama, de costas, andando dormindo
function meninoCostas(B, d, id = 2100) {
  const walk = d * .14;
  [-1, 1].forEach((sd, i) => { const sw = Math.sin(walk) * sd; cel(B.map(limb([[sd * 7, -34], [sd * 7 + sw * 4, -16], [sd * 8 + sw * 6, 2]], [9, 8, 7])), '#8aa0b8', '#6a7e96', id + i, { lw: 1.8 }); });
  cel(B.map(dn([[-17, -80], [17, -80], [18, -32], [-18, -32]], 6)), '#8aa0b8', '#6a7e96', id + 2, { sh: 3 });
  [-1, 1].forEach((sd, i) => cel(B.map(limb([[sd * 16, -76], [sd * 19, -54], [sd * 18, -36]], [7, 6, 5])), '#8aa0b8', '#6a7e96', id + 3 + i, { lw: 1.6 }));   // braços largados
  cel(B.map(circ(0, -94, 12, 14, 12)), '#241a14', '#120d0a', id + 5, { sh: 2 });
}

/* ---------- cenários da casa 2 ---------- */
// 1) o cerrado: a casa de adobe, a varanda; o seu Joaquim e o Bento (de dia) / o Joaquim gritando na porta (de noite)
function drawCerrado(d, f, o, pass) {
  d += OFF(o);
  const night = !!o.night;
  if (pass === 'base') {
    rect(-80, -80, 700, 260, night ? '#141a26' : '#b8c4cc');
    cel(dn([[-80, 150], [620, 140], [620, 480], [-80, 480]], 16), night ? '#3a3424' : '#c8b46a', night ? '#2a2618' : '#a8944e', 2200, { sh: 4 });
    grama(-80, 160, 700, 300, night ? 'rgba(90,80,50,.6)' : 'rgba(150,120,50,.55)', 2201, 160);
    // árvores tortas do cerrado
    [[40, 150, .8], [500, 146, 1], [580, 160, .7]].forEach(([x, y, s], i) => { const T2 = new M().t(x, y).s(s); cel(T2.map(limb([[0, 0], [6, -30], [-8, -60], [4, -86]], [9, 8, 6, 4])), '#5a4a3a', null, 2210 + i, { lw: 1.8 }); cel(T2.map(circ(0, -92, 34, 18, 12)), night ? '#1e2a1a' : '#6f8a4c', night ? '#141e12' : '#53693a', 2215 + i, { sh: 3 }); });
    // a casa de adobe
    cel(dn([[120, 80], [460, 80], [460, 330], [120, 330]], 14), night ? '#5a4636' : '#c9a27a', night ? '#463628' : '#a8825c', 2220, { sh: 5 });
    for (let i = 0; i < 20; i++) { c.fillStyle = 'rgba(90,60,40,.12)'; c.beginPath(); c.ellipse(130 + h2(i, 4) * 320, 90 + h2(i, 5) * 230, 14, 5, 0, 0, 7); c.fill(); }
    telhas(90, 20, 400, 64, 2230);
    cel(dn([[100, 84], [480, 84], [480, 96], [100, 96]], 10), '#5a3e2c', null, 2240, { lw: 1.8 });   // beiral da varanda
    [130, 460].forEach((x, i) => cel(dn([[x - 6, 96], [x + 6, 96], [x + 6, 330], [x - 6, 330]], 8), '#6a4a34', '#4e3626', 2241 + i, { sh: 2 }));
    cel(dn([[250, 150], [340, 150], [340, 330], [250, 330]], 10), '#2a1e16', null, 2243, { lw: 2.6 });   // porta aberta (escuro)
    cel(dn([[160, 160], [220, 160], [220, 230], [160, 230]], 8), '#3e5a7a', '#2c4258', 2244, { sh: 2 });   // janela
    rect(-80, 328, 700, 6, '#5a4434');
    if (!o.wide) {
      if (night) { bust(new M().t(296, 290).s(.95), Object.assign({}, JOAQUIM, { d, talk: talkingIn(d, JOQ_TALK), eye: 1.25, brow: 2, look: .4 }), 2300); chapeu(new M().t(296, 290).s(.95), 2340); }
      else {
        bust(new M().t(285, 300).s(1.05), Object.assign({}, JOAQUIM, { d, talk: talkingIn(d, JOQ_TALK), look: -.4, lookY: .1 }), 2300); chapeu(new M().t(285, 300).s(1.05), 2340);
        bust(new M().t(370, 330).s(.72), Object.assign({}, BENTO, { d, look: -.8 }), 2350);
      }
    }
  } else if (pass === 'light') {
    if (night) litW(296, 220, 260, 'rgba(255,190,120,.5)'); else litW(300, -60, 600, 'rgba(255,240,210,.25)');
  } else if (night) { const p = new M().t(214, 196); chama(p.s(.5), f, .7); }
}

// 2) o quintal: tudo verde, menos o pé de pequi seco; de noite, a trilha de grama seca e o menino andando
function drawQuintal(d, f, o, pass) {
  d += OFF(o);
  const t = d / FPS, night = !!o.night, morning = !!o.morning, dusk = !!o.dusk;
  const bw = o.boy ? BOYW(d) : 0, trail = morning ? 1 : o.trail ? Math.max(o.trail0 || 0, bw) : 0;
  if (pass === 'base') {
    rect(-80, -80, 700, 300, night ? '#0e1420' : dusk ? '#c89a6a' : morning ? '#d8d6c4' : '#a8c0cc');
    cel(dn([[-80, 210], [620, 200], [620, 480], [-80, 480]], 16), night ? '#26301e' : '#5f7d3c', night ? '#1c2416' : '#4a6430', 2400, { sh: 4 });
    // árvores verdes em volta (bananeira, mangueira)
    [[40, 210, 1.2], [140, 200, .8], [470, 205, 1.1], [560, 212, .9]].forEach(([x, y, s], i) => { const T2 = new M().t(x, y).s(s); cel(T2.map(limb([[0, 0], [2, -50], [-2, -90]], [12, 10, 8])), '#4a3a2a', null, 2410 + i, { lw: 1.8 }); cel(T2.map(circ(0, -110, 50, 36, 14)), night ? '#16221a' : '#3e6a34', night ? '#0e180e' : '#2e5226', 2415 + i, { sh: 5 }); });
    // a trilha de grama seca (da árvore até a casa)
    if (trail > 0) {
      const y1 = lerp(300, 480, trail);
      c.save(); c.beginPath(); c.moveTo(286, 300); c.lineTo(314, 300); c.lineTo(lerp(314, 330, trail), y1); c.lineTo(lerp(286, 236, trail), y1); c.closePath(); c.fillStyle = night ? '#4a4128' : '#b09a5a'; c.fill(); c.restore();
      grama(250, 300, 70, (y1 - 300), night ? 'rgba(120,100,60,.6)' : 'rgba(150,120,60,.7)', 2430, 60);
    }
    grama(-80, 220, 700, 260, night ? 'rgba(60,80,50,.5)' : 'rgba(40,70,30,.5)', 2440, 140);
    const F = pequi(new M().t(300, 300).s(1), d, { turn: TURN(d) }, 2000);
    o._f = F;
    if (o.boy) { const k = bw, by = lerp(470, 318, k), bs = lerp(1.25, .62, k); meninoCostas(new M().t(lerp(262, 296, k), by).s(bs), d); }
    if (morning) { cel(dn([[-80, 440], [620, 440], [620, 480], [-80, 480]], 14), '#6a4a34', '#4e3626', 2460, { sh: 2 }); [120, 420].forEach((x, i) => cel(dn([[x - 8, 300], [x + 8, 300], [x + 8, 444], [x - 8, 444]], 8), '#6a4a34', '#4e3626', 2461 + i, { sh: 2 })); }   // o batente da porta, de dentro
  } else if (pass === 'light') {
    if (night) { litW(300, 200, 230, 'rgba(230,235,255,.28)'); litW(500, -100, 500, 'rgba(140,165,220,.22)'); }
    else if (dusk) litW(560, 120, 500, 'rgba(255,170,100,.35)');
    else litW(300, -60, 620, 'rgba(255,245,220,.25)');
  }
}

// 3) o tronco de perto: o rosto na casca (de noite, na lanterna; o.turn: estala e vira)
function drawTronco(d, f, o, pass) {
  d += OFF(o);
  const night = !!o.night;
  if (pass === 'base') {
    rect(-80, -80, 700, 560, night ? '#0a0c10' : '#8aa0ac');
    const F = pequi(new M().t(270, 560).s(2.6), d, { turn: o.turn ? TURN(d) : 0 }, 2500);
    o._f = F;
  } else if (pass === 'light') {
    if (night) { const j = Math.sin(d * .9) * 6 + Math.sin(d * 2.3) * 3; litW(270 + j, 200, 190, 'rgba(255,245,210,.7)'); }
    else litW(270, 0, 520, 'rgba(255,245,220,.25)');
  }
}

// 4) o rosto do Valdir na lanterna (o gancho)
function drawLanterna(d, f, o, pass) {
  d += OFF(o);
  if (pass === 'base') {
    rect(-80, -80, 700, 560, '#07080b');
    bust(new M().t(270, 300).s(2.1), Object.assign({}, VALDIR, { d, eye: 1.25, lookY: -.7, look: .3, brow: 3 }), 2600);
  } else if (pass === 'light') {
    litW(270, 420, 330, 'rgba(255,240,200,.75)');
  }
}

// 5) a cama do menino, vazia
function drawCamaVazia(d, f, o, pass) {
  d += OFF(o);
  if (pass === 'base') {
    rect(-80, -80, 700, 560, '#3a3430');
    cel(dn([[380, 60], [470, 60], [470, 170], [380, 170]], 8), '#1a2232', null, 2700, { lw: 2.6 }); stroke([[425, 62], [425, 168]], 2, 2701);
    cel(dn([[60, 250], [420, 250], [420, 330], [60, 330]], 12), '#6a4a34', '#4e3626', 2702, { sh: 4 });
    cel(dn([[70, 228], [160, 228], [160, 256], [70, 256]], 8), '#e0dcd2', '#b8b2a6', 2703, { sh: 3 });                         // travesseiro
    cel(dn([[170, 236], [320, 230], [440, 300], [400, 380], [300, 350], [190, 262]], 10), '#7a8a6a', '#5a6a4c', 2704, { sh: 5 });   // lençol jogado pro chão
    cel(dn([[480, 40], [560, 30], [560, 420], [480, 400]], 10), '#120e0c', null, 2705, { lw: 2.4 });                          // porta aberta pro escuro
  } else if (pass === 'light') litW(425, 115, 280, 'rgba(150,175,230,.35)');
}

// 6) a mão do Valdir agarrando o braço do menino (a grama secando em volta)
function drawAgarra(d, f, o, pass) {
  d += OFF(o);
  const p = PULL(d), tr = Math.sin(d * 2.4) * 1.2;
  if (pass === 'base') {
    rect(-80, -80, 700, 560, '#1c2216');
    for (let i = 0; i < 70; i++) { const x = -60 + h2(i, 1) * 660, y = 200 + h2(i, 2) * 260, dry = x > 200 ? 1 : 0; stroke([[x, y], [x + (h2(i, 3) - .5) * 10, y - 30 - h2(i, 4) * 30]], 2, 2800 + (i % 50), dry ? 'rgba(150,130,80,.8)' : 'rgba(70,100,50,.8)', .4); }
    const ax = lerp(-20, -60, p);
    cel(limb([[ax - 120, 150], [ax + 40, 170], [ax + 150, 180]], [36, 30, 26]), '#8aa0b8', '#6a7e96', 2850, { sh: 4 });              // manga do pijama
    cel(limb([[ax + 150, 180], [ax + 250, 186], [ax + 330, 190]], [22, 19, 16]), BENTO.skin, BENTO.skinSh, 2851, { sh: 3 });        // bracinho
    const hx = ax + 230 + tr, hy = 186;
    cel(limb([[hx + 260, 40], [hx + 120, 120], [hx + 30, 160]], [64, 56, 48]), '#9fb6c8', '#7d93a6', 2852, { sh: 5 });                 // braço do Valdir
    cel(dn([[hx - 40, 150], [hx + 50, 140], [hx + 60, 210], [hx - 20, 226], [hx - 54, 196]], 8), PELE, PELESH, 2853, { sh: 4 });
    for (let i = 0; i < 4; i++) cel(limb([[hx - 30 + i * 22, 214], [hx - 34 + i * 22, 236], [hx - 30 + i * 22, 250]], [14, 12, 10]), PELE, PELESH, 2854 + i, { lw: 2 });   // dedos fechando
  } else if (pass === 'light') litW(300, 180, 280, 'rgba(255,240,200,.55)');
}

const ENVS = { ficha: drawFicha, mapa: drawMapa, cerrado: drawCerrado, quintal: drawQuintal, tronco: drawTronco, lanterna: drawLanterna, camaVazia: drawCamaVazia, agarra: drawAgarra };
const S = (a, b, env, cam, o = {}) => ({ a: sec(a), b: sec(b), env, cam, o });
const D1 = 'JUN 22 1991', D2 = 'JUN 23 1991';
const SHOTS = window.__TEASER ? [
  S(0, 2.0, 'tronco', [1.0, 270, 230, 1.15, 270, 225], { night: 1, hook: 1, clock: 2 * 60 + 51, date: D2 }),
  S(2.0, 5.0, 'cerrado', [1.9, 290, 230, 2.1, 290, 225], { day: 1, clock: 16 * 60 + 40, date: D1, off: 18.1 }),
  S(5.0, 8.0, 'quintal', [1.2, 290, 300, 1.35, 295, 280], { night: 1, boy: 1, trail: 1, clock: 2 * 60 + 47, date: D2, off: 36.5 }),
  S(8.0, 10.0, 'agarra', [1.0, 270, 200, 1.1, 270, 200], { night: 1, clock: 2 * 60 + 49, date: D2, off: 41.2 }),
  S(10.0, 12.5, 'tronco', [1.5, 270, 230, 1.75, 270, 225], { night: 1, turn: 1, clock: 2 * 60 + 49, date: D2, off: 42.0 }),
  S(12.5, 15.0, 'tronco', [1.0, 270, 230, 1.0, 270, 230], { night: 1, promo: 1, noosd: 1, off: 42.0 }),
] : [
  S(0, 1.4, 'tronco', [1.0, 270, 230, 1.15, 270, 225], { night: 1, hook: 1, clock: 2 * 60 + 51, date: D2 }),
  S(1.4, 3.0, 'lanterna', [1.0, 270, 200, 1.12, 270, 195], { night: 1, hook: 1, clock: 2 * 60 + 51, date: D2 }),
  S(3.0, 6.0, 'cerrado', [1.0, 270, 200, 1.1, 280, 205], { day: 1, wide: 1, clock: 16 * 60 + 38, date: D1 }),
  S(6.0, 9.0, 'cerrado', [1.35, 300, 230, 1.5, 300, 235], { day: 1, clock: 16 * 60 + 39, date: D1 }),
  S(9.0, 12.0, 'cerrado', [2.0, 290, 225, 2.25, 290, 222], { day: 1, clock: 16 * 60 + 39, date: D1 }),
  S(12.0, 14.6, 'ficha', [1.3, 270, 170, 1.45, 270, 175], { day: 1, t0: 12.0, dur: 1.4, clock: 16 * 60 + 40, date: D1 }),
  S(14.6, 17.2, 'quintal', [1.0, 270, 210, 1.12, 290, 200], { day: 1, clock: 16 * 60 + 52, date: D1 }),
  S(17.2, 20.0, 'tronco', [1.0, 270, 260, 1.2, 270, 240], { day: 1, clock: 16 * 60 + 53, date: D1 }),
  S(20.0, 22.4, 'cerrado', [1.9, 290, 230, 2.1, 290, 225], { day: 1, clock: 16 * 60 + 55, date: D1 }),
  S(22.4, 25.0, 'cerrado', [2.7, 285, 215, 3.0, 285, 212], { day: 1, clock: 16 * 60 + 55, date: D1 }),
  S(25.0, 28.0, 'quintal', [1.1, 300, 200, 1.5, 300, 190], { dusk: 1, clock: 18 * 60 + 2, date: D1 }),
  S(28.0, 31.0, 'tronco', [1.0, 270, 240, 1.12, 270, 232], { night: 1, cta: 1, clock: 22 * 60 + 14, date: D1 }),
  S(31.0, 34.2, 'quintal', [1.0, 270, 210, 1.08, 280, 215], { night: 1, trail: 1, trail0: .15, clock: 2 * 60 + 40, date: D2 }),
  S(34.2, 37.5, 'tronco', [1.6, 270, 225, 1.9, 270, 222], { night: 1, clock: 2 * 60 + 41, date: D2 }),
  S(37.5, 40.5, 'camaVazia', [1.0, 270, 205, 1.12, 260, 215], { clock: 2 * 60 + 44, date: D2 }),
  S(40.5, 43.5, 'quintal', [1.05, 280, 260, 1.15, 285, 250], { night: 1, boy: 1, trail: 1, clock: 2 * 60 + 46, date: D2 }),
  S(43.5, 46.5, 'quintal', [1.5, 295, 280, 1.8, 298, 262], { night: 1, boy: 1, trail: 1, clock: 2 * 60 + 47, date: D2 }),
  S(46.5, 49.0, 'cerrado', [1.9, 296, 220, 2.1, 296, 215], { night: 1, clock: 2 * 60 + 48, date: D2 }),
  S(49.0, 52.0, 'agarra', [1.0, 270, 200, 1.1, 270, 200], { night: 1, clock: 2 * 60 + 48, date: D2 }),
  S(52.0, 54.6, 'tronco', [1.5, 270, 230, 1.75, 270, 225], { night: 1, turn: 1, glitch: 1, clock: 2 * 60 + 49, date: D2 }),
  S(54.6, 57.6, 'quintal', [1.0, 270, 260, 1.1, 275, 280], { day: 1, morning: 1, clock: 6 * 60 + 12, date: D2 }),
  S(57.6, 66.4, 'ficha', [1.3, 270, 200, 2.4, 230, 262], { day: 1, vald: 1, t0: 61.6, clock: 6 * 60 + 15, date: D2 }),
  S(66.4, 70.0, 'mapa', [1.0, 270, 205, 1.05, 260, 200], { day: 1, sat: .1, noosd: 1, teaser: 1 }),
];
const shotAt = t => SHOTS.find(s => t >= s.a && t < s.b) || SHOTS[SHOTS.length - 1];
const TAPE_ON = t => false;
