#!/usr/bin/env python3
"""
Revisão automática de um MP4 antes de entregar (Fita Maldita).

Confere: formato (1080x1920, h264 + aac), duração esperada, quadros pretos longos,
silêncio longo, volume (pico e média) e se o começo tem som e imagem logo de cara.

Uso:
  python3 scripts/checar_mp4.py out/video-tiktok.mp4 [--duracao 70] [--preto-ok 62-66,72-75]
    --duracao   segundos esperados (tolerância de 0,5 s)
    --preto-ok  trechos em que tela escura é de propósito (ex.: um apagão às 3:17)
Sai com código 1 se algum item reprovar.
"""
import argparse, json, re, subprocess, sys


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True).stderr


def probe(path):
    out = subprocess.run(['ffprobe', '-v', 'error', '-print_format', 'json', '-show_format', '-show_streams', path], capture_output=True, text=True).stdout
    return json.loads(out)


def trechos(s):
    r = []
    for p in (s or '').split(','):
        if '-' in p:
            a, b = p.split('-'); r.append((float(a), float(b)))
    return r


def dentro(a, b, oks):
    return any(a >= x - .3 and b <= y + .3 for x, y in oks)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('mp4'); ap.add_argument('--duracao', type=float); ap.add_argument('--preto-ok', default='')
    a = ap.parse_args()
    oks = trechos(a.preto_ok)
    falhas, avisos, ok = [], [], []

    info = probe(a.mp4)
    dur = float(info['format']['duration'])
    v = next((s for s in info['streams'] if s['codec_type'] == 'video'), None)
    au = next((s for s in info['streams'] if s['codec_type'] == 'audio'), None)
    if not v: falhas.append('sem vídeo')
    else:
        (ok if (v['width'], v['height']) == (1080, 1920) else falhas).append(f"resolução {v['width']}x{v['height']}")
        (ok if v['codec_name'] == 'h264' else avisos).append(f"vídeo {v['codec_name']}")
    if not au: falhas.append('sem áudio')
    else: (ok if au['codec_name'] == 'aac' else avisos).append(f"áudio {au['codec_name']}")
    if a.duracao:
        (ok if abs(dur - a.duracao) <= .5 else falhas).append(f'duração {dur:.2f} s (esperado {a.duracao:.0f} s)')
    else:
        ok.append(f'duração {dur:.2f} s')
    (ok if dur > 60 else avisos).append('acima de 1 min (Programa de Recompensas)' if dur > 60 else f'{dur:.0f} s: abaixo de 1 min (ok só pra teaser)')

    # quadros pretos (1 s ou mais)
    log = run(['ffmpeg', '-v', 'info', '-i', a.mp4, '-vf', 'blackdetect=d=1:pix_th=0.06', '-an', '-f', 'null', '-'])
    pretos = [(float(x), float(y)) for x, y in re.findall(r'black_start:([\d.]+) black_end:([\d.]+)', log)]
    ruins = [p for p in pretos if not dentro(p[0], p[1], oks)]
    if ruins: falhas.append('tela preta: ' + ', '.join(f'{x:.1f}–{y:.1f} s' for x, y in ruins))
    else: ok.append('sem tela preta fora de hora' + (f' ({len(pretos)} trecho(s) escuro(s) de propósito)' if pretos else ''))

    # silêncio (1,5 s ou mais abaixo de -45 dB)
    log = run(['ffmpeg', '-v', 'info', '-i', a.mp4, '-af', 'silencedetect=n=-45dB:d=1.5', '-vn', '-f', 'null', '-'])
    ini = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', log)]
    fim = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', log)]
    sil = list(zip(ini, fim + [dur] * (len(ini) - len(fim))))
    if sil: avisos.append('silêncio: ' + ', '.join(f'{x:.1f}–{y:.1f} s' for x, y in sil))
    else: ok.append('sem silêncio longo')
    if any(x < .3 for x, y in sil): falhas.append('começa em silêncio (o gancho precisa de som já no início)')

    # volume
    log = run(['ffmpeg', '-v', 'info', '-i', a.mp4, '-af', 'volumedetect', '-vn', '-f', 'null', '-'])
    pico = float(re.search(r'max_volume: ([-\d.]+)', log).group(1)); media = float(re.search(r'mean_volume: ([-\d.]+)', log).group(1))
    if pico > -0.1: falhas.append(f'volume estourando (pico {pico} dB)')
    elif pico < -6: avisos.append(f'volume baixo (pico {pico} dB)')
    else: ok.append(f'pico de volume {pico} dB')
    (ok if -30 <= media <= -14 else avisos).append(f'volume médio {media} dB')

    # primeiro quadro não pode ser preto
    if any(x < .2 for x, y in pretos) and not dentro(0, .2, oks): falhas.append('o primeiro quadro está preto')

    print(f'Revisão de {a.mp4}')
    for x in ok: print('  ✔', x)
    for x in avisos: print('  ⚠', x)
    for x in falhas: print('  ✘', x)
    print('RESULTADO:', 'REPROVADO' if falhas else 'APROVADO')
    sys.exit(1 if falhas else 0)


if __name__ == '__main__':
    main()
