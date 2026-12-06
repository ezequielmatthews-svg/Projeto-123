# Censo 1991 · Casa 4 · O sétimo filho (lobisomem): monta terror/censo4.html
# reaproveita o motor, os personagens, a ficha, o mapa e a câmera do censo1.js
import re
SP = 'scripts/episodios/'
c1 = open(SP + 'censo1.js', encoding='utf-8').read()
def sub(s, a, b):
    assert a in s, 'faltou: ' + a[:80]
    return s.replace(a, b, 1)

base = c1[:c1.index('const ENVS = {')]
cam = c1[c1.index('/* ============================================================\n   CÂMERA DE MÃO'):]
# as três batidas na porta do paiol (flash)
base = sub(base, "const KNOCKS = [];", "const KNOCKS = [99.6, 100.1, 100.6];")
# tremor: gancho (as unhas), o cadeado, os tiros, as batidas, os dedos e o medo
a = base.index('const T = {'); b = base.index('};', a) + 2
base = base[:a] + """const T = {
  shake: d => { const t = d / FPS; let s = 0;
    if (t < 2.7) s += 1.1 + Math.sin(d * 1.7) * .4;
    [[75.6, 4], [93.0, 6], [94.5, 6], [99.6, 3.5], [100.1, 3.5], [100.6, 3.5]].forEach(([ts, k]) => { const x = t - ts; if (x >= 0 && x < .3) s += k * Math.exp(-x * 14); });
    if (t >= 102 && t < 109) s += .8;
    return s; },
};""" + base[b:]
# a ficha da casa 4: oito moradores, colunas NOME e MORA AQUI DESDE, dez linhas impressas
base = sub(base, "const FORM_ROWS = ['MARIA DE LURDES', 'JOSÉ CARLOS', 'ANTÔNIO (TONHO)', 'ANA LÚCIA', 'BENEDITA (MÃE)'];",
                 "const FORM_ROWS = ['SEBASTIÃO (TIÃO)', 'APARECIDA (CIDA)', 'DORALICE (DORINHA)', 'HELENA (LENA)', 'ROSA', 'NEIDE', 'LÚCIA', 'FÁTIMA'];\nconst FORM_ANOS = ['1965', '1965', '1966', '1968', '1970', '1972', '1974', '1976'];")
base = sub(base, "PR('001', 300, 85, 18, 'left', '#1c1c1c');", "PR('004', 300, 85, 18, 'left', '#1c1c1c');")
base = sub(base, "PR('UF: MG', 350, 114, 10);", "PR('UF: MT', 350, 114, 10);")
base = sub(base, "for (let i = 0; i < 7; i++) { const y = 190 + i * 34; stroke([[124, y + 12], [416, y + 12]], .8, 990 + i, '#9a9a9a', .1); PR((i + 1) + '.', 128, y, 10); }",
                 "for (let i = 0; i < 10; i++) { const y = 190 + i * 25; stroke([[124, y + 10], [416, y + 10]], .8, 1100 + i, '#9a9a9a', .1); PR((i + 1) + '.', 128, y, 10); }\n    PR('NOME', 150, 174, 8); PR('MORA AQUI DESDE', 334, 174, 8);   // cabeçalho das colunas\n    c.save(); c.strokeStyle = '#9a9a9a'; c.lineWidth = .8 * ZK; c.beginPath(); c.moveTo(326, 168); c.lineTo(326, 446); c.stroke(); c.restore();")
base = sub(base, "const rowsK = o.seis ? 1 : k;", "const rowsK = o.nove ? 1 : k;")
base = sub(base, "HW('Lagoa Seca', 200, 113, o.seis ? 1 : sat(k * 3), 13);", "HW('Chapada', 200, 113, o.nove ? 1 : sat(k * 3), 13);")
base = sub(base, "    FORM_ROWS.forEach((s, i) => HW(s, 150, 188 + i * 34, sat(rowsK * 6 - i - .2), 14));",
"""    FORM_ROWS.forEach((s, i) => HW(s, 150, 188 + i * 25, sat(rowsK * 9 - i - .2), 12));
    FORM_ANOS.forEach((y, i) => HW(y, 340, 188 + i * 25, sat(rowsK * 9 - i - .6), 12));""")
base = sub(base, "HW('5', 368, 146, o.seis ? 1 : sat(k * 1.6 - .5), 22);", """HW('8', 368, 146, o.nove ? 1 : sat(k * 1.6 - .5), 22);
    if (o.nove) {   // o 9 por cima do 8; a linha 9: o Tonico, desde 1978
      HW('9', 371, 145, sat((t - o.t0) / .9), 26, '#1a2448');
      HW('ANTÔNIO (TONICO)', 150, 388, sat((t - o.t0 - .8) / 1.4), 12);
      HW('1978', 340, 388, sat((t - o.t0 - 2.3) / .5), 12);
    }
    if (o.dez) {   // a linha 10, apagadinha: o nome inteiro dele; em "mora aqui desde", em outra letra, SEMPRE
      HW('VALDIR R. SOUZA', 150, 413, sat((t - 142.6) / 1.4), 12, 'rgba(34,49,94,.38)');
      const ks = sat((t - 143.6) / 1.0), word = 'SEMPRE'.slice(0, Math.ceil(ks * 6));
      if (ks > 0) { c.save(); c.globalAlpha = .55; c.font = '15px "Permanent Marker", cursive'; c.fillStyle = '#7a1018'; c.textBaseline = 'middle'; c.translate(338, 414); c.rotate(-.06); c.fillText(word, 0, 0); c.restore(); }
    }""")
base = sub(base, "if (!o.cracha && (o.seis ? t < o.t0 + 2 : k < 1)) {", "if (!o.cracha && !o.dez && (o.nove ? t > o.t0 - .2 && t < o.t0 + 2.8 : k < 1)) {")
base = sub(base, "const px = o.seis ? (t < o.t0 + .7 ? 380 : 150 + 204 * sat((t - o.t0 - .6) / 1.2)) : 200 + (k * 240) % 200, py = o.seis ? (t < o.t0 + .7 ? 150 : 360) : 188 + Math.floor(k * 5) * 34;",
                 "const px = o.nove ? (t < o.t0 + .8 ? 380 : t < o.t0 + 2.3 ? 150 + 140 * sat((t - o.t0 - .8) / 1.4) : 340 + 40 * sat((t - o.t0 - 2.3) / .5)) : 200 + (k * 240) % 200, py = o.nove ? (t < o.t0 + .8 ? 150 : 388) : 188 + Math.floor(k * 8) * 25;")
# corpo: ombro arredondado e pescoço que entra embaixo do queixo (a cabeça não flutua)
base = sub(base, "cel(B.map(dn([[-60, 2], [60, 2], [76, 40], [82, 130], [-82, 130], [-76, 40]])), p.shirt, p.shirtSh, id, { sh: 6 });",
                 "cel(B.map(dn([[-22, -2], [22, -2], [54, 6], [72, 26], [80, 60], [82, 130], [-82, 130], [-80, 60], [-72, 26], [-54, 6]])), p.shirt, p.shirtSh, id, { sh: 6 });")
base = sub(base, "cel(B.map(dn([[-12, -16], [12, -16], [13, 6], [-13, 6]])), sk, skS, id + 5, { lw: 2.4 });",
                 "cel(B.map(dn([[-12, -44], [12, -44], [15, 4], [8, 9], [-8, 9], [-15, 4]])), sk, skS, id + 5, { lw: 2.4 }); { const q = H.p(0, 30), sc = Math.hypot(H.a, H.b), rg = c.createRadialGradient(q[0], q[1], 0, q[0], q[1], 16 * sc); rg.addColorStop(0, 'rgba(40,20,10,.35)'); rg.addColorStop(1, 'rgba(40,20,10,0)'); c.fillStyle = rg; c.fillRect(q[0] - 16 * sc, q[1] - 16 * sc, 32 * sc, 32 * sc); }   // sombra do queixo no pescoço")
# o mapa: do Mato Grosso pro Rio Grande do Sul
base = sub(base, "c.fillText('MINAS GERAIS', 430, 380); c.fillText('GOIÁS', 90, 70);", "c.fillText('MATO GROSSO', 420, 60); c.fillText('RIO GRANDE DO SUL', 170, 395);")
base = sub(base, "const t = d / FPS, k = sat((t - 58.5) / 1.4);", "const t = d / FPS, k = sat((t - 148.8) / 1.4);")
base = sub(base, "x = lerp(420, 110, u), y = lerp(330, 110, u) - Math.sin(u * Math.PI) * 50;", "x = lerp(400, 140, u), y = lerp(90, 326, u) - Math.sin(u * Math.PI) * 50;")
base = sub(base, "cel(circ(420, 330, 7, 7, 8), '#555', null, 1812, { lw: 1.6 });", "cel(circ(400, 90, 7, 7, 8), '#555', null, 1812, { lw: 1.6 });")
base = sub(base, "cel(circ(110, 98, 11, 11, 10), '#d02028', '#9a1018', 1813, { lw: 2, sh: 2 }); stroke([[110, 108], [110, 128]], 2.4, 1814);",
                 "cel(circ(140, 326, 11, 11, 10), '#d02028', '#9a1018', 1813, { lw: 2, sh: 2 }); stroke([[140, 336], [140, 356]], 2.4, 1814);")
# textos da câmera
cam = sub(cam, "T2('JÁ ACORDOU SEM', LW / 2, WIN.y + 44, 26, '#fff'); T2('CONSEGUIR SE MEXER?', LW / 2, WIN.y + 76, 26, '#ff2a3d');",
               "T2('LOBISOMEM', LW / 2, WIN.y + 46, 34, '#ff2a3d', 'Creepster, Bungee, Impact, sans-serif'); T2('NUNCA ABRA SE CHORAR', LW / 2, WIN.y + 84, 22, '#fff');")
cam = sub(cam, "const a = t - sec(58.4);", "const a = t - sec(148.6);")
cam = sub(cam, "T2('GOIÁS', LW / 2, WIN.y + 112, 52,", "T2('RIO GRANDE DO SUL', LW / 2, WIN.y + 112, 30,")
cam = sub(cam, "T2('O HOMEM QUE', LW / 2, WIN.y + 176, 20, '#fff'); T2('NEM A TERRA QUIS', LW / 2, WIN.y + 204, 20, '#fff');",
               "T2('ACENDE UMA VELA', LW / 2, WIN.y + 176, 20, '#fff'); T2('PRO QUE SE PERDEU', LW / 2, WIN.y + 204, 20, '#fff');")
cam = sub(cam, "c.fillText('DOMICÍLIO Nº 002', 0, 1);", "c.fillText('DOMICÍLIO Nº 005', 0, 1);")
cam = cam.rstrip().rstrip('}') + """  if (o.card11) { c.fillStyle = '#000'; c.fillRect(WIN.x, WIN.y, WIN.w, WIN.h); T2('11 HORAS ANTES', LW / 2, WIN.y + WIN.h / 2, 34, '#fff', 'VT323, monospace'); }
  if (o.pratos) {   // contador de pratos: entra com salto a cada prato; o 9º em vermelho, pulsando
    const ts = t / FPS, n = pratoN(ts);
    if (n > 0) { const last = PRATOS[n - 1], age = ts - last, pop = age < .35 ? 1 + .35 * Math.sin(age / .35 * Math.PI) : 1, pul = n >= 9 ? 1 + .06 * Math.sin(ts * 6) : 1;
      c.save(); c.translate(WIN.x + WIN.w - 110, WIN.y + 64); c.scale(pop * pul, pop * pul); T2('PRATOS: ' + n, 0, 0, 26, n >= 9 ? '#ff2a3d' : '#f4f4f4', 'VT323, monospace'); c.restore(); }
  }
  if (o.keyword) { const ts = t / FPS, k = Math.min(1, (ts - 45.2) / .4); if (k > 0) { const pop = ts - 45.2 < .4 ? 1 + .25 * Math.sin((ts - 45.2) / .4 * Math.PI) : 1; c.save(); c.globalAlpha = k; c.translate(LW / 2, WIN.y + 60); c.scale(pop, pop); T2('LOBISOMEM', 0, 0, 34, '#ff2a3d', 'Creepster, Bungee, Impact, sans-serif'); c.restore(); } }
}
"""
CODE = base + open(SP + 'censo4.js', encoding='utf-8').read() + '\n' + cam

bsrc = open(SP + 'montar_censo1.py', encoding='utf-8').read()
bsrc = sub(bsrc, "open('scripts/episodios/censo1.js', encoding='utf-8').read()", "CODE")
bsrc = sub(bsrc, "open('terror/censo1.html', 'w', encoding='utf-8').write(s)", "RESULT = s")
bsrc = bsrc.replace("print('ok', len(s))", "")

def build(slug, L, teaser, caps, sections, sub_p, beats):
    g = {'CODE': ('window.__TEASER = %s;\n' % ('true' if teaser else 'false')) + CODE}
    src = bsrc.replace('"const FPS = 24, L = 1464;                     // 61 s"', '"const FPS = 24, L = %d;                     // %s s"' % (L, L / 24))
    src = re.sub(r'"const ONES = \[.*?\];.*?\\n"', lambda m: '"const ONES = [[0, 72], [1790, 2894]];\\n"', src, count=1)
    exec(src, g)
    s = g['RESULT']
    s = sub(s, "g.fillText('A PISADEIRA', LW / 2 + 78, 156);", "g.fillText('LOBISOMEM', LW / 2 + 78, 156);")
    # legenda em blocos escritos à mão (" / " separa os blocos): nunca corta "MATO / GROSSO";
    # sem marcas, quebra sozinha em pontuação, até 3 palavras, sem terminar bloco em "de/do/o/e..."
    s = sub(s, "  const words = text.split(' ').map(w => ({ w: w.replace(/\\*/g, ''), hot: /\\*/.test(w) }));",
               "  const raw = text.split(' '), cuts = []; { let wi = 0; raw.forEach(w => { if (w === '/') cuts.push(wi); else wi++; }); }\n  const clean = raw.filter(w => w !== '/').join(' ');\n  const words = clean.split(' ').map(w => ({ w: w.replace(/\\*/g, ''), hot: /\\*/.test(w) }));")
    s = sub(s, "let on = false; text.split(' ').forEach(", "let on = false; clean.split(' ').forEach(")
    a = s.index("  let ws = words, cs = a;\n  if (!big && words.length > 3) {"); b = s.index("  const lines = [];", a)
    s = s[:a] + '''  let blocks = [];
  if (cuts.length) { let s0 = 0; [...cuts, words.length].forEach(e => { if (e > s0) blocks.push([s0, e]); s0 = e; }); }
  else {   // automático: fecha o bloco em pontuação ou com 3 palavras, mas não depois de palavra de ligação
    const LIG = /^(A|O|AS|OS|DE|DA|DO|DAS|DOS|E|EM|NA|NO|UM|UMA|COM|PRO|PRA|SE|QUE|POR|NEM|MEU|MINHA)$/;
    let s0 = 0; words.forEach((wd, i) => { const n = i - s0 + 1, pont = /[.?!,:]$/.test(wd.w), lig = LIG.test(wd.w.replace(/[^A-ZÀ-Ú]/g, ''));
      if (i === words.length - 1 || pont || (n >= 3 && !lig) || n >= 5) { blocks.push([s0, i + 1]); s0 = i + 1; } });
  }
  const pesos = blocks.map(([x, y]) => words.slice(x, y).reduce((m, wd) => m + wd.w.length + 2, 0)), tot = pesos.reduce((m, v) => m + v, 0);
  let idx = 0, acc = 0; const fr = (t - a) / Math.max(1, b - a) * tot;
  while (idx < blocks.length - 1 && acc + pesos[idx] <= fr) { acc += pesos[idx]; idx++; }
  const ws = words.slice(blocks[idx][0], blocks[idx][1]), cs = a + (b - a) * acc / tot;
''' + s[b:]
    s = sub(s, "{ rafa: '#a8dcff', coisa: '#ff2a3d', avo: '#ffd79a' }", "{ rafa: '#a8dcff', coisa: '#ff2a3d', avo: '#ffd79a', cida: '#ffd79a', dorinha: '#ffb8d0', tonico: '#a8dcff', nilo: '#c8f0a0' }")
    a = s.index("const CAPS = NARR ? NARR.legendas : ["); b = s.index("];", a) + 2
    s = s[:a] + "const CAPS = NARR ? NARR.legendas : [\n" + caps + "\n];" + s[b:]
    s = re.sub(r"const SECTIONS = \[.*?\];", "const SECTIONS = %s;" % sections, s, count=1)
    title = 'Censo 1991 · O sétimo filho'
    s = re.sub(r"<title>.*?</title>", "<title>%s</title>" % title, s, count=1)
    s = re.sub(r"<h1>.*?</h1>", "<h1>%s</h1>" % title, s, count=1)
    s = re.sub(r'(<div class="side">\s*<h1>.*?</h1>\s*)<p>.*?</p>', lambda m: m.group(1) + '<p>%s</p>' % sub_p, s, count=1, flags=re.S)
    s = re.sub(r'aria-label="[^"]*"', 'aria-label="Censo 1991, casa 4: o sétimo filho, uma noite de quinta pra sexta num sítio do Mato Grosso"', s, count=1)
    s = sub(s, '<script src="sons-censo1.js"></script>\n<script src="narracao-censo1.js"></script>', '<script src="sons-%s.js"></script>\n<script src="narracao-%s.js"></script>' % (slug, slug))
    s = s.replace("npm run render:censo1</code> → <code>out/censo1991-pisadeira.mp4", "npm run render:%s</code> → <code>out/%s.mp4" % (slug, 'censo1991-lobisomem'))
    s = re.sub(r'<ol class="beats">.*?</ol>', '<ol class="beats">\n' + beats + '\n    </ol>', s, flags=re.S)
    open('terror/%s.html' % slug, 'w', encoding='utf-8').write(s)
    print('ok', slug, len(s))

build('censo4', 3672, False, """  [5, 62, 'NÃO ABRE. / NEM SE *ELE CHORAR*.', 'cida'],
  [86, 172, 'CASA QUATRO. / MATO GROSSO, / AGOSTO DE *NOVENTA E UM*.', 'narrador'],
  [178, 266, 'ERA ÉPOCA / DE QUEIMADA. / O CÉU TINHA / *COR DE FERRUGEM*.', 'narrador'],
  [272, 328, 'BOA TARDE. / QUANTAS PESSOAS / MORAM AQUI?', 'narrador'],
  [334, 412, 'OITO. / EU, O TIÃO / E *AS SEIS MENINAS*.', 'cida'],
  [420, 490, 'ESCREVI / *OITO LINHAS*.', 'narrador'],
  [496, 572, 'NO VARAL, / SETE ROUPAS / *DE CRIANÇA*.', 'narrador'],
  [578, 622, 'UMA ERA / *DE MENINO*.', 'narrador'],
  [628, 712, 'NA JANTA, / ELA PÔS / *NOVE PRATOS*.', 'narrador'],
  [722, 804, 'O NONO, / ELA LEVOU / PRO QUARTINHO DOS FUNDOS. / *COM CADEADO POR FORA*.', 'narrador'],
  [810, 862, 'MÃE... / *TÁ COMEÇANDO*.', 'tonico'],
  [870, 962, 'HOJE ELE FAZ / TREZE ANOS. / E É *QUINTA PRA SEXTA*.', 'cida'],
  [968, 1074, 'O SENHOR DORME / NO PAIOL. / TRANCA POR DENTRO. / E NÃO ABRE. / *NEM SE CHORAR*.', 'cida'],
  [1082, 1172, 'A LENDA DIZ / QUE O MENINO / QUE NASCE / DEPOIS DE SEIS MENINAS / *VIRA LOBISOMEM*.', 'narrador'],
  [1178, 1254, 'AOS TREZE ANOS. / TODA *QUINTA PRA SEXTA*.', 'narrador'],
  [1260, 1340, 'ELE ROLA NA TERRA / *ONDE OS BICHOS DEITAM*.', 'narrador'],
  [1346, 1426, 'CORRE SETE ENCRUZILHADAS / *ANTES DO GALO CANTAR*.', 'narrador'],
  [1434, 1560, 'SÓ TEM UM JEITO / DE IMPEDIR: / A IRMÃ MAIS VELHA / SER *MADRINHA DELE* / NO BATISMO.', 'narrador'],
  [1566, 1650, 'A MAIS VELHA / SOU EU. / MAS A MÃE / *CHAMOU A COMADRE*.', 'dorinha'],
  [1658, 1686, 'POR QUÊ?', 'narrador'],
  [1692, 1786, 'EU TINHA / DOZE ANOS. / ELA ACHOU / QUE EU ERA / *NOVA DEMAIS*.', 'dorinha'],
  [1792, 1868, 'MEIA-NOITE. / *UM CADEADO* / CAIU NO CHÃO.', 'narrador'],
  [1874, 1950, 'OS CACHORROS / SE ENFIARAM / *EMBAIXO DO FOGÃO*.', 'narrador'],
  [1956, 2060, 'NO CURRAL, / ALGUMA COISA / ROLAVA NA POEIRA. / *E LEVANTAVA MAIOR*.', 'narrador'],
  [2066, 2140, 'VEIO ATÉ O PAIOL. / *FUNGOU A FRESTA*.', 'narrador'],
  [2148, 2218, 'PAROU. / E FOI EMBORA / *GANINDO*.', 'narrador'],
  [2226, 2300, 'TEM ONÇA NO PASTO! / *HOJE EU PEGO ELA!*', 'nilo'],
  [2306, 2366, 'DOIS TIROS. / *E UM GANIDO*, / LÁ NO ESCURO.', 'narrador'],
  [2374, 2444, 'QUATRO DA MANHÃ, / *BATERAM NA PORTA*.', 'narrador'],
  [2450, 2516, 'MOÇO... ABRE. / *TÔ COM FRIO*.', 'tonico'],
  [2522, 2612, 'NÃO ABRE, / ELA TINHA DITO. / A LANTERNA DO NILO / *VINHA VINDO*.', 'narrador'],
  [2618, 2648, '*EU ABRI.*', 'narrador'],
  [2652, 2772, 'UM MENINO, / COBERTO DE TERRA VERMELHA, / *SANGRANDO NO OMBRO*. / ENROLEI ELE / NO MEU COLETE DO CENSO.', 'narrador'],
  [2776, 2840, 'ACERTEI DE RASPÃO. / *VIU O BICHO, MOÇO?*', 'nilo'],
  [2848, 2892, 'AQUI, / *SÓ EU*.', 'narrador'],
  [2898, 2970, 'DE MANHÃ, / A DONA CIDA / *CHEGOU CORRENDO*.', 'narrador'],
  [2978, 3066, 'ANTÔNIO. / TREZE ANOS. / *PÕE ELE NA FICHA*.', 'cida'],
  [3074, 3164, 'O TIRO DE RASPÃO / *TINHA QUEBRADO / A SINA*.', 'narrador'],
  [3172, 3290, 'A LENDA DIZ / QUE A SINA PASSA / PRA QUEM SE SUJA / DO SANGUE. / *E O SANGUE TAVA / NO MEU COLETE*.', 'narrador'],
  [3292, 3400, 'LINHA NOVE. / ANTÔNIO, O TONICO. / MORA AQUI DESDE / *SETENTA E OITO*.', 'narrador'],
  [3484, 3560, 'MOÇO... / O SENHOR / *NÃO TEM CHEIRO DE NADA*.', 'tonico'],""",
      "[[0, 84, 'FLASH'], [84, 624, 'A CASA 4'], [624, 1080, 'O QUARTINHO'], [1080, 1564, 'A LENDA'], [1564, 1790, 'A MADRINHA'], [1790, 2220, 'A NOITE'], [2220, 2894, 'A PORTA'], [2894, 3168, 'A MANHÃ'], [3168, 3288, 'O SANGUE'], [3288, 3566, 'A FICHA'], [3566, 3672, 'PRÓXIMA CASA']]",
      'Fita Maldita · Censo 1991 · casa 4 (domicílio nº 004) · Mato Grosso, sítio no cerrado · 9:16, 1080×1920, 153 s',
      '''      <li class="hot"><b>0–3 s</b><span>Flash-forward: a porta do paiol tremendo, unhas riscando a madeira, um olho amarelo na fresta. LOBISOMEM · NUNCA ABRA SE CHORAR. 11 HORAS ANTES.</span></li>
      <li><b>3–26 s</b><span>Estrada vermelha, queimada, céu de ferrugem. Dona Cida e as seis meninas: “Oito.” A ficha com oito linhas. No varal, sete roupas de criança; uma de menino.</span></li>
      <li><b>26–45 s</b><span>A janta: PRATOS 1→9. O nono vai pro quartinho com cadeado. “Mãe... tá começando.” “Hoje ele faz treze anos.” “Não abre. Nem se chorar.”</span></li>
      <li><b>45–75 s</b><span>A lenda: o menino que nasce depois de seis meninas, a terra onde os bichos deitam, sete encruzilhadas. A foto do batizado: a madrinha devia ser a Dorinha, que tinha doze anos.</span></li>
      <li><b>75–120 s</b><span>A noite: o cadeado cai, os cachorros sob o fogão, a coisa no curral, o olho na fresta. O Nilo caçando “onça”: dois tiros e um ganido. 4h: “Moço... abre. Tô com frio.” Ele abre: o menino sangrando no ombro; enrola ele no colete. “Acertei de raspão.”</span></li>
      <li class="hot"><b>120–153 s</b><span>De manhã: a Cida chora; a Dorinha cobre o irmão com o casaco. O tiro de raspão quebrou a sina; a lenda diz que ela passa pra quem se suja do sangue, e o sangue ficou no colete do Valdir. Na ficha: 9, linha nove ANTÔNIO · 1978; na linha 10, apagado, VALDIR R. SOUZA · SEMPRE. “O senhor não tem cheiro de nada.” Próxima casa: Rio Grande do Sul.</span></li>''')
