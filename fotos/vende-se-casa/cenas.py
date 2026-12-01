# Vende-se casa: as 4 fotos realistas (Blender, Cycles na CPU).
# Uso: blender -b -P fotos/vende-se-casa/cenas.py -- <cena> [amostras] [tamanho]
#   cena: fachada | corredor | contrato | porta
import bpy, sys, math, os
from mathutils import Vector

args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else ['corredor']
CENA = args[0]
AMOSTRAS = int(args[1]) if len(args) > 1 else 64
TAM = int(args[2]) if len(args) > 2 else 1000
AQUI = os.path.dirname(os.path.abspath(__file__))

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = 'CYCLES'
sc.cycles.device = 'CPU'
sc.cycles.samples = AMOSTRAS
sc.cycles.use_denoising = False   # este Blender veio sem OpenImageDenoise: o ruído sai depois, com o nlmeans do ffmpeg
sc.cycles.max_bounces = 6
sc.cycles.sample_clamp_indirect = 1.5
sc.cycles.sample_clamp_direct = 8
sc.render.resolution_x = TAM
sc.render.resolution_y = TAM
sc.render.film_transparent = False
sc.view_settings.view_transform = 'AgX' if 'AgX' in [i.identifier for i in sc.view_settings.bl_rna.properties['view_transform'].enum_items] else 'Filmic'
sc.view_settings.look = 'None'
sc.render.filepath = os.path.join(AQUI, f'{CENA}.png')

world = bpy.data.worlds.new('w'); sc.world = world; world.use_nodes = True
bg = world.node_tree.nodes['Background']


def mat(nome, cor, rough=.8, ruido=0.0, escala=8.0, emissao=None, forca=0.0, metal=0.0):
    m = bpy.data.materials.new(nome); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes['Principled BSDF']
    b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal
    if ruido > 0:   # sujeira: mistura a cor com uma versão mais escura por ruído
        n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = escala; n.inputs['Detail'].default_value = 8
        r = nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = .35; r.color_ramp.elements[1].position = .75
        escura = tuple(c * (1 - ruido) for c in cor[:3]) + (1,)
        r.color_ramp.elements[0].color = escura; r.color_ramp.elements[1].color = cor
        nt.links.new(n.outputs['Fac'], r.inputs['Fac']); nt.links.new(r.outputs['Color'], b.inputs['Base Color'])
        bm = nt.nodes.new('ShaderNodeBump'); bm.inputs['Strength'].default_value = .15
        nt.links.new(n.outputs['Fac'], bm.inputs['Height']); nt.links.new(bm.outputs['Normal'], b.inputs['Normal'])
    else:
        b.inputs['Base Color'].default_value = cor
    if emissao:
        b.inputs['Emission Color'].default_value = emissao; b.inputs['Emission Strength'].default_value = forca
    return m


def madeira_mat(nome, cor, rough=.5, escala=6.0):
    m = bpy.data.materials.new(nome); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    w = nt.nodes.new('ShaderNodeTexWave'); w.inputs['Scale'].default_value = escala; w.inputs['Distortion'].default_value = 6; w.inputs['Detail'].default_value = 4
    r = nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = tuple(c * .55 for c in cor[:3]) + (1,); r.color_ramp.elements[1].color = cor
    nt.links.new(w.outputs['Fac'], r.inputs['Fac']); nt.links.new(r.outputs['Color'], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = rough
    return m


def caixa(nome, loc, dim, m, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot)
    o = bpy.context.object; o.name = nome; o.scale = dim
    o.data.materials.append(m); return o


def cil(nome, loc, r, h, m, rot=(0, 0, 0), v=32):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=h, location=loc, rotation=rot, vertices=v)
    o = bpy.context.object; o.name = nome; o.data.materials.append(m); return o


def texto(t, loc, tam, m, rot=(math.pi / 2, 0, 0), alinha='CENTER', esp=.0):
    bpy.ops.object.text_add(location=loc, rotation=rot)
    o = bpy.context.object; o.data.body = t; o.data.size = tam; o.data.align_x = alinha; o.data.extrude = esp
    o.data.materials.append(m); return o


def camera(loc, alvo, lente=26):
    bpy.ops.object.camera_add(location=loc); c = bpy.context.object
    d = Vector(alvo) - Vector(loc); c.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    c.data.lens = lente; sc.camera = c; return c


def luz(tipo, loc, forca, cor=(1, 1, 1), tam=.3, alvo=None, angulo=None):
    bpy.ops.object.light_add(type=tipo, location=loc); l = bpy.context.object
    l.data.energy = forca; l.data.color = cor
    if tipo in ('POINT', 'SPOT'): l.data.shadow_soft_size = tam
    if tipo == 'AREA': l.data.size = tam
    if alvo: d = Vector(alvo) - Vector(loc); l.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    if angulo and tipo == 'SPOT': l.data.spot_size = angulo; l.data.spot_blend = .6
    return l


def porta(x, y, z0, larg, alt, eixo, m, mm, nova=False):
    """porta com batente e dois painéis; eixo 'x' = porta numa parede lateral (normal em x)."""
    esp = .05
    if eixo == 'x':
        caixa('batente', (x, y, z0 + alt / 2 + .03), (.06, larg + .12, alt + .08), mm)
        caixa('folha', (x + (.02 if x < 0 else -.02), y, z0 + alt / 2), (esp, larg, alt), m)
        for zz in (z0 + alt * .28, z0 + alt * .72):
            caixa('painel', (x + (.05 if x < 0 else -.05), y, zz), (.01, larg * .7, alt * .32), m)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.03, location=(x + (.07 if x < 0 else -.07), y + larg * .38, z0 + 1.0))
        bpy.context.object.data.materials.append(mat('mac', (.55, .45, .3, 1), .35, metal=1))
    else:
        caixa('batente', (x, y, z0 + alt / 2 + .03), (larg + .12, .06, alt + .08), mm)
        caixa('folha', (x, y - .02, z0 + alt / 2), (larg, esp, alt), m)
        for zz in (z0 + alt * .28, z0 + alt * .72):
            caixa('painel', (x, y - .05, zz), (larg * .7, .01, alt * .32), m)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.03, location=(x + larg * .38, y - .07, z0 + 1.0))
        bpy.context.object.data.materials.append(mat('mac', (.55, .45, .3, 1), .35, metal=1))


def corredor_base(noite=False):
    L, W, H = 7.2, 1.6, 2.7
    parede = mat('parede', (.5, .5, .44, 1), .9, ruido=.4, escala=3)
    rodape = mat('rodape', (.25, .2, .16, 1), .6)
    chao = madeira_mat('chao', (.34, .23, .15, 1), .45, 9)
    teto = mat('teto', (.6, .58, .54, 1), .95, ruido=.2, escala=2)
    caixa('chao', (0, L / 2, 0), (W, L + 1, .02), chao)
    caixa('teto', (0, L / 2, H), (W, L + 1, .02), teto)
    caixa('pE', (-W / 2, L / 2, H / 2), (.02, L + 1, H), parede)
    caixa('pD', (W / 2, L / 2, H / 2), (.02, L + 1, H), parede)
    caixa('fundo', (0, L, H / 2), (W, .02, H), parede)
    caixa('rE', (-W / 2 + .02, L / 2, .06), (.02, L + 1, .12), rodape)
    caixa('rD', (W / 2 - .02, L / 2, .06), (.02, L + 1, .12), rodape)
    madeira = mat('porta', (.3, .2, .13, 1), .55, ruido=.3, escala=20)
    batente = mat('batente', (.3, .21, .14, 1), .5)
    for i, y in enumerate((1.3, 3.0, 4.7)):
        porta(-W / 2 + .01, y + (.25 if i == 1 else 0), 0, .8, 2.05, 'x', madeira, batente)
        porta(W / 2 - .01, y + .5, 0, .8, 2.05, 'x', madeira, batente)
    # a sétima porta, no fim do corredor: tinta branca nova, lisa, brilhando de leve
    nova = mat('nova', (.86, .85, .8, 1), .22)
    porta(0, L - .01, 0, .82, 2.05, 'y', nova, mat('bat2', (.84, .83, .78, 1), .25), nova=True)
    return L, W, H


if CENA == 'corredor':
    L, W, H = corredor_base()
    bg.inputs['Color'].default_value = (.02, .025, .03, 1); bg.inputs['Strength'].default_value = .2
    # lâmpada amarela fraca perto da câmera, outra apagada no meio; luz fria vindo de uma janela ao fundo
    cil('fio', (0, 1.4, H - .15), .005, .3, mat('fio', (.05, .05, .05, 1)))
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.06, location=(0, 1.4, H - .33))
    bpy.context.object.data.materials.append(mat('bulbo', (1, .8, .5, 1), .3, emissao=(1, .75, .45, 1), forca=8))
    luz('POINT', (0, 1.4, H - .45), 28, (1, .72, .42), .08)
    luz('AREA', (0, L - 1.2, H - .05), 25, (.6, .72, 1), 1.0, alvo=(0, L - 1.2, 0))
    luz('POINT', (0, L - .6, 1.2), 6, (.7, .8, 1), .4)
    camera((.1, -.9, 1.5), (0, L, 1.1), 20)
elif CENA == 'porta':
    L, W, H = corredor_base(noite=True)
    bg.inputs['Color'].default_value = (.005, .008, .015, 1); bg.inputs['Strength'].default_value = .1
    # a luz azulada de uma tela acesa, vazando por baixo da sétima porta
    caixa('fresta', (0, L - .08, .006), (.78, .12, .004), mat('tela', (.4, .6, 1, 1), .5, emissao=(.45, .65, 1, 1), forca=40))
    luz('AREA', (0, L - .18, .02), 6, (.5, .68, 1), .6, alvo=(0, L - 3, 0))
    luz('POINT', (-.3, L - 4.5, 2.3), 9, (.55, .65, 1), .6)   # restinho de luar entrando por uma janela
    camera((.05, L - 3.4, 1.2), (0, L, .75), 30)
elif CENA == 'contrato':
    bg.inputs['Color'].default_value = (.01, .01, .012, 1); bg.inputs['Strength'].default_value = .2
    mesa = madeira_mat('mesa', (.36, .2, .1, 1), .4, 5)
    caixa('mesa', (0, 0, -.02), (3, 3, .04), mesa)
    papel = mat('papel', (.9, .88, .82, 1), .85, ruido=.08, escala=6)
    caixa('folha', (0, 0, .001), (.42, .594 / 1.0, .002), papel, rot=(0, 0, math.radians(-6)))
    tinta = mat('tinta', (.05, .05, .07, 1), .7)
    linhas = ['CONTRATO PARTICULAR DE', 'COMPRA E VENDA DE IMÓVEL']
    for i, t in enumerate(linhas):
        o = texto(t, (0, .22 - i * .03, .003), .022, tinta, rot=(0, 0, math.radians(-6)))
        o.data.font = bpy.data.fonts.load('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf') if os.path.exists('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf') else o.data.font
    import random; random.seed(4)
    cinza = mat('linhatxt', (.35, .35, .38, 1), .8)
    for i in range(16):   # linhas de texto do contrato
        w = .32 if i % 5 != 4 else .18
        c = caixa('lt', (0, 0, .0025), (w, .006, .0005), cinza)
        y = .13 - i * .022; x = -.02 - (.32 - w) / 2
        ang = math.radians(-6)
        c.location = (x * math.cos(ang) - y * math.sin(ang), x * math.sin(ang) + y * math.cos(ang), .0025); c.rotation_euler = (0, 0, ang)
    # assinatura (traço curvo azul) e linha de assinatura
    caixa('la', (.05, -.24, .0025), (.18, .002, .0005), cinza, rot=(0, 0, math.radians(-6)))
    azul = mat('azul', (.05, .1, .45, 1), .3)
    bpy.ops.curve.primitive_bezier_curve_add(location=(.05, -.225, .004)); cv = bpy.context.object
    cv.data.bevel_depth = .0012; cv.scale = (.07, .03, 1); cv.rotation_euler = (0, 0, math.radians(-6)); cv.data.materials.append(azul)
    # caneta
    cil('caneta', (.2, -.12, .008), .0075, .15, mat('canetac', (.9, .9, .92, 1), .3), rot=(0, math.pi / 2, math.radians(35)))
    cil('tampa', (.27, -.07, .008), .008, .04, azul, rot=(0, math.pi / 2, math.radians(35)))
    # chave antiga e argola
    latao = mat('latao', (.75, .58, .3, 1), .3, metal=1)
    bpy.ops.mesh.primitive_torus_add(location=(-.2, -.2, .004), major_radius=.025, minor_radius=.004); bpy.context.object.data.materials.append(latao)
    bpy.ops.mesh.primitive_torus_add(location=(-.16, -.19, .004), major_radius=.016, minor_radius=.0045); bpy.context.object.data.materials.append(latao)
    caixa('haste', (-.1, -.17, .004), (.09, .007, .005), latao, rot=(0, 0, math.radians(15)))
    caixa('dente', (-.06, -.165, .004), (.012, .02, .005), latao, rot=(0, 0, math.radians(15)))
    # jornais velhos dobrados no canto
    jornal = mat('jornal', (.78, .7, .52, 1), .9, ruido=.2, escala=10)
    for k in range(3):
        caixa('jn', (-.33 + k * .01, .22 - k * .012, .003 + k * .002), (.24, .32, .002), jornal, rot=(0, 0, math.radians(14 + k * 7)))
    texto('1979', (-.33, .3, .01), .03, tinta, rot=(0, 0, math.radians(28)))
    # abajur: luz quente de lado; contraluz fria da janela
    luz('SPOT', (-.6, .5, .7), 55, (1, .72, .45), .15, alvo=(0, 0, 0), angulo=math.radians(60))
    luz('AREA', (.8, -.6, .9), 6, (.6, .7, 1), .8, alvo=(0, 0, 0))
    camera((.05, -.55, .62), (-.02, .02, 0), 40)
elif CENA == 'fachada':
    bg.inputs['Color'].default_value = (.5, .54, .6, 1); bg.inputs['Strength'].default_value = .7
    chao = mat('calcada', (.5, .49, .47, 1), .9, ruido=.4, escala=12)
    caixa('calcada', (0, -1, -.05), (14, 6, .1), chao)
    caixa('rua', (0, -5, -.1), (14, 4, .1), mat('asfalto', (.12, .12, .13, 1), .9, ruido=.3, escala=20))
    reboco = mat('reboco', (.74, .68, .55, 1), .95, ruido=.55, escala=2.5)
    caixa('casa', (0, 2.5, 1.6), (8, 5, 3.2), reboco)
    # telhado de duas águas
    telha = mat('telha', (.48, .22, .14, 1), .7, ruido=.35, escala=25)
    caixa('telhaE', (-2.1, 2.5, 3.75), (4.6, 5.6, .12), telha, rot=(0, math.radians(-24), 0))
    caixa('telhaD', (2.1, 2.5, 3.75), (4.6, 5.6, .12), telha, rot=(0, math.radians(24), 0))
    me = bpy.data.meshes.new('oitao'); me.from_pydata([(-4, -.01, 3.2), (4, -.01, 3.2), (0, -.01, 4.62), (-4, 5, 3.2), (4, 5, 3.2), (0, 5, 4.62)], [], [(0, 1, 2), (3, 5, 4), (0, 3, 4, 1), (1, 4, 5, 2), (2, 5, 3, 0)])
    ob = bpy.data.objects.new('oitao', me); sc.collection.objects.link(ob); me.materials.append(reboco)
    madeira = mat('portaf', (.3, .2, .13, 1), .6, ruido=.3, escala=20)
    caixa('porta', (-.9, -.01, 1.05), (.95, .06, 2.1), madeira)
    vidro = mat('vidro', (.02, .025, .03, 1), .08)
    for x in (1.4, 3.0):   # janelas escuras com grade
        caixa('jan', (x, -.01, 1.7), (1.1, .05, 1.1), vidro)
        for k in range(5): caixa('grade', (x - .44 + k * .22, -.06, 1.7), (.02, .02, 1.12), mat('ferro', (.08, .08, .08, 1), .5, metal=.6))
    caixa('janE', (-2.8, -.01, 1.7), (1.0, .05, 1.0), vidro)
    # muro baixo e portão
    muro = mat('muro', (.72, .7, .66, 1), .95, ruido=.5, escala=5)
    caixa('muroE', (-2.7, -2.4, .6), (2.6, .2, 1.2), muro); caixa('muroD', (2.7, -2.4, .6), (2.6, .2, 1.2), muro)
    ferro = mat('ferro2', (.1, .1, .1, 1), .5, metal=.5)
    for k in range(14): caixa('portao', (-1.3 + k * .2, -2.4, .8), (.025, .025, 1.6), ferro)
    caixa('portaoT', (0, -2.4, 1.58), (2.8, .04, .04), ferro)
    # placa VENDE-SE presa no portão
    placa = mat('placa', (.95, .93, .88, 1), .5)
    caixa('placa', (.7, -2.48, 1.1), (.9, .02, .55), placa)
    verm = mat('verm', (.75, .06, .05, 1), .5)
    texto('VENDE-SE', (.7, -2.5, 1.17), .17, verm)
    texto('TRATAR NO LOCAL', (.7, -2.5, .97), .075, mat('pt', (.1, .1, .1, 1), .6))
    luz('SUN', (0, -5, 8), 1.3, (1, .85, .7))
    sol = bpy.context.object; sol.rotation_euler = (math.radians(50), 0, math.radians(-35)); sol.data.angle = math.radians(8)
    camera((1.6, -7.5, 1.55), (0.2, 0, 1.45), 30)

bpy.ops.render.render(write_still=True)
print('OK', sc.render.filepath)
