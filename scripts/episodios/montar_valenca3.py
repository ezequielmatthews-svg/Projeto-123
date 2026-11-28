# Os Valença · Parte Final: monta terror/valenca3.html (parte do mesmo valenca.html + cenas da Parte 2)
import re
src = open('scripts/episodios/montar_valenca2.py', encoding='utf-8').read()
exec(src[:src.index('a = s.index("const SHOTS = [")')])   # s: valenca.html com as cenas da Parte 2 (caixa, foto do Rafa)

rep("const FPS = 24, L = 1032;                     // 43 s", "const FPS = 24, L = 1200;                     // 50 s")
s = re.sub(r"const ONES = \[.*?\];.*\n", "const ONES = [[0, 40], [560, 660], [740, 800], [860, 900]];  // ele senta, o fogo, o sorriso, as batidas\n", s, count=1)
rep("const KNOCKS = [5.5, 6.08, 6.62];", "const KNOCKS = [35.9, 36.48, 37.02];")
rep("const AVO_TALK = [[11.1, 13.2]];", "const AVO_TALK = [[15.3, 21.0]];")
rep("const RAFA_TALK = [[33.8, 37.0]];", "const RAFA_TALK = [[0.5, 2.6], [28.8, 30.6]];")
a = s.index("const T = {"); b = s.index("};", a) + 2
s = s[:a] + """const T = {
  lookX:   track([[0,.25],[sec(12.5),.25],[sec(13.0),-1,'o'],[sec(15),-1],[sec(15.4),.25],[sec(27),.25],[sec(27.4),-1,'o'],[sec(34),-1],[sec(34.4),.95,'o'],[L,.95]]),
  lookY:   track([[0,.2],[L,.2]]),
  eye:     track([[0,1.25],[sec(28.6),1.25],[sec(28.9),1.6,'o'],[L,1.6]]),
  rafa:    track([[0,0],[sec(0.25),0],[sec(1.3),1,'o'],[sec(3),1],[sec(3.1),0],[sec(26.9),0],[sec(27.0),1],[L,1]]),
  fingers: track([[0,0],[L,0]]),
  shake:   d => knockAmp(d) * 7,
};
const OPENEYES = d => true;                                         // ele dorme de olhos abertos
const SMILE = d => d >= sec(28.6) && d < sec(31.5);
const GONE = d => d >= sec(31.5);
const DROP = d => Math.min(1, Math.max(0, (d - sec(31.7)) / sec(.9)));   // o cobertor escorregando""" + s[b:]
# o "Rafa": olhos sempre abertos, sorri, some (fica só o cobertor)
a = s.index("// Rafa, 19 anos, dormindo no sofá"); b = s.index("// Vô Augusto, na fita")
s = s[:a] + """// o "Rafa": dorme de olhos abertos; senta; sorri; some e deixa o cobertor escorregar
function drawRafa(d) {
  const aw = T.rafa(d);
  if (GONE(d)) {
    const k = E.i(DROP(d));
    cel([[50 + k * 20, 262 + k * 40], [190 + k * 10, 256 + k * 46], [198 + k * 10, 292 + k * 12], [52 + k * 20, 296 + k * 8]], '#56606e', '#3c4450', 431, { sh: 5 });
    return;
  }
  const HM = new M().t(48 + aw * 30, 250 - aw * 34).r(-.45 + aw * .45).s(.95);
  cel([[50, 262], [190, 256], [198, 292], [52, 296]], '#56606e', '#3c4450', 431, { sh: 5 });          // coberta
  if (aw > .3) cel(HM.map([[-22, 18], [22, 18], [30, 70], [-30, 70]]), '#6a7484', '#4a5260', 439, { sh: 3 });   // tronco quando senta
  cel(HM.map(circ(0, 0, 16, 18, 12)), SKIN, SKINSH, 432, { sh: 3 });
  cel(HM.map([[-17, -2], [-15, -14], [-6, -22], [2, -16], [8, -24], [12, -14], [18, -10], [16, 0], [8, -8], [-4, -10], [-12, -4]]), '#2e2622', '#1c1714', 433, { sh: 2 });
  [[-6, 1], [7, 1]].forEach(([x, y], i) => { cel(HM.map(circ(x, y, 4.2, 3.4, 8)), '#f4f1ea', null, 434 + i, { lw: 1.8, j: .2 }); const p = HM.p(x + .4, y + .3); c.fillStyle = INK; c.beginPath(); c.arc(p[0], p[1], 1.3, 0, 7); c.fill(); });
  const talk = talking(d, RAFA_TALK) ? Math.abs(Math.sin(d * .9)) : 0;
  if (SMILE(d) && talk < .3) stroke(HM.map([[-6, 9], [-2, 12.5], [2, 13], [6, 12.5], [9, 9]]), 1.8, 436);
  else if (talk > .3) cel(HM.map(circ(1, 11, 3, 1.4 + talk * 2, 8)), '#3a1418', null, 436, { lw: 1.6 });
  else stroke(HM.map([[-3, 10], [2, 11]]), 1.8, 436);
}
""" + s[b:]
# a foto: frente até 21 s, verso (PAGO. 1999.) depois
s = re.sub(r"const FLIP = d => \{.*?\};", "const FLIP = d => (d / FPS >= 21.0 ? 1 : 0);", s, count=1)
rep("const ENVS = { sala: drawSala, memoria: drawMemoria, armario: drawArmario, fita: drawFita, vcr: drawVCR, estudio: drawEstudio, foto: drawFoto, capacho: drawCapacho, fotoRafa: drawFotoRafa };", r"""// o recibo queimando: o isqueiro acende no canto e o fogo come a foto
function drawQueima(d, f, o, pass) {
  const t = d / FPS, k = Math.max(0, (t - 24.0) / 3.0), r = 30 + E.i(Math.min(1, k)) * 260;
  drawFotoRafa(d, f, o, pass);
  const ign = t >= 23.4;
  if (pass === 'base') {
    if (k > 0) {   // a parte queimada (preta, com borda irregular)
      c.save(); c.beginPath();
      for (let i = 0; i <= 40; i++) { const a = -Math.PI * .5 + i / 40 * Math.PI * .5 * 1.1 - .1, rr = r * (.85 + h2(i, 7) * .3); const x = 150 + Math.cos(a) * rr, y = 350 + Math.sin(a) * rr; i ? c.lineTo(x, y) : c.moveTo(x, y); }
      c.lineTo(150, 350); c.closePath(); c.fillStyle = '#16100c'; c.fill(); c.restore();
    }
    // a mão com o isqueiro
    const lx = 248 + Math.sin(d * 1.7) * 1.5, ly = 420;
    cel(circ(lx + 30, ly + 30, 34, 26, 12), SKIN, SKINSH, 760, { sh: 3 });
    cel(box(lx - 14, ly - 40, 28, 54, 5), '#b8322a', '#8a2018', 761, { sh: 2 });
    cel(box(lx - 12, ly - 50, 24, 12, 3), '#9a9aa2', null, 762, { lw: 1.8 });
  } else if (pass === 'light' && ign) {
    const p = toWin(180, 340), rr = (220 + k * 200) * CAM.z; const rg = c.createRadialGradient(p[0], p[1], 0, p[0], p[1], rr);
    rg.addColorStop(0, `rgba(255,170,80,${.35 + h2(f, 77) * .1})`); rg.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = rg; c.fillRect(WIN.x, WIN.y, WIN.w, WIN.h);
  } else if (pass === 'glow' && ign) {
    if (k > 0) { c.save(); c.beginPath(); for (let i = 0; i <= 40; i++) { const a = -Math.PI * .5 + i / 40 * Math.PI * .5 * 1.1 - .1, rr = r * (.85 + h2(i, 7) * .3); const x = 150 + Math.cos(a) * rr, y = 350 + Math.sin(a) * rr; i ? c.lineTo(x, y) : c.moveTo(x, y); } c.lineTo(150, 350); c.closePath(); c.fillStyle = '#120c0a'; c.fill(); c.restore(); }
    const fl = (x, y, s) => { c.fillStyle = '#ffb347'; c.beginPath(); c.moveTo(x, y - 16 * s); c.quadraticCurveTo(x + 7 * s, y - 2, x, y + 5 * s); c.quadraticCurveTo(x - 7 * s, y - 2, x, y - 16 * s); c.fill(); c.fillStyle = '#fff1c0'; c.beginPath(); c.ellipse(x, y, 2 * s, 5 * s, 0, 0, 7); c.fill(); };
    fl(248, 362, 1 + h2(f, 3) * .3);                                                       // chama do isqueiro
    if (k > 0) for (let i = 0; i < 14; i++) { const a = -Math.PI * .5 + i / 13 * Math.PI * .55 - .1, x = 150 + Math.cos(a) * r, y = 350 + Math.sin(a) * r; fl(x, y, .9 + h2(f + i, 5) * .9); }
    if (k > 0) { c.strokeStyle = 'rgba(255,140,40,.8)'; c.lineWidth = 3 * ZK; c.beginPath(); for (let i = 0; i <= 40; i++) { const a = -Math.PI * .5 + i / 40 * Math.PI * .55 - .1, rr = r * (.85 + h2(i, 7) * .3); const x = 150 + Math.cos(a) * rr, y = 350 + Math.sin(a) * rr; i ? c.lineTo(x, y) : c.moveTo(x, y); } c.stroke(); }
  }
}
// a porta por dentro: a maçaneta, a mão parada em cima, a luz por baixo com dois pezinhos
function drawMacaneta(d, f, o, pass) {
  const t = d / FPS, ka = knockAmp(d), tr = Math.sin(d * 2.1) * 1.4 + Math.sin(d * 3.3);
  if (pass === 'base') {
    rect(-60, -60, 660, 520, '#2a2226');
    cel(box(60, -60, 420, 520), '#6e5a48', '#56463a', 770, { sh: 6 });
    [[90, -40, 360, 190], [90, 170, 360, 200]].forEach(([x, y, w, h], i) => cel(box(x, y, w, h), '#6a5644', '#5a4838', 771 + i, { sh: 3, lw: 2 }));
    cel(box(360, 196, 60, 80, 6), '#b8a070', '#8a7450', 773, { sh: 3 });                                // espelho da fechadura
    cel(circ(390, 222, 18, 18, 12), '#c8ad6a', '#8f7a45', 774, { sh: 3 });                              // maçaneta
    // a mão do Tiago, parada em cima, tremendo
    const hx = 400 + tr, hy = 150 + tr * .6 - Math.min(1, Math.max(0, (t - 41.5) / 4)) * -30;
    cel([[hx - 40, hy - 30], [hx + 30, hy - 40], [hx + 60, hy + 10], [hx + 40, hy + 44], [hx - 30, hy + 40], [hx - 54, hy]], SKIN, SKINSH, 780, { sh: 4 });
    for (let i = 0; i < 4; i++) cel(limb([[hx - 24 + i * 18, hy + 34], [hx - 26 + i * 18, hy + 52], [hx - 28 + i * 18, hy + 62]], [12, 10, 8]), SKIN, SKINSH, 781 + i, { lw: 2.2 });
    cel(limb([[hx + 120, hy - 60], [hx + 50, hy - 10]], [44, 40]), '#3d4048', '#2a2c33', 786, { sh: 4 });  // manga
    rect(-60, 402, 660, 60, '#1a1416');
  } else if (pass === 'light') {
    const p = toWin(270, 405), rr = 300 * CAM.z; const rg = c.createRadialGradient(p[0], p[1], 0, p[0], p[1], rr);
    rg.addColorStop(0, 'rgba(255,215,154,.32)'); rg.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = rg; c.fillRect(WIN.x, WIN.y, WIN.w, WIN.h);
  } else {
    c.fillStyle = `rgba(255,215,154,${.85 + ka * .15})`; c.fillRect(70, 398, 400, 5);                    // a fresta de luz
    if (t >= 37.2) { c.fillStyle = '#050407'; [[222, 248], [282, 308]].forEach(([a, b]) => c.fillRect(a, 397, b - a, 7)); }   // dois pezinhos pequenos
  }
}
// o relógio da sala em 3:33, de perto
const ENVS = { sala: drawSala, memoria: drawMemoria, armario: drawArmario, fita: drawFita, vcr: drawVCR, estudio: drawEstudio, foto: drawFoto, capacho: drawCapacho, fotoRafa: drawFotoRafa, queima: drawQueima, macaneta: drawMacaneta };""")
a = s.index("const SHOTS = ["); b = s.index("];", a) + 2
s = s[:a] + """const SHOTS = [
  S(0, 3.0, 'sala', [2.6, 95, 236, 2.9, 90, 228], { clock: 3 * 60 + 33, title: 1 }),
  S(3.0, 5.5, 'sala', [2.4, 105, 112, 2.7, 105, 112], { clock: 3 * 60 + 33 }),
  S(5.5, 7.6, 'sala', [4.4, 160, 112, 5.0, 160, 110], { clock: 3 * 60 + 33 }),
  S(7.6, 10.0, 'fotoRafa', [1.0, 270, 205, 1.15, 270, 195], {}),
  S(10.0, 12.6, 'sala', [4.6, 55, 248, 5.2, 55, 246], { clock: 3 * 60 + 33 }),
  S(12.6, 15.0, 'sala', [1.0, 270, 202, 1.1, 250, 210], { clock: 3 * 60 + 33, sweep: 1 }),
  S(15.0, 18.0, 'estudio', [1.4, 270, 175, 1.7, 270, 165], { tape: 1, lean: .6 }),
  S(18.0, 21.0, 'estudio', [3.0, 270, 145, 3.5, 270, 140], { tape: 1, lean: 1, stare: 1 }),
  S(21.0, 24.0, 'queima', [1.0, 270, 210, 1.15, 250, 240], {}),
  S(24.0, 27.0, 'queima', [1.3, 220, 260, 1.5, 200, 270], {}),
  S(27.0, 28.6, 'sala', [3.4, 85, 225, 3.7, 82, 222], { clock: 3 * 60 + 33 }),
  S(28.6, 31.5, 'sala', [5.0, 80, 218, 5.8, 80, 216], { clock: 3 * 60 + 33 }),
  S(31.5, 33.6, 'sala', [1.6, 120, 250, 1.75, 110, 262], { clock: 3 * 60 + 33 }),
  S(33.6, 35.6, 'sala', [5.4, 300, 64, 6.2, 300, 64], { clock: 3 * 60 + 33, sweep: 1 }),
  S(35.6, 38.6, 'sala', [2.3, 470, 200, 2.6, 470, 210], { clock: 3 * 60 + 33 }),
  S(38.6, 41.2, 'macaneta', [1.0, 300, 210, 1.15, 330, 220], {}),
  S(41.2, 44.4, 'macaneta', [1.4, 380, 200, 1.6, 390, 215], {}),
  S(44.4, 47.8, 'macaneta', [1.9, 260, 380, 2.3, 265, 392], {}),
  S(47.8, 50.0, 'card', [1.0, 270, 202, 1.0, 270, 202], { clock: 3 * 60 + 33 }),
];""" + s[b:]
rep("const dd = card ? sec(81.5) : d;", "const dd = card ? sec(47.7) : d;")
rep("const env = card ? 'sala' : shot.env;", "const env = card ? 'macaneta' : shot.env;")
rep("const k = Math.min(1, (t - SHOTS[SHOTS.length - 1].a) / 8);", "const k = Math.min(1, (t - SHOTS[SHOTS.length - 1].a) / 6);")
rep("c.strokeText('O QUE VOCÊ FARIA?', LW / 2, WIN.y + 52); c.fillStyle = '#ff2a3d'; c.fillText('O QUE VOCÊ FARIA?', LW / 2, WIN.y + 52);", "c.strokeText('VOCÊ ABRIRIA?', LW / 2, WIN.y + 52); c.fillStyle = '#ff2a3d'; c.fillText('VOCÊ ABRIRIA?', LW / 2, WIN.y + 52);")
rep("c.fillText('3:32', LW / 2, WIN.y + 102);", "c.fillText('3:33', LW / 2, WIN.y + 102);")
rep("btn(WIN.x + WIN.w * .26, 'ENTREGAR O IRMÃO', 0);\n  btn(WIN.x + WIN.w * .74, 'ABRIR A PORTA', 1);", "btn(WIN.x + WIN.w * .28, 'ABRIRIA', 0);\n  btn(WIN.x + WIN.w * .72, 'NUNCA', 1);")
# "PARTE FINAL" por cima do gancho
rep("  if (card) drawCard(t, f);", """  if (card) drawCard(t, f);
  if (shot.o.title) { c.setTransform(R, 0, 0, R, 0, 0); c.textAlign = 'center'; c.textBaseline = 'middle'; c.lineJoin = 'round'; c.font = '44px Creepster, Bungee, Impact, sans-serif'; c.lineWidth = 7; c.strokeStyle = '#000'; c.globalAlpha = Math.min(1, (t + 4) / 8); c.strokeText('PARTE FINAL', LW / 2, WIN.y + 56); c.fillStyle = '#ff2a3d'; c.fillText('PARTE FINAL', LW / 2, WIN.y + 56); c.globalAlpha = 1; }""")
# legendas (as definitivas vêm da narração)
a = s.index("const CAPS = NARR ? NARR.legendas : ["); b = s.index("];", a) + 2
s = s[:a] + """const CAPS = NARR ? NARR.legendas : [
  [10, 66, 'TIAGO? QUE HORAS SÃO?', 'rafa'],
  [76, 236, 'NA MINHA FAMÍLIA, TODO MUNDO MORRE AOS *33*. MEU PAI TENTOU ESCAPAR: ENTREGOU O MEU IRMÃO, O RAFA, COM *CINCO ANOS*.', 'tiago'],
  [242, 356, 'DESDE ENTÃO, UMA COISA DORME NO NOSSO SOFÁ. *COM A CARA DELE*.', 'tiago'],
  [366, 504, 'QUEM FOI ENTREGUE SÓ VOLTA SE ALGUÉM DESFIZER O TRATO. *QUEIMA O RECIBO*.', 'avo'],
  [530, 600, 'O RECIBO ERA *A FOTO*.', 'tiago'],
  [690, 736, '*OBRIGADO, TIAGO.*', 'coisa'],
  [862, 900, '*TOC. TOC. TOC.*', 'coisa'],
  [904, 966, 'TIAGO? ABRE. SOU EU, *O RAFA*.', 'rafa'],
  [976, 1056, 'O RAFA TINHA CINCO ANOS QUANDO FOI EMBORA. E A VOZ DO OUTRO LADO DA PORTA... *AINDA TINHA CINCO*,', 'tiago'],
];""" + s[b:]
s = re.sub(r"const big = .*?;", "const big = false;", s, count=1)
rep("if (!big && words.length > 4) {\n    const n = Math.ceil(words.length / 4)", "if (!big && words.length > 3) {\n    const n = Math.ceil(words.length / 3)")
s = re.sub(r"maxW = \d+, cx = \d+, cy = \d+;", "maxW = 360, cx = 262, cy = 646;", s, count=1)
rep("g.fillText('OS VALENÇA · 1', LW / 2 + 78, 150);", "g.fillText('OS VALENÇA · FINAL', LW / 2 + 78, 150);")
rep("osd('PLAY ▶', WIN.x + 18, WIN.y + 12);", "osd('PLAY ▶', WIN.x + 58, WIN.y + 12);")
rep("osd('SP  0:' + String(Math.floor((t - sec(30)) / FPS) % 60).padStart(2, '0'), WIN.x + WIN.w - 18, WIN.y + 12)", "osd('SP  1:' + String(12 + Math.floor((t - sec(15)) / FPS) % 60).padStart(2, '0'), WIN.x + WIN.w - 58, WIN.y + 12)")
rep('<script src="sons-valenca.js"></script>\n<script src="narracao-valenca.js"></script>', '<script src="sons-valenca3.js"></script>\n<script src="narracao-valenca3.js"></script>')
s = re.sub(r"<title>.*?</title>", "<title>Os Valença · Parte Final</title>", s, count=1)
s = re.sub(r"<h1>.*?</h1>", "<h1>Os Valença · Parte Final</h1>", s, count=1)
s = re.sub(r'(<div class="side">\s*<h1>.*?</h1>\s*)<p>.*?</p>', lambda m: m.group(1) + '<p>Fita Maldita · A Dívida dos Valença, Parte Final · 9:16, 1080×1920, 50 s · se entende sozinha</p>', s, count=1, flags=re.S)
s = re.sub(r"const SECTIONS = \[.*?\];", "const SECTIONS = [[0, 72, 'GANCHO'], [72, 240, 'O RESUMO'], [240, 360, 'O FALSO'], [360, 504, 'A REGRA'], [504, 648, 'O RECIBO'], [648, 806, 'OBRIGADO'], [806, 926, '3:33'], [926, 1147, 'A PORTA'], [1147, 1200, 'VOCÊ ABRIRIA?']];", s, count=1)
s = re.sub(r'<ol class="beats">.*?</ol>', '''<ol class="beats">
      <li class="hot"><b>0–3 s</b><span>PARTE FINAL. O “Rafa” senta no sofá, de olhos abertos: “Tiago? Que horas são?”</span></li>
      <li><b>3–15 s</b><span>Os retratos, o pai, a foto do Rafa com cinco anos: “Meu pai entregou o meu irmão.” A coisa dorme no sofá de olhos abertos.</span></li>
      <li><b>15–21 s</b><span>O resto da fita do avô: “Quem foi entregue só volta se alguém desfizer o trato. Queima o recibo.”</span></li>
      <li><b>21–33 s</b><span>A foto “PAGO. 1999.” pega fogo. O “Rafa” sorri pela primeira vez: “Obrigado, Tiago.” O sofá fica vazio; o cobertor escorrega.</span></li>
      <li class="hot"><b>33–50 s</b><span>3:33 — e o Tiago continua vivo. Três batidas. Uma voz de criança: “Tiago? Abre. Sou eu, o Rafa.” Dois pezinhos na luz por baixo da porta. VOCÊ ABRIRIA?</span></li>
    </ol>''', s, flags=re.S)
s = s.replace("<code>npm run render:valenca</code> → <code>out/valenca-parte1.mp4</code>", "<code>npm run render:valenca3</code> → <code>out/valenca-parte3.mp4</code>")
open('terror/valenca3.html', 'w', encoding='utf-8').write(s)
print('ok', len(s))
