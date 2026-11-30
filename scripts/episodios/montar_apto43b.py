# Prédio 42 · Apartamento 43 · Parte 2: de 3:17:00 a 3:18:00 (reaproveita o montador e as cenas da Parte 1)
SP = 'scripts/episodios/'
def sub(s, a, b):
    assert a in s, 'faltou: ' + a[:80]
    return s.replace(a, b, 1)
a43 = open(SP + 'apto43.js', encoding='utf-8').read()
for a, b in [
    ("const CLK0 = 3.0, CLK1 = 62.0;", "const CLK0 = 0.0, CLK1 = 56.0;"),
    ("  if (t < 34) return;\n  const near = s43((t - 52) / 6);", "  if (t >= 56) return;\n  const near = 1;"),
    ("const SLIDE43 = track([[0, 0], [sec(0.15), 0], [sec(1.2), 1, 'o'], [L, 1]]);", "const SLIDE43 = track([[0, 0], [sec(60.2), 0], [sec(61.3), 1, 'o'], [L, 1]]);"),
    ("return t < 11.0 ? 0 :", "return true ? 0 :"),
    ("if (!back) { W('3:17.', -60, 40, '#8e1a1a'); W('NÃO ABRA.', -8, 34); W('NEM PRA GENTE.', 38, 26); W('— 44', 84, 22, '#3a3a48'); }",
     "if (!back) { W('ELE FICOU', -70, 34, '#8e1a1a'); W('COM VOCÊ.', -28, 34, '#8e1a1a'); W('AGORA SÃO DOIS QUE', 22, 22); W('EU PRECISO OLHAR.', 54, 22); W('— 44', 92, 22, '#3a3a48'); }"),
    ("if (d / FPS >= 34) { c.fillStyle", "if (d / FPS < 56) { c.fillStyle"),
    ("const KNOB43 = track([[0, 0], [sec(62.6), 0], [sec(63.6), .7, 'io'], [L, .7]]);", "const KNOB43 = track([[0, 0], [sec(.3), 0], [sec(1.3), -.75, 'io'], [L, -.75]]);"),
    ("T2('PARTE 1', WIN.x + WIN.w - 106", "T2('PARTE 2', WIN.x + WIN.w - 106"),
    ("if (ts >= CLK0 - .2 && shot.env !== 'card43') {", "if (ts >= CLK0 - .2 && shot.env !== 'card43' && !shot.o.noclock) {"),
    ("big = ts >= 58.5 && ts < 62.6;", "big = ts >= 52.5 && ts < 56.6;"),
    ("const s = sc >= 60 ? '3:17:00' : '3:16:' + String(sc).padStart(2, '0');", "const s = sc >= 60 ? '3:18:00' : '3:17:' + String(sc).padStart(2, '0');"),
    ("T2('CONTINUA…', LW / 2, WIN.y + 110, 40, '#fff',", "T2('VOCÊ DEIXARIA', LW / 2, WIN.y + 110, 34, '#fff',"),
    ("T2('PARTE 2', LW / 2, WIN.y + 165, 52, '#ff2a3d',", "T2('ELE FICAR?', LW / 2, WIN.y + 165, 52, '#ff2a3d',"),
    ("T2('VOCÊ ABRIRIA?', LW / 2, WIN.y + 260, 30, '#ffd23a');", "T2('SIM OU NÃO?', LW / 2, WIN.y + 260, 30, '#ffd23a');"),
    ("T2('SEGUE PRA NÃO PERDER', LW / 2, WIN.y + 361, 17, '#fff');", "T2('SEGUE PRO PRÓXIMO APTO', LW / 2, WIN.y + 361, 16, '#fff');"),
    ("const ka = KF2.reduce((s, k) => { const x = (d - k) / FPS; return s + (x >= 0 && x < .3 ? Math.exp(-x * 14) : 0); }, 0), sh = ka * 6;",
     "const ka = KF2.reduce((s, k) => { const x = (d - k) / FPS; return s + (x >= 0 && x < .3 ? Math.exp(-x * 14) : 0); }, 0) + (o.scratch ? .18 + .18 * Math.abs(Math.sin(d * 1.9)) : 0), sh = ka * 6;"),
]:
    a43 = sub(a43, a, b)
open(SP + '_apto43b_code.js', 'w', encoding='utf-8').write('\n'.join([open(SP + 'quem.js', encoding='utf-8').read(), open(SP + 'celia.js', encoding='utf-8').read(), a43, open(SP + 'apto43b.js', encoding='utf-8').read()]))

src = open(SP + 'montar_apto43.py', encoding='utf-8').read()
src = sub(src, "open(SP + '_apto43_code.js', 'w', encoding='utf-8').write('\\n'.join(open(SP + n, encoding='utf-8').read() for n in ('quem.js', 'celia.js', 'apto43.js')))\n", "")
a = src.index("CFG = dict("); b = src.index("s = specific(common(base), CFG)")
src = src[:a] + '''CFG = dict(slug='apto43p2', out='apto43-parte2', title='Apartamento 43 · Parte 2', code='_apto43b_code.js', L=1800,
  sub='Prédio 42 · Apartamento 43, parte 2 · narrado em "você" · de 3:17 a 3:18, com o relógio na tela · 9:16, 1080×1920, 75 s',
  aria='Curta de terror: às 3h17 a maçaneta tranca por dentro; alguém que você não vê segura a porta com você',
  knocks='[]', knocks2='[]', clock0='3 * 3600 + 17 * 60', bulgek='0', glimpse='d => false',
  ones='[[0, 1800]]',
  shots=\'\'\'  S(0, 2.6, 'trinco', [1.6, 360, 240, 2.3, 360, 240], { cine: 1, nomotes: 1 }),
  S(2.6, 5.5, 'escuro', [1.0, 270, 210, 1.25, 300, 200], { cine: 1 }),
  S(5.5, 9.5, 'corrente', [1.0, 270, 200, 1.35, 300, 195], { cine: 1 }),
  S(9.5, 13.5, 'corredor', [2.2, 200, 188, 2.5, 190, 186], { extra: apto43Extra }),
  S(13.5, 17.0, 'porta43', [1.1, 270, 200, 1.45, 270, 175], { cine: 1, scratch: 1 }),
  S(17.0, 21.0, 'lente43', [1.3, 270, 170, 1.75, 270, 140], { cine: 1, lean: -9 }),
  S(21.0, 27.0, 'corrente', [1.3, 300, 200, 1.9, 360, 196], { cine: 1 }),
  S(27.0, 33.0, 'escuro', [1.15, 300, 205, 1.7, 300, 200], { cine: 1 }),
  S(33.0, 37.0, 'corredor', [2.4, 190, 186, 2.75, 185, 186], { extra: apto43Extra }),
  S(37.0, 41.0, 'lente43', [1.1, 270, 200, 1.15, 270, 200], { cine: 1, pan: 37.4, lean: -9 }),
  S(41.0, 47.0, 'olhoC', [1.1, 270, 202, 1.6, 280, 210], { cine: 1, sat: .35, iris: '#9a6a2a' }),
  S(47.0, 51.0, 'escuro', [1.4, 300, 205, 2.0, 290, 205], { cine: 1 }),
  S(51.0, 56.0, 'porta43', [1.2, 270, 200, 1.7, 440, 160], { cine: 1, scratch: 1 }),
  S(56.0, 60.0, 'corredor', [1.5, 270, 190, 1.75, 270, 192], { extra: apto43Extra }),
  S(60.0, 62.5, 'bilhete', [1.0, 270, 300, 1.45, 240, 350], { cine: 1, slide: 1, noclock: 1 }),
  S(62.5, 67.0, 'bilhete', [1.05, 270, 205, 1.35, 270, 190], { cine: 1, noclock: 1 }),
  S(67.0, 72.0, 'escuro', [1.0, 270, 205, 1.3, 430, 180], { cine: 1, day: 1, noclock: 1 }),
  S(72.0, 75.0, 'card43', [1.0, 270, 202, 1.0, 270, 202], { cine: 1, nomotes: 1 }),\'\'\',
  caps=\'\'\'  [5, 80, 'ÀS TRÊS E DEZESSETE, A MAÇANETA GIROU. *PRA TRANCAR*.', 'narrador'],
  [84, 220, 'ALGUÉM DO SEU LADO, NO ESCURO, *SEGUROU A PORTA* COM VOCÊ.', 'narrador'],
  [232, 318, 'QUERIDO... *POR QUE VOCÊ TRANCOU?*', 'coisa'],
  [330, 486, 'DO LADO DE FORA, AS BATIDAS VIRARAM *UNHAS*. DEVAGAR. NA ALTURA DO SEU ROSTO.', 'narrador'],
  [504, 640, 'A CORRENTE ESTICOU SOZINHA. COMO SE UMA MÃO QUE VOCÊ *NÃO VÊ* ESTIVESSE SEGURANDO.', 'narrador'],
  [660, 790, 'E DO SEU LADO... UMA RESPIRAÇÃO. MAIS BAIXA QUE A SUA. *MAIS CALMA*.', 'narrador'],
  [800, 880, '*MATEUS... ABRE PRA GENTE.*', 'coisa'],
  [888, 980, 'ELA PAROU DE CHAMAR O SEU NOME. *CHAMOU OUTRO*.', 'narrador'],
  [990, 1124, 'NO 44, O OLHO DA DONA CÉLIA IA DE UMA PORTA PRA OUTRA. *ELA VIA ALGUÉM* QUE VOCÊ NÃO VIA.', 'narrador'],
  [1344, 1420, 'ÀS TRÊS E DEZOITO, *PAROU TUDO*.', 'narrador'],
  [1446, 1500, 'DE MANHÃ, OUTRO BILHETE.', 'narrador'],
  [1610, 1724, 'DESDE ENTÃO, TODA NOITE, ALGUÉM DO SEU LADO PERGUNTA SE VOCÊ *TRANCOU A PORTA*,', 'narrador'],\'\'\',
  big='false', sections="[[0, 84, 'GANCHO'], [84, 228, 'DO SEU LADO'], [228, 504, 'UNHAS'], [504, 792, 'A CORRENTE'], [792, 984, 'MATEUS'], [984, 1224, 'O 44'], [1224, 1440, '3:18'], [1440, 1728, 'DE MANHÃ'], [1728, 1800, 'SIM OU NÃO']]",
  beats=\'\'\'      <li class="hot"><b>0–3 s</b><span>3:17:00. No escuro, a maçaneta gira — pra trancar. Por dentro.</span></li>
      <li><b>3–27 s</b><span>Um vapor de respiração no vazio do seu lado. A corrente dourada esticada sozinha, o robe vermelho na fresta. “Querido… por que você trancou?” As batidas viram unhas.</span></li>
      <li><b>27–51 s</b><span>“Mateus… abre pra gente.” Ela chama outro nome. O olho da Dona Célia vai de uma porta pra outra: ela vê alguém que você não vê.</span></li>
      <li><b>51–60 s</b><span>3:17:50 em vermelho, os últimos segundos grandes. 3:18:00: o corredor vazio.</span></li>
      <li class="hot"><b>60–75 s</b><span>De manhã: “ELE FICOU COM VOCÊ. AGORA SÃO DOIS QUE EU PRECISO OLHAR. — 44”. A corrente balança sozinha. VOCÊ DEIXARIA ELE FICAR?</span></li>\'\'\')
''' + src[b:]
src = src.replace("open('terror/apto43p1.html', 'w', encoding='utf-8').write(s)\nprint('ok apto43p1', len(s))", "open('terror/apto43p2.html', 'w', encoding='utf-8').write(s)\nprint('ok apto43p2', len(s))")
exec(src)
