/* ============================================================
   PRÉDIO 42 · APARTAMENTO 43 · PARTE 1 — narrado em "você"; o último minuto antes das 3h17
   (colado depois de quem.js e celia.js: usa drawPessoa, drawOlhoC)
   ============================================================ */
const s43 = x => Math.max(0, Math.min(1, x));
const CLK0 = 3.0, CLK1 = 62.0;                         // o relógio vai de 3:16:00 (aos 3 s) a 3:17:00 (aos 62 s)
const clockSecs = t => Math.floor(s43((t - CLK0) / (CLK1 - CLK0)) * 60);
const DARK43 = d => d >= sec(CLK1);                    // às 3:17 a luz apaga
const ROBE = { coat: '#8a2030', coatSh: '#5e1420', skin: '#cbb3a2', skinSh: '#a8907e', hair: '#b8b4ac', legs: '#5a4c58', dress: true, bun: true, back: true, h: .93 };

// a falsa Célia no corredor, de costas, na frente da porta 43 (lado esquerdo, lá no fundo)
function apto43Extra(d, pass) {
  if (pass !== 'base' && pass !== 'glow') return;
  const t = d / FPS;
  if (t < 34) return;
  const near = s43((t - 52) / 6);
  drawPessoa(lerp(-.72, -.82, near), lerp(2.12, 2.1, near), Object.assign({}, ROBE, pass === 'glow' ? { coat: '#9c1c2c', coatSh: '#6e1220', alpha: .9 } : {}, { walk: Math.sin(t * .7) * .15 }), 300);
}

// 1) o bilhete: desliza por baixo da porta; de perto (frente e verso)
const SLIDE43 = track([[0, 0], [sec(0.15), 0], [sec(1.2), 1, 'o'], [L, 1]]);
const FLIP43 = d => { const t = d / FPS; return t < 11.0 ? 0 : s43((t - 11.0) / .5); };
function drawBilhete(d, f, o, pass) {
  const t = d / FPS;
  if (o.slide) {
    if (pass === 'base') {
      rect(-80, -80, 700, 560, '#3a2f26');
      cel(dense([[-80, -80], [620, -80], [620, 300], [-80, 300]], 20), '#6e5a48', '#56463a', 3000, { sh: 6 });   // a porta, de dentro
      rect(-80, 300, 700, 8, '#1a1210');                                                                     // a fresta
      cel(dense([[-80, 308], [620, 308], [620, 480], [-80, 480]], 20), '#7a6450', '#5e4c3c', 3001, { sh: 3 });   // taco do chão
      for (let i = 0; i < 9; i++) stroke([[-80 + i * 90, 308], [-60 + i * 90, 480]], 1, 3002 + i, 'rgba(40,28,20,.4)', .3);
      const k = SLIDE43(d), y = lerp(300, 400, E.o(k)), x = lerp(250, 220, k);
      c.save(); c.translate(x, y); c.rotate(lerp(0, -.12, k));
      cel(dense([[-70, -10], [70, -10], [74, 40], [-66, 44]], 10), '#e8e2d2', '#c8c0aa', 3010, { sh: 2, lw: 2 });
      for (let i = 0; i < 3; i++) stroke([[-50, 4 + i * 11], [40 - i * 12, 3 + i * 11]], 1.6, 3011 + i, 'rgba(40,40,60,.55)', .6);
      c.restore();
      [[ -20, 474], [80, 476]].forEach(([px, py], i) => cel(circ(px + 180, py, 46, 16, 12), '#2c2a30', '#1c1a20', 3020 + i, { sh: 3 }));   // os seus chinelos
    } else if (pass === 'light') {
      const p = [270, 300], rr = 320; const rg = c.createRadialGradient(p[0], p[1], 0, p[0], p[1], rr);
      rg.addColorStop(0, 'rgba(255,230,180,.25)'); rg.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = rg; c.fillRect(-140, -160, 820, 730);
    } else { c.save(); c.globalCompositeOperation = 'lighter'; c.fillStyle = 'rgba(255,235,190,.55)'; c.fillRect(-80, 300, 700, 5); c.restore(); }
    return;
  }
  // de perto, na mão
  const k = FLIP43(d), back = k > .5, sx = Math.max(.04, Math.abs(Math.cos(k * Math.PI)));
  const P = new M().t(270 + Math.sin(t * 2.3) * 2.5, 200 + Math.sin(t * 3.1) * 2).r(-.04 + k * .06 + Math.sin(t * 1.7) * .015).s(sx * 1.05, 1.05);
  if (pass === 'base') {
    rect(-80, -80, 700, 560, '#2c2622');
    cel(P.map(dense([[-170, -110], [170, -110], [176, 120], [-166, 126]], 12)), back ? '#ddd6c4' : '#e8e2d2', '#c8c0aa', 3030, { sh: 3, lw: 2.4 });
    [-1, 1].forEach((sd, i) => { const hp = P.p(sd * 170, 30); cel(circ(hp[0] + sd * 10, hp[1], 30, 40, 12), '#c9967a', '#a3735c', 3031 + i, { sh: 3 }); });
  } else if (pass === 'light') {
    const p = [200, 40], rr = 420; const rg = c.createRadialGradient(p[0], p[1], 0, p[0], p[1], rr);
    rg.addColorStop(0, 'rgba(255,225,170,.35)'); rg.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = rg; c.fillRect(-140, -160, 820, 730);
  } else if (sx > .15) {
    c.save(); const m = P; c.setTransform(c.getTransform().multiply(new DOMMatrix([m.a, m.b, m.c, m.d, m.e, m.f])));
    const W = (s, y, size, col = '#1e2436') => txt(s, 0, y, size, '"Permanent Marker", cursive', col);
    if (!back) { W('3:17.', -60, 40, '#8e1a1a'); W('NÃO ABRA.', -8, 34); W('NEM PRA GENTE.', 38, 26); W('— 44', 84, 22, '#3a3a48'); }
    else { W('ELE BATE 3 VEZES.', -30, 26); W('DEPOIS CHAMA', 18, 26); W('SEU NOME.', 58, 30, '#8e1a1a'); }
    c.restore();
  }
}

// 2) o apartamento novo: caixas, lâmpada pelada no fio, a porta com corrente
function drawQuarto43(d, f, o, pass) {
  const t = d / FPS, sw = Math.sin(t * 1.3) * 5;
  if (pass === 'base') {
    rect(-80, -80, 700, 560, '#8a8478');
    cel(dense([[-80, 330], [620, 330], [620, 480], [-80, 480]], 20), '#6a5440', '#52402f', 3100, { sh: 3 });
    cel(dense([[330, 40], [470, 40], [470, 332], [330, 332]], 12), '#6e5a48', '#56463a', 3101, { sh: 5 });   // a porta
    cel(circ(455, 200, 8, 8, 8), '#c8ad6a', '#8f7a45', 3102, { lw: 1.8 });
    for (let i = 0; i < 7; i++) { const k = i / 6; cel(circ(lerp(470, 430, k), 150 + Math.sin(k * Math.PI) * 18, 5, 3.4, 6), '#c8ad6a', null, 3103 + i, { lw: 1 }); }   // corrente
    cel(circ(400, 78, 4, 4, 6), '#c8ad6a', null, 3111, { lw: 1.2 });                                         // olho mágico
    // caixas de mudança
    [[30, 250, 120, 84], [60, 180, 90, 72], [170, 270, 100, 64], [520, 270, 110, 64]].forEach(([x, y, w, h], i) => {
      cel(dense([[x, y], [x + w, y], [x + w, y + h], [x, y + h]], 10), '#b8956a', '#957550', 3120 + i, { sh: 4 });
      stroke([[x, y + 10], [x + w, y + 10]], 3, 3130 + i, 'rgba(200,190,150,.8)', .3);
    });
    txt('COZINHA', 105, 300, 14, '"Permanent Marker", cursive', '#3a2a1e'); txt('43', 210, 306, 16, '"Permanent Marker", cursive', '#3a2a1e');
    stroke([[270, -80], [270 + sw * .3, 40]], 1.6, 3140);                                                    // fio da lâmpada
    cel(circ(270 + sw * .3, 52, 10, 13, 10), '#f0ead8', null, 3141, { lw: 1.6 });
  } else if (pass === 'light') {
    const p = [270 + sw * .3, 52], rr = 420, I = h2(d, 51) < .06 ? .4 : 1; const rg = c.createRadialGradient(p[0], p[1], 0, p[0], p[1], rr);
    rg.addColorStop(0, `rgba(255,236,190,${.55 * I})`); rg.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = rg; c.fillRect(-140, -160, 820, 730);
  } else { c.save(); c.globalCompositeOperation = 'lighter'; const p = [270 + sw * .3, 52]; const rg = c.createRadialGradient(p[0], p[1], 0, p[0], p[1], 40); rg.addColorStop(0, 'rgba(255,240,200,.9)'); rg.addColorStop(1, 'rgba(255,240,200,0)'); c.fillStyle = rg; c.fillRect(p[0] - 40, p[1] - 40, 80, 80); c.restore(); }
}

// 3) a sua porta por dentro: as batidas, a corrente pulando, a poeira
function drawPorta43(d, f, o, pass) {
  const ka = KF2.reduce((s, k) => { const x = (d - k) / FPS; return s + (x >= 0 && x < .3 ? Math.exp(-x * 14) : 0); }, 0), sh = ka * 6;
  if (pass === 'base') {
    rect(-140, -160, 820, 730, '#3a2f26');
    c.save(); c.translate(270, 210); c.scale(1 + ka * .02, 1 + ka * .02); c.translate(-270 + sh * (f % 2 ? 1 : -1), -210);
    cel(box(110, -40, 320, 520, 4), WOOD, WOODSH, 1, { lw: 3.6, sh: 10 }); woodGrain(120, -30, 300, 500, 700, 16);
    cel(box(140, 10, 260, 170, 6), '#76614c', '#5e4d3c', 2, { lw: 2.6 }); cel(box(140, 220, 260, 220, 6), '#76614c', '#5e4d3c', 3, { lw: 2.6 });
    cel(circ(270, 60, 12, 12, 10), BRASS, BRASSSH, 4, { lw: 2.4 }); c.fillStyle = '#071008'; c.beginPath(); c.arc(270, 60, 6, 0, 7); c.fill();
    cel(box(392, 120, 26, 54, 3), BRASS, BRASSSH, 5, { lw: 2.2 }); cel(box(470, 122, 50, 18, 3), BRASS, BRASSSH, 6, { lw: 2.2 });
    const sw = Math.sin(d * .7) * 4 + ka * 22 * Math.sin(d * 2.5);
    for (let i = 0; i < 9; i++) { const k = i / 8, x = lerp(404, 480, k), y = 146 + Math.sin(k * Math.PI) * (30 + sw); cel(circ(x, y, 7, 4.5, 8, k * 3 + i), '#c8ad6a', '#8f7a45', 10 + i, { lw: 1.6 }); }
    cel(box(330, 230, 60, 22, 10), '#c8ad6a', '#8f7a45', 20, { lw: 2.4, sh: 4 });
    c.restore();
    KF2.forEach((k, j) => { const x = (d - k) / FPS; if (x < 0 || x > 1.4) return; for (let i = 0; i < 14; i++) { const px = 130 + h2(j, i) * 280, py = -40 + x * x * 260 * (.6 + h2(i, j + 9)) + h2(i, 3) * 20; c.fillStyle = `rgba(200,190,160,${.5 * (1 - x / 1.4)})`; c.fillRect(px, py, 2, 2); } });
  } else if (pass === 'light') {
    const gr = c.createRadialGradient(-60, 260, 10, -60, 260, 520); gr.addColorStop(0, 'rgba(255,220,160,.5)'); gr.addColorStop(1, 'rgba(0,0,0,0)');
    c.fillStyle = gr; c.fillRect(-140, -160, 820, 730);
  } else {
    c.save(); c.globalCompositeOperation = 'lighter';
    c.globalCompositeOperation = 'source-over';
    const sw2 = Math.sin(d * .7) * 4 + ka * 22 * Math.sin(d * 2.5), sx2 = ka * 6 * (f % 2 ? 1 : -1);
    for (let i = 0; i < 9; i++) { const k = i / 8, x = lerp(404, 480, k) + sx2, y = 146 + Math.sin(k * Math.PI) * (30 + sw2); c.fillStyle = 'rgba(230,180,70,.9)'; c.beginPath(); c.ellipse(x, y, 7, 4.5, k * 3 + i, 0, 7); c.fill(); }
    c.globalCompositeOperation = 'lighter';
    c.fillStyle = `rgba(255,236,190,${.6 + ka * .3})`; c.fillRect(120, 476, 300, 5);
    if (d / FPS >= 34) { c.fillStyle = '#050407'; [[218, 246], [292, 320]].forEach(([a, b]) => { c.globalCompositeOperation = 'source-over'; c.fillRect(a, 474, b - a, 8); }); }   // os pés de alguém do lado de fora
    c.restore();
  }
}

// 4) pelo olho mágico do 43: a senhora de robe, de costas, colada na porta; a lente vira pro 44
function drawLente43(d, f, o, pass) {
  const t = d / FPS, R0 = 196, pan = o.pan ? E.io(s43((t - o.pan) / 1.2)) : 0, lean = o.lean ? s43((t - o.lean) / 2) : 0;
  if (pass === 'base') rect(-140, -160, 820, 730, '#090807');
  c.save(); c.beginPath(); c.arc(270, 200, R0, 0, 7); c.clip();
  c.translate(270, 200); c.scale(1.2, 1.2); c.translate(-270 - pan * 260, -200);
  if (pass === 'base') {
    rect(-200, -100, 1100, 520, '#75786b');                                                       // parede da frente
    rect(-200, 330, 1100, 120, '#585b50');
    cel(box(160, 40, 160, 292, 4), '#5a4434', '#46352a', 3200, { sh: 4 });                       // porta 45, em frente
    txt('45', 240, 76, 22, 'VT323, monospace', '#d8c890');
    cel(box(560, 40, 160, 292, 4), '#5a4434', '#46352a', 3201, { sh: 4 });                       // a porta 44, à direita
    txt('44', 640, 76, 22, 'VT323, monospace', '#d8c890');
    cel(circ(640, 120, 10, 10, 10), BRASS, BRASSSH, 3202, { lw: 2 }); c.fillStyle = '#060806'; c.beginPath(); c.arc(640, 120, 5, 0, 7); c.fill();
    // a senhora de robe, de costas, bem perto da lente
    if (!o.empty) {
      const W = new M().t(270 + Math.sin(t * .6) * 2, 470 - lean * 10).s(1 + lean * .25);
      cel(W.map(dense([[-120, 0], [-100, -230], [-60, -280], [60, -280], [100, -230], [120, 0]], 14)), '#8a2030', '#5e1420', 3210, { sh: 8 });   // robe
      cel(W.map(circ(0, -330, 62, 70, 16)), '#b8b4ac', '#96928a', 3211, { sh: 6 });                                                                // cabeça (cabelo grisalho)
      cel(W.map(circ(0, -392, 30, 24, 12)), '#b8b4ac', '#96928a', 3212, { sh: 3 });                                                                // coque
      for (let i = 0; i < 14; i++) stroke(W.map([[-50 + i * 7, -380], [-56 + i * 8, -280]]), 1, 3213 + i, 'rgba(90,86,80,.5)', .4);
    }
  }
  c.restore();
  if (pass === 'base') {
    const gr = c.createRadialGradient(270, 200, R0 * .55, 270, 200, R0); gr.addColorStop(0, 'rgba(0,0,0,0)'); gr.addColorStop(1, 'rgba(0,0,0,.85)');
    c.fillStyle = gr; c.beginPath(); c.arc(270, 200, R0, 0, 7); c.fill();
    c.lineWidth = 10; c.strokeStyle = '#000'; c.beginPath(); c.arc(270, 200, R0, 0, 7); c.stroke();
  } else if (pass === 'light') {
    const p = [270, -40], rr = 420; const rg = c.createRadialGradient(p[0], p[1], 0, p[0], p[1], rr);
    rg.addColorStop(0, `rgba(230,240,210,${.3 * bulbI(d)})`); rg.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = rg; c.fillRect(-140, -160, 820, 730);
  } else {
    c.save(); c.globalCompositeOperation = 'lighter';
    if (pan > .5) { const x = 270 + (640 - 270 - pan * 260) * 1.2, y = 200 + (120 - 200) * 1.2; const rg = c.createRadialGradient(x, y, 0, x, y, 16); rg.addColorStop(0, 'rgba(255,250,220,.95)'); rg.addColorStop(1, 'rgba(255,250,220,0)'); c.fillStyle = rg; c.fillRect(x - 16, y - 16, 32, 32); }   // o olho dela, brilhando atrás do 44
    c.fillStyle = 'rgba(255,255,255,.1)'; c.beginPath(); c.ellipse(200, 110, 70, 24, -.6, 0, 7); c.fill();
    c.restore();
    if (!o.empty) {   // o robe vermelho, por cima do cinza
      c.save(); c.beginPath(); c.arc(270, 200, R0 - 6, 0, 7); c.clip(); c.translate(270, 200); c.scale(1.2, 1.2); c.translate(-270 - pan * 260, -200);
      const W = new M().t(270 + Math.sin(t * .6) * 2, 470 - lean * 10).s(1 + lean * .25); c.globalAlpha = .55;
      cel(W.map(dense([[-120, 0], [-100, -230], [-60, -280], [60, -280], [100, -230], [120, 0]], 14)), '#a01c2e', '#6e1220', 3290, { sh: 8, ink: false });
      c.restore();
    }
  }
}

// 5) 3:17: escuro; a maçaneta gira — do lado de dentro
const KNOB43 = track([[0, 0], [sec(62.6), 0], [sec(63.6), .7, 'io'], [L, .7]]);
function drawTrinco(d, f, o, pass) {
  const k = KNOB43(d);
  if (pass === 'base') {
    rect(-140, -160, 820, 730, '#0c0a0c');
    cel(box(110, -40, 320, 520, 4), '#2a2420', '#1c1814', 3300, { lw: 2.4, sh: 6 });
    c.save(); c.translate(360, 241); c.rotate(-k);
    cel(box(-30, -11, 60, 22, 10), '#5a4e32', '#3e3622', 3301, { lw: 2.2, sh: 3 });
    c.restore();
    cel(circ(360, 241, 12, 12, 10), '#4a4028', null, 3302, { lw: 1.8 });
  } else if (pass === 'glow') {
    c.save(); c.translate(360, 241); c.rotate(-k); c.fillStyle = 'rgba(200,150,60,.85)'; c.beginPath(); c.roundRect(-30, -11, 60, 22, 10); c.fill(); c.restore();
    c.save(); c.globalCompositeOperation = 'lighter'; c.fillStyle = 'rgba(255,200,120,.18)'; c.beginPath(); c.ellipse(350, 236, 60, 26, -k, 0, 7); c.fill(); c.restore();   // um fio de luz da rua no metal
  }
}
function drawCard43(d, f, o, pass) { if (pass === 'base') rect(-140, -160, 820, 730, '#050405'); }

ENVS.bilhete = drawBilhete; ENVS.quarto43 = drawQuarto43; ENVS.porta43 = drawPorta43; ENVS.lente43 = drawLente43; ENVS.trinco = drawTrinco; ENVS.card43 = drawCard43;

// HUD por cima de tudo: o relógio em tempo real, o selo PARTE 1 e o cartão final
function hud43(g, t) {
  const ts = t / FPS, shot = shotAt(t);
  g.save(); g.setTransform(R, 0, 0, R, 0, 0); g.textBaseline = 'middle'; g.lineJoin = 'round';
  const T2 = (s, x, y, size, col, font = 'Bungee, "Arial Black", Impact, sans-serif', al = 'center') => { g.font = `${size}px ${font}`; g.textAlign = al; g.lineWidth = size * .26; g.strokeStyle = '#000'; g.strokeText(s, x, y); g.fillStyle = col; g.fillText(s, x, y); };
  // selo PARTE 1
  if (shot.env !== 'card43') { g.fillStyle = '#ff2a3d'; g.beginPath(); g.roundRect(WIN.x + WIN.w - 154, WIN.y + 46, 96, 28, 6); g.fill(); T2('PARTE 1', WIN.x + WIN.w - 106, WIN.y + 60, 15, '#fff'); }
  // o relógio
  if (ts >= CLK0 - .2 && shot.env !== 'card43') {
    const sc = clockSecs(ts), last = sc >= 50, big = ts >= 58.5 && ts < 62.6;
    const s = sc >= 60 ? '3:17:00' : '3:16:' + String(sc).padStart(2, '0');
    const pulse = last ? 1 + .06 * Math.abs(Math.sin(ts * Math.PI)) : 1;
    if (big) { g.save(); g.translate(LW / 2, WIN.y + WIN.h / 2); g.scale(pulse, pulse); T2(s, 0, 0, 74, '#ff2a3d', 'VT323, monospace'); g.restore(); }
    else { g.save(); g.translate(LW / 2, WIN.y + 62); g.scale(pulse, pulse); T2(s, 0, 0, 34, last || sc >= 60 ? '#ff2a3d' : '#f4f4f4', 'VT323, monospace'); g.restore(); }
  }
  // cartão final
  if (shot.env === 'card43') {
    const a = Math.min(1, (t - shot.a) / 10);
    g.globalAlpha = a;
    T2('CONTINUA…', LW / 2, WIN.y + 110, 40, '#fff', 'Creepster, Bungee, Impact, sans-serif');
    T2('PARTE 2', LW / 2, WIN.y + 165, 52, '#ff2a3d', 'Creepster, Bungee, Impact, sans-serif');
    T2('VOCÊ ABRIRIA?', LW / 2, WIN.y + 260, 30, '#ffd23a');
    const s2 = 1 + .05 * Math.sin(ts * 3); g.save(); g.translate(LW / 2, WIN.y + 360); g.scale(s2, s2); g.fillStyle = '#ff2a3d'; g.beginPath(); g.roundRect(-150, -26, 300, 52, 14); g.fill(); g.restore();
    T2('SEGUE PRA NÃO PERDER', LW / 2, WIN.y + 361, 17, '#fff');
    g.globalAlpha = 1;
  }
  g.restore();
}

function motes43(t, f) {
  const ts = t / FPS; c.save(); c.globalCompositeOperation = 'lighter';
  for (let i = 0; i < 28; i++) { const x = WIN.x + ((h2(i, 1) * WIN.w + ts * (6 + h2(i, 2) * 10)) % WIN.w), y = WIN.y + ((h2(i, 3) * WIN.h + Math.sin(ts * .7 + i) * 14 - ts * (3 + h2(i, 4) * 5) + WIN.h * 4) % WIN.h), a = .12 + .2 * (.5 + .5 * Math.sin(ts * 1.3 + i * 2));
    c.fillStyle = `rgba(255,240,210,${a})`; c.beginPath(); c.arc(x, y, .8 + h2(i, 5) * 1.6, 0, 7); c.fill(); }
  c.restore();
}
