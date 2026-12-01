# "O álbum da minha avó": monta terror/album.html (uma foto por segundo) para virar carrossel de fotos
import re
SP = 'scripts/episodios/'
c1 = open(SP + 'censo1.js', encoding='utf-8').read()
base = c1[:c1.index('const ENVS = {')]
cam = c1[c1.index('/* ============================================================\n   CÂMERA DE MÃO'):]
CODE = base + open(SP + 'album.js', encoding='utf-8').read() + '\n' + cam
bsrc = open(SP + 'montar_censo1.py', encoding='utf-8').read()
bsrc = bsrc.replace("open('scripts/episodios/censo1.js', encoding='utf-8').read()", "CODE")
bsrc = bsrc.replace("open('terror/censo1.html', 'w', encoding='utf-8').write(s)", "RESULT = s").replace("print('ok', len(s))", "")
bsrc = bsrc.replace('"const FPS = 24, L = 1464;                     // 61 s"', '"const FPS = 24, L = 144;                     // 6 fotos"')
g = {'CODE': CODE}
exec(bsrc, g)
s = g['RESULT']
a = s.index("const CAPS = NARR ? NARR.legendas : ["); b = s.index("];", a) + 2
s = s[:a] + "const CAPS = [];" + s[b:]
s = s.replace('<script src="sons-censo1.js"></script>\n<script src="narracao-censo1.js"></script>', '')
open('terror/album.html', 'w', encoding='utf-8').write(s)
print('ok album', len(s))
