# Censo 1991 · Casa 2 · O Corpo Seco: monta terror/censo2.html (episódio) e terror/censo2t.html (teaser de 15 s)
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
  shake: d => { const t = d / FPS; return (t < 3 ? .9 + Math.sin(d * 1.7) * .4 : 0) + (t >= 49 && t < 52 ? 1.4 : 0) + (t >= 52 && t < 52.5 ? 5 : 0); },
};""" + base[b:]
# a ficha da casa 2
base = sub(base, "const FORM_ROWS = ['MARIA DE LURDES', 'JOSÉ CARLOS', 'ANTÔNIO (TONHO)', 'ANA LÚCIA', 'BENEDITA (MÃE)'];", "const FORM_ROWS = ['JOAQUIM BATISTA', 'BENTO (NETO)'];")
base = sub(base, "PR('001', 300, 85, 18, 'left', '#1c1c1c');", "PR('002', 300, 85, 18, 'left', '#1c1c1c');")
base = sub(base, "PR('UF: MG', 350, 114, 10);", "PR('UF: GO', 350, 114, 10);")
base = sub(base, "const rowsK = o.seis ? 1 : k;", "const rowsK = o.seis || o.vald ? 1 : k;")
base = sub(base, "HW('Lagoa Seca', 200, 113, o.seis ? 1 : sat(k * 3), 13);", "HW('Vereda Seca', 200, 113, o.vald ? 1 : sat(k * 3), 13);")
base = sub(base, "HW('5', 368, 146, o.seis ? 1 : sat(k * 1.6 - .5), 22);", """HW('2', 368, 146, o.vald ? 1 : sat(k * 1.6 - .5), 22);
    if (o.vald) {   // a linha 3: começa com "Vald", na letra dele, e vira rabisco
      HW('Vald', 150, 256, sat((t - o.t0) / .8), 15);
      if (t > o.t0 + .8) { c.save(); c.strokeStyle = '#22315e'; c.lineWidth = 2 * ZK; c.lineCap = 'round'; c.beginPath(); const kk = sat((t - o.t0 - .8) / 1.2);
        for (let i = 0; i <= 44 * kk; i++) { const x = 196 + i * 4, y = 258 + Math.sin(i * .9) * 5 + Math.sin(i * .37) * 3; i ? c.lineTo(x, y) : c.moveTo(x, y); } c.stroke(); c.restore(); }
    }""")
base = sub(base, "if (!o.cracha && (o.seis ? t < o.t0 + 2 : k < 1)) {", "if (!o.cracha && (o.seis || o.vald ? t > o.t0 - .2 && t < o.t0 + 2 : k < 1)) {")
base = sub(base, "const px = o.seis ? (t < o.t0", "const px = o.vald ? 150 + 230 * sat((t - o.t0) / 2) : o.seis ? (t < o.t0")
base = sub(base, "py = o.seis ? (t < o.t0 + .7 ? 150 : 360)", "py = o.vald ? 258 : o.seis ? (t < o.t0 + .7 ? 150 : 360)")
# o mapa: de Goiás pro Pará
base = sub(base, "c.fillText('MINAS GERAIS', 430, 380); c.fillText('GOIÁS', 90, 70);", "c.fillText('GOIÁS', 430, 380); c.fillText('PARÁ', 90, 70);")
base = sub(base, "const t = d / FPS, k = sat((t - 58.5) / 1.4);", "const t = d / FPS, k = sat((t - (window.__TEASER ? 99 : 66.5)) / 1.4);")
# textos da câmera
cam = sub(cam, "T2('JÁ ACORDOU SEM', LW / 2, WIN.y + 44, 26, '#fff'); T2('CONSEGUIR SE MEXER?', LW / 2, WIN.y + 76, 26, '#ff2a3d');",
               "T2('CORPO SECO', LW / 2, WIN.y + 44, 30, '#ff2a3d'); T2('NEM A TERRA QUIS ELE', LW / 2, WIN.y + 78, 22, '#fff');")
cam = sub(cam, "const a = t - sec(58.4);", "const a = t - sec(66.4);")
cam = sub(cam, "T2('GOIÁS', LW / 2, WIN.y + 112, 52,", "T2('PARÁ', LW / 2, WIN.y + 112, 52,")
cam = sub(cam, "T2('O HOMEM QUE', LW / 2, WIN.y + 176, 20, '#fff'); T2('NEM A TERRA QUIS', LW / 2, WIN.y + 204, 20, '#fff');",
               "T2('O ASSOBIO QUE', LW / 2, WIN.y + 176, 20, '#fff'); T2('PEDE CAFÉ', LW / 2, WIN.y + 204, 20, '#fff');")
cam = sub(cam, "c.fillText('DOMICÍLIO Nº 002', 0, 1);", "c.fillText('DOMICÍLIO Nº 003', 0, 1);")
cam = cam.rstrip().rstrip('}') + """  if (o.promo) {   // teaser: chama pro episódio completo
    const a = t - shotAt(t).a;
    c.fillStyle = `rgba(0,0,0,${Math.min(.7, a / 12)})`; c.fillRect(WIN.x, WIN.y, WIN.w, WIN.h);
    T2('CENSO 1991 · CASA 2', LW / 2, WIN.y + 90, 22, '#fff');
    T2('CORPO SECO', LW / 2, WIN.y + 150, 50, '#ff2a3d', 'Creepster, Bungee, Impact, sans-serif');
    const s = 1 + .05 * Math.sin(t * .5); c.save(); c.translate(LW / 2, WIN.y + WIN.h - 92); c.scale(s, s); c.beginPath(); c.roundRect(-160, -26, 320, 52, 14); c.fillStyle = '#ff2a3d'; c.fill(); c.restore();
    T2('EPISÓDIO COMPLETO NO PERFIL', LW / 2, WIN.y + WIN.h - 91, 16, '#fff');
  }
}
"""
CODE = base + open(SP + 'censo2.js', encoding='utf-8').read() + '\n' + cam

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
    s = sub(s, "g.fillText('A PISADEIRA', LW / 2 + 78, 156);", "g.fillText('CORPO SECO', LW / 2 + 78, 156);")
    a = s.index("const CAPS = NARR ? NARR.legendas : ["); b = s.index("];", a) + 2
    s = s[:a] + "const CAPS = NARR ? NARR.legendas : [\n" + caps + "\n];" + s[b:]
    s = re.sub(r"const SECTIONS = \[.*?\];", "const SECTIONS = %s;" % sections, s, count=1)
    title = 'Censo 1991 · Corpo Seco' + (' (teaser)' if teaser else '')
    s = re.sub(r"<title>.*?</title>", "<title>%s</title>" % title, s, count=1)
    s = re.sub(r"<h1>.*?</h1>", "<h1>%s</h1>" % title, s, count=1)
    s = re.sub(r'(<div class="side">\s*<h1>.*?</h1>\s*)<p>.*?</p>', lambda m: m.group(1) + '<p>%s</p>' % sub_p, s, count=1, flags=re.S)
    s = re.sub(r'aria-label="[^"]*"', 'aria-label="Censo 1991, casa 2: o Corpo Seco, o pé de pequi seco no quintal de uma casa do cerrado goiano"', s, count=1)
    s = sub(s, '<script src="sons-censo1.js"></script>\n<script src="narracao-censo1.js"></script>', '<script src="sons-%s.js"></script>\n<script src="narracao-%s.js"></script>' % (slug, slug))
    s = s.replace("npm run render:censo1</code> → <code>out/censo1991-pisadeira.mp4", "npm run render:%s</code> → <code>out/%s.mp4" % (slug, 'censo1991-corpo-seco' + ('-teaser' if teaser else '')))
    s = re.sub(r'<ol class="beats">.*?</ol>', '<ol class="beats">\n' + beats + '\n    </ol>', s, flags=re.S)
    open('terror/%s.html' % slug, 'w', encoding='utf-8').write(s)
    print('ok', slug, len(s))

build('censo2', 1680, False, """  [5, 34, 'TINHA UM ROSTO NO *TRONCO*.', 'narrador'],
  [76, 212, 'CASA DOIS. GOIÁS, JUNHO DE NOVENTA E UM. UM VELHO E UM NETO, NO MEIO DO CERRADO.', 'narrador'],
  [216, 280, 'BOA TARDE. QUANTAS PESSOAS MORAM AQUI?', 'narrador'],
  [283, 332, 'DOIS. EU E O MENINO.', 'avo'],
  [350, 476, 'NO QUINTAL, TUDO VERDE. MENOS UM PÉ DE PEQUI. *SECO, EM PÉ*, SEM UMA FOLHA.', 'narrador'],
  [482, 570, 'DEPOIS QUE ESCURECER, *NÃO PASSA PERTO* DAQUELA ÁRVORE.', 'avo'],
  [600, 732, 'A LENDA DIZ QUE ELE BATEU NA PRÓPRIA MÃE. QUANDO MORREU, A TERRA *CUSPIU ELE DE VOLTA*.', 'narrador'],
  [740, 864, 'NEM O CÉU, NEM O INFERNO QUISERAM. ELE SECOU EM PÉ. E *ESPERA QUEM CHEGA PERTO*.', 'narrador'],
  [900, 968, 'DE MADRUGADA, A CAMA DO MENINO TAVA *VAZIA*.', 'narrador'],
  [972, 1092, 'ELE ANDAVA PRO PÉ DE PEQUI. DORMINDO. E A GRAMA IA *SECANDO* ATRÁS DELE.', 'narrador'],
  [1116, 1150, '*BENTO! VOLTA!*', 'avo'],
  [1176, 1296, 'EU PUXEI ELE PELO BRAÇO. O TRONCO ESTALOU. *COMO UM PESCOÇO VIRANDO*.', 'narrador'],
  [1310, 1382, 'DE MANHÃ, A TRILHA SECA CHEGAVA *ATÉ A PORTA*.', 'narrador'],
  [1386, 1540, 'EU CONTEI DOIS. MAS NA FICHA, NA MINHA LETRA, TINHA MAIS UMA LINHA. E DAVA PRA *LER O COMEÇO*:', 'narrador'],""",
      "[[0, 72, 'GANCHO'], [72, 288, 'A CASA 2'], [288, 480, 'O PEQUI'], [480, 744, 'A LENDA'], [744, 900, 'A NOITE'], [900, 1176, 'O MENINO'], [1176, 1310, 'O ESTALO'], [1310, 1594, 'A FICHA'], [1594, 1680, 'PRÓXIMA CASA']]",
      'Fita Maldita · Censo 1991 · casa 2 (domicílio nº 002) · cerrado goiano · 9:16, 1080×1920, 70 s · vale pro Programa de Recompensas (mais de 1 min)',
      '''      <li class="hot"><b>0–3 s</b><span>CORPO SECO · NEM A TERRA QUIS ELE. Um rosto nos nós da casca, na lanterna; o rosto do Valdir olhando pra cima. “Tinha um rosto no tronco.”</span></li>
      <li><b>3–14 s</b><span>Goiás, 1991: a casa de adobe no cerrado. Seu Joaquim e o neto Bento. “Quantas pessoas moram aqui?” “Dois. Eu e o menino.” Ele escreve 2 no domicílio nº 002.</span></li>
      <li><b>14–25 s</b><span>O quintal verde e, no meio, um pé de pequi seco. “Depois que escurecer, não passa perto daquela árvore.”</span></li>
      <li><b>25–37 s</b><span>A lenda (a terra cuspiu ele de volta; nem céu nem inferno quiseram; ele secou em pé e espera quem chega perto) e o aviso “segue pra ver a próxima casa”.</span></li>
      <li><b>37–55 s</b><span>A cama vazia. O menino anda dormindo até a árvore, e a grama seca atrás dele. “Bento! Volta!” A mão agarra o braço. O tronco estala, como um pescoço virando.</span></li>
      <li class="hot"><b>55–70 s</b><span>De manhã, a trilha seca chega até a porta. Na ficha, a linha 3 começa com “Vald…” e vira rabisco. Próxima casa: Pará.</span></li>''')

build('censo2t', 360, True, """  [4, 46, 'TINHA UM ROSTO NO *TRONCO*.', 'narrador'],
  [52, 120, 'DEPOIS QUE ESCURECER, *NÃO PASSA PERTO* DAQUELA ÁRVORE.', 'avo'],
  [124, 236, 'ELE ANDAVA PRO PÉ DE PEQUI. DORMINDO. E A GRAMA IA *SECANDO* ATRÁS DELE.', 'narrador'],""",
      "[[0, 48, 'GANCHO'], [48, 120, 'O AVISO'], [120, 240, 'O MENINO'], [240, 300, 'O ESTALO'], [300, 360, 'NO PERFIL']]",
      'Fita Maldita · teaser de 15 s do Censo 1991 · casa 2 · chama pro episódio completo no perfil',
      '''      <li class="hot"><b>0–2 s</b><span>CORPO SECO · NEM A TERRA QUIS ELE. O rosto no tronco.</span></li>
      <li><b>2–10 s</b><span>“Depois que escurecer, não passa perto daquela árvore.” O menino andando dormindo; a grama secando; a mão agarrando o braço.</span></li>
      <li class="hot"><b>10–15 s</b><span>O tronco estala. EPISÓDIO COMPLETO NO PERFIL.</span></li>''')
