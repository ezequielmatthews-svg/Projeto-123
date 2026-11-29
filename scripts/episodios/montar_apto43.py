# Prédio 42 · Apartamento 43 · Parte 1 (narrado em "você", relógio em tempo real até 3:17)
src = open('scripts/episodios/montar_predio42.py', encoding='utf-8').read()
exec(src[:src.index('ELEV = dict(')])
open(SP + '_apto43_code.js', 'w', encoding='utf-8').write('\n'.join(open(SP + n, encoding='utf-8').read() for n in ('quem.js', 'celia.js', 'apto43.js')))
CFG = dict(slug='apto43p1', out='apto43-parte1', title='Apartamento 43 · Parte 1', code='_apto43_code.js', L=1680,
  sub='Prédio 42 · Apartamento 43, parte 1 · narrado em "você" · o último minuto antes das 3h17, com o relógio na tela · 9:16, 1080×1920, 70 s',
  aria='Curta de terror: primeira noite no apartamento 43; um bilhete por baixo da porta avisa para não abrir às 3h17',
  knocks='[19.5, 20.08, 20.62]', knocks2='[27.0, 27.58, 28.12]', clock0='3 * 3600 + 16 * 60 - 3', bulgek='1', glimpse='d => false',
  ones='[[0, 1680]]',
  shots='''  S(0, 1.6, 'bilhete', [1.0, 270, 300, 1.45, 240, 350], { cine: 1, slide: 1 }),
  S(1.6, 3.2, 'bilhete', [1.05, 270, 205, 1.35, 270, 190], { cine: 1 }),
  S(3.2, 6.5, 'quarto43', [1.0, 200, 215, 1.3, 330, 190], { cine: 1 }),
  S(6.5, 10.0, 'corredor', [1.35, 270, 190, 1.5, 270, 192], { extra: apto43Extra }),
  S(10.0, 14.0, 'bilhete', [1.1, 270, 205, 1.45, 270, 190], { cine: 1 }),
  S(14.0, 18.0, 'porta43', [1.0, 270, 230, 1.4, 270, 120], { cine: 1 }),
  S(18.0, 22.0, 'corredor', [1.5, 270, 192, 1.75, 270, 196], { extra: apto43Extra }),
  S(22.0, 26.0, 'corredor', [2.3, 270, 200, 2.6, 270, 203], { extra: apto43Extra }),
  S(26.0, 30.0, 'porta43', [1.1, 270, 200, 1.5, 300, 170], { cine: 1 }),
  S(30.0, 34.0, 'porta43', [1.6, 440, 160, 1.9, 440, 150], { cine: 1 }),
  S(34.0, 38.5, 'lente43', [1.0, 270, 200, 1.3, 270, 175], { cine: 1 }),
  S(38.5, 44.0, 'corredor', [1.5, 230, 190, 1.9, 200, 186], { extra: apto43Extra }),
  S(44.0, 47.0, 'lente43', [1.1, 270, 200, 1.1, 270, 200], { cine: 1, pan: 44.4 }),
  S(47.0, 52.0, 'olhoC', [1.1, 270, 202, 1.6, 275, 208], { cine: 1, sat: .35, iris: '#9a6a2a' }),
  S(52.0, 56.0, 'lente43', [1.15, 270, 200, 1.7, 270, 150], { cine: 1, lean: 52.2, nomotes: 0 }),
  S(56.0, 58.5, 'corredor', [2.2, 200, 188, 2.6, 190, 186], { extra: apto43Extra }),
  S(58.5, 62.0, 'porta43', [1.2, 270, 200, 1.7, 440, 160], { cine: 1 }),
  S(62.0, 66.0, 'trinco', [1.3, 360, 240, 2.4, 360, 240], { cine: 1, nomotes: 1 }),
  S(66.0, 70.0, 'card43', [1.0, 270, 202, 1.0, 270, 202], { cine: 1, nomotes: 1 }),''',
  caps='''  [6, 76, 'PRIMEIRA NOITE NO APARTAMENTO NOVO. ALGUÉM PASSOU ISSO *POR BAIXO DA SUA PORTA*.', 'narrador'],
  [80, 236, 'VOCÊ MORA NO *43*. ENTRE O 42, QUE TÁ VAZIO HÁ ANOS... E O 44, DA DONA CÉLIA. QUE *NUNCA SAI*.', 'narrador'],
  [244, 420, 'ATRÁS, MAIS UMA LINHA. VOCÊ AINDA NÃO DISSE *O SEU NOME* PRA NINGUÉM DO PRÉDIO.', 'narrador'],
  [440, 600, 'O 42 BATE PRIMEIRO. *DE DENTRO*. TODO MUNDO AQUI JÁ SABE.', 'narrador'],
  [640, 700, '*AÍ BATE NA SUA.*', 'narrador'],
  [820, 920, 'ABRE, QUERIDO. É A CÉLIA. *A GENTE TÁ COM FRIO.*', 'coisa'],
  [1066, 1236, 'SÓ QUE A DONA CÉLIA TÁ ALI. ATRÁS DO OLHO MÁGICO DELA. *OLHANDO PRA VOCÊ*.', 'narrador'],
  [1250, 1340, 'E ELA FALA *O SEU NOME*. CERTINHO.', 'narrador'],
  [1490, 1580, 'ÀS TRÊS E DEZESSETE, A MAÇANETA GIROU. *DO LADO DE DENTRO*,', 'narrador'],''',
  big='false', sections="[[0, 76, 'GANCHO'], [76, 240, 'O 43'], [240, 432, 'O VERSO'], [432, 624, 'O 42'], [624, 816, 'A SUA PORTA'], [816, 1056, 'A VOZ'], [1056, 1248, 'DUAS CÉLIAS'], [1248, 1488, 'O NOME'], [1488, 1584, '3:17'], [1584, 1680, 'CONTINUA']]",
  beats='''      <li class="hot"><b>0–3 s</b><span>Um bilhete desliza por baixo da porta: “3:17. NÃO ABRA. NEM PRA GENTE. — 44”. O relógio aparece: 3:16:00, correndo de verdade.</span></li>
      <li><b>3–18 s</b><span>O apartamento novo (caixas, lâmpada no fio). A câmera do corredor: o 42 no fundo, o 44 à direita. O verso: “ELE BATE 3 VEZES. DEPOIS CHAMA SEU NOME.”</span></li>
      <li><b>18–34 s</b><span>O 42 bate de dentro. Depois, três batidas na SUA porta: a corrente pula, a poeira cai.</span></li>
      <li><b>34–56 s</b><span>“Abre, querido. É a Célia. A gente tá com frio.” Pelo olho mágico, uma senhora de robe de costas. A lente vira pro 44: o olho da Dona Célia brilha lá dentro, olhando.</span></li>
      <li class="hot"><b>56–70 s</b><span>3:16:50 em vermelho, os últimos segundos grandes na tela. 3:17:00: a luz apaga e a maçaneta gira — do lado de dentro. CONTINUA… PARTE 2 · VOCÊ ABRIRIA?</span></li>''')
s = specific(common(base), CFG)
s = s.replace("g.fillText('PRÉDIO 42', LW / 2 + 78, 150);", "g.font = '22px VT323, ui-monospace, monospace'; g.fillText('PRÉDIO 42', LW / 2 + 78, 134); g.fillText('APTO 43', LW / 2 + 78, 156);")
s = rep(s, "  drawCaption(g, t);", "  hud43(g, t);\n  drawCaption(g, t);")
s = rep(s, "(d >= 491 && d < 496 ? 3 : 0) + (d >= 542 && d < 557 ? (d - 542) * .45 : 0)", "0")

# ---- visual novo: limpo, cores de destaque por cena, mais movimento ----
s = rep(s, "  trace(c, P, true); c.fillStyle = shade || base; c.fill();\n  if (shade) { c.clip(); const sh = (o.sh ?? 5) * ZK; c.translate(-sh, -sh * .8); trace(c, P, true); c.fillStyle = base; c.fill(); }",
    "  trace(c, P, true);\n  if (shade) { let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9; for (const q of P) { if (q[0] < x0) x0 = q[0]; if (q[1] < y0) y0 = q[1]; if (q[0] > x1) x1 = q[0]; if (q[1] > y1) y1 = q[1]; }\n    const gr = c.createLinearGradient(x0, y0, x1, y1); gr.addColorStop(0, base); gr.addColorStop(.42, base); gr.addColorStop(1, shade); c.fillStyle = gr; } else c.fillStyle = base;\n  c.fill();")
s = rep(s, "const P = jit(pts, seed, (o.j ?? 1.2) * ZK);", "const P = jit(pts, seed, (o.j ?? 1.2) * .3 * ZK);")
a = s.index("function inkLine(P, closed, lw, seed) {"); b = s.index("\n}\n", a) + 3
s = s[:a] + "function inkLine(P, closed, lw, seed) {\n  c.save(); c.lineJoin = 'round'; c.lineCap = 'round'; c.strokeStyle = 'rgba(28,20,16,.6)';\n  c.lineWidth = lw * .5 * ZK; trace(c, P, closed); c.stroke(); c.restore();\n}\n" + s[b:]
s = rep(s, "const P = jit(pts, SEED * 131 + id * 7, amp * ZK);", "const P = jit(pts, SEED * 131 + id * 7, amp * .3 * ZK);")
# pós limpo
s = rep(s, "g.globalCompositeOperation = 'screen'; g.globalAlpha = .07;", "g.globalCompositeOperation = 'screen'; g.globalAlpha = .02;")
s = rep(s, "g.globalCompositeOperation = 'lighter'; g.fillStyle = 'rgb(14,10,20)'; g.fillRect(0, 0, W, H);", "g.globalCompositeOperation = 'lighter'; g.fillStyle = 'rgb(3,3,5)'; g.fillRect(0, 0, W, H);")
s = rep(s, "const by = ((f * 11) % (H / R + 300) - 150) * R;", "const by = -999;")
s = rep(s, "g.globalCompositeOperation = 'overlay'; g.globalAlpha = .11;", "g.globalCompositeOperation = 'overlay'; g.globalAlpha = .05;")
s = rep(s, "if (h2(f, 6) < .15) for", "if (false) for")
s = rep(s, "if (h2(f, 11) < .1) {", "if (false) {")
s = rep(s, "    g.fillStyle = scan; g.fillRect(0, 0, W, H);\n", "")
s = rep(s, "  c.globalAlpha = .045; c.drawImage(fillNoise(tapeNoise, f * 7 + 1, [.85, 1, .9]), WIN.x, WIN.y, WIN.w, WIN.h); c.globalAlpha = 1;", "  c.globalAlpha = .015; c.drawImage(fillNoise(tapeNoise, f * 7 + 1), WIN.x, WIN.y, WIN.w, WIN.h); c.globalAlpha = 1;")
# luz mais clara, quase tudo em cinza neutro; o destaque (passo 'glow') fica colorido
s = rep(s, "c.fillStyle = o.cine ? 'rgb(166,168,174)' : GLIMPSE(d) ? 'rgb(66,68,74)' : 'rgb(134,138,146)';", "c.fillStyle = o.cine ? 'rgb(192,194,200)' : 'rgb(168,171,178)';")
s = rep(s, "c.globalAlpha = o.cine ? .75 : 1;", "c.globalAlpha = o.sat ?? .9;")
s = rep(s, "c.fillStyle = o.cine ? '#d4dccb' : '#b9d2b0';", "c.fillStyle = o.cine ? '#eceef2' : '#dfe6e2';")
# câmera viva: balanço de mão nos closes, soco de zoom nas batidas, poeira na luz
s = rep(s, "  LAST.z = z; LAST.cam = o.cam || 2;", """  if (o.cine) { const ts = t / FPS; cx += (Math.sin(ts * .8 + shot.a) * 3.2 + Math.sin(ts * 2.1) * 1.1) / z; cy += (Math.cos(ts * .95 + shot.a) * 2.6 + Math.sin(ts * 1.7) * .9) / z; }
  z *= 1 + Math.min(1, knockAmp(d)) * (o.cine ? .06 : .035);
  LAST.z = z; LAST.cam = o.cam || 2;""")
s = rep(s, "  setCam(z, cx, cy); DRAW(d, f, o, 'glow');\n  c.setTransform(R, 0, 0, R, 0, 0);\n", "  setCam(z, cx, cy); DRAW(d, f, o, 'glow');\n  c.setTransform(R, 0, 0, R, 0, 0);\n  if (o.cine && !o.nomotes) motes43(t, f);\n")

# legendas com palavra-chave amarela (além do vermelho): *...* vermelho; a voz da coisa em vermelho
open('terror/apto43p1.html', 'w', encoding='utf-8').write(s)
print('ok apto43p1', len(s))
