# Prédio 42 · Apartamento 43 · Parte 1 (narrado em "você", relógio em tempo real até 3:17)
src = open('scripts/episodios/montar_predio42.py', encoding='utf-8').read()
exec(src[:src.index('ELEV = dict(')])
open(SP + '_apto43_code.js', 'w', encoding='utf-8').write('\n'.join(open(SP + n, encoding='utf-8').read() for n in ('quem.js', 'celia.js', 'apto43.js')))
CFG = dict(slug='apto43p1', out='apto43-parte1', title='Apartamento 43 · Parte 1', code='_apto43_code.js', L=1680,
  sub='Prédio 42 · Apartamento 43, parte 1 · narrado em "você" · o último minuto antes das 3h17, com o relógio na tela · 9:16, 1080×1920, 70 s',
  aria='Curta de terror: primeira noite no apartamento 43; um bilhete por baixo da porta avisa para não abrir às 3h17',
  knocks='[19.5, 20.08, 20.62]', knocks2='[27.0, 27.58, 28.12]', clock0='3 * 3600 + 16 * 60 - 3', bulgek='1', glimpse='d => false',
  ones='[[0, 40], [456, 500], [640, 690], [1488, 1530]]',
  shots='''  S(0, 1.6, 'bilhete', [1.0, 270, 300, 1.2, 250, 330], { cine: 1, slide: 1 }),
  S(1.6, 3.2, 'bilhete', [1.0, 270, 205, 1.12, 270, 200], { cine: 1 }),
  S(3.2, 6.5, 'quarto43', [1.0, 270, 205, 1.12, 300, 200], { cine: 1 }),
  S(6.5, 10.0, 'corredor', [1.35, 270, 190, 1.5, 270, 192], { extra: apto43Extra }),
  S(10.0, 14.0, 'bilhete', [1.0, 270, 205, 1.15, 270, 200], { cine: 1 }),
  S(14.0, 18.0, 'porta43', [1.0, 270, 210, 1.15, 270, 200], { cine: 1 }),
  S(18.0, 22.0, 'corredor', [1.5, 270, 192, 1.75, 270, 196], { extra: apto43Extra }),
  S(22.0, 26.0, 'corredor', [2.3, 270, 200, 2.6, 270, 203], { extra: apto43Extra }),
  S(26.0, 30.0, 'porta43', [1.1, 270, 200, 1.3, 270, 190], { cine: 1 }),
  S(30.0, 34.0, 'porta43', [1.6, 440, 160, 1.9, 440, 150], { cine: 1 }),
  S(34.0, 38.5, 'lente43', [1.0, 270, 200, 1.1, 270, 200], { cine: 1 }),
  S(38.5, 44.0, 'corredor', [1.5, 230, 190, 1.9, 200, 186], { extra: apto43Extra }),
  S(44.0, 47.0, 'lente43', [1.1, 270, 200, 1.1, 270, 200], { cine: 1, pan: 44.4 }),
  S(47.0, 52.0, 'olhoC', [1.15, 270, 202, 1.35, 270, 200], { cine: 1 }),
  S(52.0, 56.0, 'lente43', [1.1, 270, 200, 1.35, 270, 210], { cine: 1, lean: 52.2 }),
  S(56.0, 58.5, 'corredor', [2.2, 200, 188, 2.6, 190, 186], { extra: apto43Extra }),
  S(58.5, 62.0, 'porta43', [1.3, 270, 200, 1.45, 270, 195], { cine: 1 }),
  S(62.0, 66.0, 'trinco', [1.3, 360, 240, 1.7, 360, 240], { cine: 1 }),
  S(66.0, 70.0, 'card43', [1.0, 270, 202, 1.0, 270, 202], { cine: 1 }),''',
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
# legendas com palavra-chave amarela (além do vermelho): *...* vermelho; a voz da coisa em vermelho
open('terror/apto43p1.html', 'w', encoding='utf-8').write(s)
print('ok apto43p1', len(s))
