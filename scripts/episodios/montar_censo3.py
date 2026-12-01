# Censo 1991 · Casa 3 · A Matinta Perera: monta terror/censo3.html
# reaproveita o motor, os personagens, a ficha, o mapa e a câmera do censo1.js
import re
SP = 'scripts/episodios/'
c1 = open(SP + 'censo1.js', encoding='utf-8').read()
def sub(s, a, b):
    assert a in s, 'faltou: ' + a[:80]
    return s.replace(a, b, 1)

base = c1[:c1.index('const ENVS = {')]
cam = c1[c1.index('/* ============================================================\n   CÂMERA DE MÃO'):]
# tremor: gancho e o puxão / o tronco estalando
a = base.index('const T = {'); b = base.index('};', a) + 2
base = base[:a] + """const T = {
  shake: d => { const t = d / FPS; return (t < 2 ? 1.2 : 0) + (t >= 1.0 && t < 1.25 ? 6 : 0) + (t >= 47.0 && t < 47.25 ? 6 : 0) + (t >= 37 && t < 40 ? 1.6 : 0) + (t >= 48.2 && t < 51 ? .8 : 0); },
};""" + base[b:]
# a ficha da casa 2
base = sub(base, "const FORM_ROWS = ['MARIA DE LURDES', 'JOSÉ CARLOS', 'ANTÔNIO (TONHO)', 'ANA LÚCIA', 'BENEDITA (MÃE)'];", "const FORM_ROWS = ['RAIMUNDA FERREIRA', 'JOSÉ (ZÉ)'];")
base = sub(base, "PR('001', 300, 85, 18, 'left', '#1c1c1c');", "PR('003', 300, 85, 18, 'left', '#1c1c1c');")
base = sub(base, "PR('UF: MG', 350, 114, 10);", "PR('UF: PA', 350, 114, 10);")
base = sub(base, "const rowsK = o.seis ? 1 : k;", "const rowsK = o.seis || o.vald || o.sempre ? 1 : k;")
base = sub(base, "HW('Lagoa Seca', 200, 113, o.seis ? 1 : sat(k * 3), 13);", "HW('Igarapé Fundo', 200, 113, o.sempre ? 1 : sat(k * 3), 13);")
base = sub(base, "HW('5', 368, 146, o.seis ? 1 : sat(k * 1.6 - .5), 22);", """HW('2', 368, 146, o.sempre ? 1 : sat(k * 1.6 - .5), 22);
    if (o.sempre) {   // a linha 3: o nome inteiro dele; e "mora aqui desde: SEMPRE", em outra letra
      HW('VALDIR R. SOUZA', 150, 256, sat((t - o.t0) / 1.2), 15);
      const ks = sat((t - o.t0 - 2.6) / 1.4), word = 'SEMPRE'.slice(0, Math.ceil(ks * 6));   // máquina de escrever, na coluna "mora aqui desde"
      if (ks > 0) { c.save(); c.font = '19px "Permanent Marker", cursive'; c.fillStyle = '#7a1018'; c.textBaseline = 'middle'; c.translate(338, 258); c.rotate(-.06); c.fillText(word, 0, 0); c.restore(); }
    }""")
base = sub(base, "    FORM_ROWS.forEach((s, i) => HW(s, 150, 188 + i * 34, sat(rowsK * 6 - i - .2), 14));", """    FORM_ROWS.forEach((s, i) => HW(s, 150, 188 + i * 34, sat(rowsK * 6 - i - .2), 14));
    PR('NOME', 150, 174, 8); PR('MORA AQUI DESDE', 334, 174, 8);   // cabeçalho das colunas
    c.save(); c.strokeStyle = '#9a9a9a'; c.lineWidth = .8 * ZK; c.beginPath(); c.moveTo(326, 168); c.lineTo(326, 430); c.stroke(); c.restore();
    ['1962', '1983'].forEach((y, i) => HW(y, 340, 188 + i * 34, sat(rowsK * 6 - i - .6), 14));""")
base = sub(base, "if (!o.cracha && (o.seis ? t < o.t0 + 2 : k < 1)) {", "if (!o.cracha && (o.seis || o.sempre ? t > o.t0 - .2 && t < o.t0 + 1.4 : k < 1)) {")
base = sub(base, "const px = o.seis ? (t < o.t0", "const px = o.sempre ? 150 + 200 * sat((t - o.t0) / 1.2) : o.seis ? (t < o.t0")
base = sub(base, "py = o.seis ? (t < o.t0 + .7 ? 150 : 360)", "py = o.sempre ? 258 : o.seis ? (t < o.t0 + .7 ? 150 : 360)")
# o mapa: de Goiás pro Pará
base = sub(base, "c.fillText('MINAS GERAIS', 430, 380); c.fillText('GOIÁS', 90, 70);", "c.fillText('PARÁ', 430, 380); c.fillText('MATO GROSSO', 110, 70);")
base = sub(base, "const t = d / FPS, k = sat((t - 58.5) / 1.4);", "const t = d / FPS, k = sat((t - 66.1) / 1.4);")
# textos da câmera
cam = sub(cam, "T2('JÁ ACORDOU SEM', LW / 2, WIN.y + 44, 26, '#fff'); T2('CONSEGUIR SE MEXER?', LW / 2, WIN.y + 76, 26, '#ff2a3d');",
               "T2('MATINTA PERERA', LW / 2, WIN.y + 44, 28, '#ff2a3d'); T2('NUNCA DEIXE DE PAGAR', LW / 2, WIN.y + 78, 22, '#fff');")
cam = sub(cam, "const a = t - sec(58.4);", "const a = t - sec(66.0);")
cam = sub(cam, "T2('GOIÁS', LW / 2, WIN.y + 112, 52,", "T2('MATO GROSSO', LW / 2, WIN.y + 112, 40,")
cam = sub(cam, "T2('O HOMEM QUE', LW / 2, WIN.y + 176, 20, '#fff'); T2('NEM A TERRA QUIS', LW / 2, WIN.y + 204, 20, '#fff');",
               "T2('O SÉTIMO', LW / 2, WIN.y + 176, 20, '#fff'); T2('FILHO', LW / 2, WIN.y + 204, 20, '#fff');")
cam = sub(cam, "c.fillText('DOMICÍLIO Nº 002', 0, 1);", "c.fillText('DOMICÍLIO Nº 004', 0, 1);")
cam = cam.rstrip().rstrip('}') + """  if (o.card6) { c.fillStyle = '#000'; c.fillRect(WIN.x, WIN.y, WIN.w, WIN.h); T2('6 HORAS ANTES', LW / 2, WIN.y + WIN.h / 2, 34, '#fff', 'VT323, monospace'); }
  if (o.volta) {   // contador de voltas: entra com salto a cada volta; a 7ª em vermelho, pulsando
    const ts = t / FPS, n = voltaN(ts);
    if (n > 0) { const last = VOLTAS[n - 1], age = ts - last, pop = age < .35 ? 1 + .35 * Math.sin(age / .35 * Math.PI) : 1, pul = n >= 7 ? 1 + .06 * Math.sin(ts * 6) : 1;
      c.save(); c.translate(WIN.x + WIN.w - 110, WIN.y + 64); c.scale(pop * pul, pop * pul); T2('VOLTA ' + n, 0, 0, 26, n >= 7 ? '#ff2a3d' : '#f4f4f4', 'VT323, monospace'); c.restore(); }
  }
  if (o.keyword) { const ts = t / FPS, k = Math.min(1, (ts - 31.2) / .4); if (k > 0) { c.save(); c.globalAlpha = k; T2('MATINTA PERERA', LW / 2, WIN.y + 60, 30, '#ff2a3d', 'Creepster, Bungee, Impact, sans-serif'); c.restore(); } }
}
"""
CODE = base + open(SP + 'censo3.js', encoding='utf-8').read() + '\n' + cam

bsrc = open(SP + 'montar_censo1.py', encoding='utf-8').read()
bsrc = sub(bsrc, "open('scripts/episodios/censo1.js', encoding='utf-8').read()", "CODE")
bsrc = sub(bsrc, "open('terror/censo1.html', 'w', encoding='utf-8').write(s)", "RESULT = s")
bsrc = bsrc.replace("print('ok', len(s))", "")

def build(slug, L, teaser, caps, sections, sub_p, beats):
    g = {'CODE': ('window.__TEASER = %s;\n' % ('true' if teaser else 'false')) + CODE}
    src = bsrc.replace('"const FPS = 24, L = 1464;                     // 61 s"', '"const FPS = 24, L = %d;                     // %s s"' % (L, L / 24))
    src = re.sub(r'"const ONES = \[.*?\];.*?\\n"', lambda m: '"const ONES = [[0, 72]];\\n"', src, count=1)
    exec(src, g)
    s = g['RESULT']
    s = sub(s, "g.fillText('A PISADEIRA', LW / 2 + 78, 156);", "g.fillText('MATINTA', LW / 2 + 78, 156);")
    a = s.index("const CAPS = NARR ? NARR.legendas : ["); b = s.index("];", a) + 2
    s = s[:a] + "const CAPS = NARR ? NARR.legendas : [\n" + caps + "\n];" + s[b:]
    s = re.sub(r"const SECTIONS = \[.*?\];", "const SECTIONS = %s;" % sections, s, count=1)
    title = 'Censo 1991 · Matinta Perera'
    s = re.sub(r"<title>.*?</title>", "<title>%s</title>" % title, s, count=1)
    s = re.sub(r"<h1>.*?</h1>", "<h1>%s</h1>" % title, s, count=1)
    s = re.sub(r'(<div class="side">\s*<h1>.*?</h1>\s*)<p>.*?</p>', lambda m: m.group(1) + '<p>%s</p>' % sub_p, s, count=1, flags=re.S)
    s = re.sub(r'aria-label="[^"]*"', 'aria-label="Censo 1991, casa 3: a Matinta Perera, o assobio que roda a casa de palafita no Pará"', s, count=1)
    s = sub(s, '<script src="sons-censo1.js"></script>\n<script src="narracao-censo1.js"></script>', '<script src="sons-%s.js"></script>\n<script src="narracao-%s.js"></script>' % (slug, slug))
    s = s.replace("npm run render:censo1</code> → <code>out/censo1991-pisadeira.mp4", "npm run render:%s</code> → <code>out/%s.mp4" % (slug, 'censo1991-matinta-perera'))
    s = re.sub(r'<ol class="beats">.*?</ol>', '<ol class="beats">\n' + beats + '\n    </ol>', s, flags=re.S)
    open('terror/%s.html' % slug, 'w', encoding='utf-8').write(s)
    print('ok', slug, len(s))

build('censo3', 1680, False, """  [6, 26, '*VÓ!*', 'rafa'],
  [70, 214, 'CASA TRÊS. PARÁ, JULHO DE NOVENTA E UM. UMA PALAFITA EM CIMA DE UM RIO *QUE NÃO CORRIA*.', 'narrador'],
  [218, 284, 'QUANTAS PESSOAS MORAM AQUI?', 'narrador'],
  [288, 336, 'DUAS. EU E O ZÉ.', 'avo'],
  [350, 476, 'SE ELA ASSOBIAR, O SENHOR PROMETE. E PAGA. QUEM NÃO PAGA, *ELA VOLTA TODA NOITE*.', 'avo'],
  [482, 640, 'A REDE CHEIRAVA A QUEROSENE. À MEIA-NOITE, COMEÇOU UM ASSOBIO. *RODANDO A CASA*.', 'narrador'],
  [650, 740, 'CADA VOLTA MAIS BAIXA. A RAIMUNDA CONTAVA AS VOLTAS *SEM SOM*.', 'narrador'],
  [746, 884, 'A LENDA DIZ QUE É A MATINTA PERERA. UMA VELHA QUE VIRA PÁSSARO. QUEM OUVE, PROMETE CAFÉ. E NO OUTRO DIA, *ELA VEM BUSCAR*.', 'narrador'],
  [890, 956, '*AMANHÃ PODE VIR BUSCAR O CAFÉ!*', 'narrador'],
  [962, 1030, 'O ASSOBIO PAROU EMBAIXO DA MINHA REDE. *ENTRE AS TÁBUAS*.', 'narrador'],
  [1036, 1122, 'VIM BUSCAR O CAFÉ *DO MOÇO DO CENSO*.', 'coisa'],
  [1128, 1156, '*VÓ!*', 'rafa'],
  [1160, 1222, 'MINHA MÃE MORREU *FAZ SETE ANOS*.', 'avo'],
  [1272, 1356, '*FALTOU CONTAR UM.*', 'coisa'],
  [1372, 1580, 'A LINHA A MAIS TINHA O MEU NOME INTEIRO. E EM *MORA AQUI DESDE*, NA LETRA DELA:', 'narrador'],""",
      "[[0, 65, 'FLASH'], [65, 288, 'A CASA 3'], [288, 480, 'A REGRA'], [480, 888, 'AS VOLTAS'], [888, 1032, 'A PROMESSA'], [1032, 1368, 'A VISITA'], [1368, 1584, 'SEMPRE'], [1584, 1680, 'PRÓXIMA CASA']]",
      'Fita Maldita · Censo 1991 · casa 3 (domicílio nº 003) · Pará, beira de rio · versão sombria · 9:16, 1080×1920, 70 s',
      '''      <li class="hot"><b>0–3 s</b><span>Flash-forward: a velha de lenço vermelho na porta, molhada; o Zé grita “Vó!”. MATINTA PERERA · NUNCA DEIXE DE PAGAR. 6 HORAS ANTES.</span></li>
      <li><b>3–20 s</b><span>A palafita sobre o rio parado, na chuva. Raimunda e o Zé (e, por meio segundo, a velha sentada no fundo). “Duas. Eu e o Zé.” “Quem não paga, ela volta toda noite.”</span></li>
      <li><b>20–43 s</b><span>A noite: o contador VOLTA 1→7, a sombra do pássaro cada vez mais baixa, penas caindo, o pássaro na janela. “Amanhã pode vir buscar o café!” O assobio para entre as tábuas: um olho amarelo lá embaixo.</span></li>
      <li class="hot"><b>43–70 s</b><span>“Vim buscar o café do moço do censo.” “Vó!” “Minha mãe morreu faz sete anos.” “Faltou contar um.” Na ficha: VALDIR R. SOUZA · MORA AQUI DESDE: SEMPRE. Próxima casa: Mato Grosso.</span></li>''')
