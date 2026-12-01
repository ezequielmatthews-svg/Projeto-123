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
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)   # texturas em metros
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
    # rua de bairro de periferia, fim de tarde: a casa 117 (térrea, muro alto, laje com caixa d'água),
    # o bar no sobrado de tijolo à esquerda, a casa amarela de telha de fibrocimento à direita, poste e fios
    import random; random.seed(7)
    nt = world.node_tree; sky = nt.nodes.new('ShaderNodeTexSky'); sky.sky_type = 'NISHITA'
    sky.sun_elevation = math.radians(9); sky.sun_rotation = math.radians(250); sky.air_density = 1.6; sky.dust_density = 3.0
    nt.links.new(sky.outputs['Color'], bg.inputs['Color']); bg.inputs['Strength'].default_value = .18

    def pintada(nome, cor, umid=.45, escala=3.0, rough=.92):
        m = bpy.data.materials.new(nome); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF']
        tc = t.nodes.new('ShaderNodeTexCoord'); sep = t.nodes.new('ShaderNodeSeparateXYZ'); t.links.new(tc.outputs['Object'], sep.inputs[0])
        # umidade subindo do chão + sujeira escorrida
        mr = t.nodes.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = -.5; mr.inputs['From Max'].default_value = -.15
        t.links.new(sep.outputs['Z'], mr.inputs['Value'])
        n = t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = escala; n.inputs['Detail'].default_value = 10
        n2 = t.nodes.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = 40; n2.inputs['Detail'].default_value = 6
        mx = t.nodes.new('ShaderNodeMath'); mx.operation = 'MULTIPLY'; t.links.new(mr.outputs[0], mx.inputs[0]); t.links.new(n.outputs['Fac'], mx.inputs[1])
        r = t.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = .12; r.color_ramp.elements[1].position = .55
        r.color_ramp.elements[0].color = tuple(c * (1 - umid) for c in cor[:3]) + (1,); r.color_ramp.elements[1].color = cor
        t.links.new(mx.outputs[0], r.inputs['Fac']); t.links.new(r.outputs['Color'], b.inputs['Base Color'])
        bm = t.nodes.new('ShaderNodeBump'); bm.inputs['Strength'].default_value = .12; t.links.new(n2.outputs['Fac'], bm.inputs['Height']); t.links.new(bm.outputs['Normal'], b.inputs['Normal'])
        b.inputs['Roughness'].default_value = rough
        return m

    def tijolo():
        m = bpy.data.materials.new('tijolo'); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF']
        tc = t.nodes.new('ShaderNodeTexCoord'); br = t.nodes.new('ShaderNodeTexBrick')
        sx = t.nodes.new('ShaderNodeSeparateXYZ'); t.links.new(tc.outputs['Object'], sx.inputs[0]); ad = t.nodes.new('ShaderNodeMath'); t.links.new(sx.outputs['X'], ad.inputs[0]); t.links.new(sx.outputs['Y'], ad.inputs[1])
        cb = t.nodes.new('ShaderNodeCombineXYZ'); t.links.new(ad.outputs[0], cb.inputs['X']); t.links.new(sx.outputs['Z'], cb.inputs['Y']); t.links.new(cb.outputs[0], br.inputs['Vector'])
        br.inputs['Color1'].default_value = (.58, .27, .15, 1); br.inputs['Color2'].default_value = (.47, .21, .12, 1); br.inputs['Mortar'].default_value = (.62, .6, .55, 1)
        br.inputs['Scale'].default_value = 1.0; br.inputs['Mortar Size'].default_value = .012; br.inputs['Brick Width'].default_value = .29; br.inputs['Row Height'].default_value = .19
        t.links.new(br.outputs['Color'], b.inputs['Base Color'])
        bm = t.nodes.new('ShaderNodeBump'); bm.inputs['Strength'].default_value = .5; bm.invert = True; t.links.new(br.outputs['Fac'], bm.inputs['Height']); t.links.new(bm.outputs['Normal'], b.inputs['Normal'])
        b.inputs['Roughness'].default_value = .95; return m

    def ondulado(nome, cor, escala=14, rough=.7, metal=0.0, eixo='X'):
        m = bpy.data.materials.new(nome); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF']
        tc = t.nodes.new('ShaderNodeTexCoord'); w = t.nodes.new('ShaderNodeTexWave'); w.bands_direction = eixo; w.inputs['Scale'].default_value = escala
        t.links.new(tc.outputs['Object'], w.inputs['Vector'])
        n = t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 6
        r = t.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = tuple(c * .55 for c in cor[:3]) + (1,); r.color_ramp.elements[1].color = cor
        t.links.new(n.outputs['Fac'], r.inputs['Fac']); t.links.new(r.outputs['Color'], b.inputs['Base Color'])
        bm = t.nodes.new('ShaderNodeBump'); bm.inputs['Strength'].default_value = .6; t.links.new(w.outputs['Fac'], bm.inputs['Height']); t.links.new(bm.outputs['Normal'], b.inputs['Normal'])
        b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal; return m

    def fio(pts, esp=.007):
        cd = bpy.data.curves.new('fio', 'CURVE'); cd.dimensions = '3D'; cd.bevel_depth = esp
        sp = cd.splines.new('NURBS'); sp.points.add(len(pts) - 1)
        for i, p in enumerate(pts): sp.points[i].co = (*p, 1)
        sp.use_endpoint_u = True; sp.order_u = 3
        o = bpy.data.objects.new('fio', cd); sc.collection.objects.link(o); cd.materials.append(preto); return o

    def queda(a, b, sag=.5):
        mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, (a[2] + b[2]) / 2 - sag)
        return fio([a, mid, b])

    preto = mat('preto', (.02, .02, .02, 1), .5)
    concreto = mat('concreto', (.55, .54, .5, 1), .95, ruido=.45, escala=9)
    chapisco = mat('chapisco', (.6, .58, .54, 1), .98, ruido=.5, escala=30)
    ferrugem = mat('ferrug', (.35, .16, .08, 1), .9, ruido=.4, escala=12)
    ferro = mat('ferro', (.12, .12, .12, 1), .55, metal=.4)
    vidro = mat('vidro', (.03, .035, .04, 1), .1)
    vergalhao = mat('verga', (.3, .17, .1, 1), .7, metal=.5)

    # chão: asfalto remendado, meio-fio, calçada quebrada
    asf = mat('asfalto', (.11, .11, .115, 1), .88, ruido=.45, escala=6)
    caixa('rua', (0, -6, -.05), (40, 9, .1), asf)
    caixa('remendo', (2.5, -4.2, -.002), (2.2, 1.4, .01), mat('remendo', (.07, .07, .075, 1), .8))
    caixa('guia', (0, -1.75, .03), (40, .15, .2), concreto)
    caixa('calcada', (0, -.9, .05), (40, 1.6, .1), mat('calc', (.5, .49, .46, 1), .95, ruido=.55, escala=4))
    for k in range(0):   # mato nas frestas (desligado: parecia cone) e na beira do muro
        x = random.uniform(-12, 12); y = random.choice([random.uniform(-.15, -.02), random.uniform(-1.6, -1.5)])
        bpy.ops.mesh.primitive_cone_add(vertices=5, radius1=random.uniform(.04, .1), depth=random.uniform(.1, .35), location=(x, y, .15))
        o = bpy.context.object; o.rotation_euler = (random.uniform(-.3, .3), random.uniform(-.3, .3), 0)
        o.data.materials.append(mat('mato', (random.uniform(.12, .2), random.uniform(.22, .32), .06, 1), .8))

    # ---- casa 117 (centro): muro alto chapiscado pintado, portão de chapa da garagem, portãozinho de grade
    verde = pintada('verde', (.3, .6, .5, 1))
    caixa('muro117a', (-1.9, 0, 1.0), (3.2, .18, 2.0), verde)     # parte do muro à esquerda do portão social
    caixa('muro117b', (2.95, 0, 1.0), (1.1, .18, 2.0), verde)
    caixa('pilar', (1.95, 0, 1.05), (.25, .24, 2.1), verde)
    # portão basculante de chapa, branco descascando com ferrugem
    caixa('portao', (-1.9, -.1, 1.0), (2.9, .05, 1.85), ondulado('chapa', (.36, .14, .1, 1), 22, .55, .2, 'X'))
    for k in range(6): caixa('ferrugem', (-3.1 + k * .48, -.13, .15 + random.uniform(0, .2)), (random.uniform(.1, .3), .01, random.uniform(.1, .35)), ferrugem)
    # portão social de grade
    for k in range(9): caixa('grade', (.25 + k * .17, -.05, .95), (.022, .022, 1.85), ferro)
    for z in (.1, 1.0, 1.85): caixa('gradeH', (.93, -.05, z), (1.45, .03, .03), ferro)
    caixa('fundoPortao', (.93, .9, 1.0), (1.4, .05, 2.0), pintada('sombra', (.2, .22, .2, 1)))
    # casa térrea atrás do muro: janela com grade e laje
    caixa('casa117', (0, 4.0, 1.5), (7.0, 7.6, 3.0), verde)
    caixa('janela', (-1.2, .18, 2.35), (1.2, .04, .8), vidro)
    for k in range(6): caixa('gj', (-1.7 + k * .2, .14, 2.35), (.02, .02, .82), ferro)
    caixa('laje', (0, 4.0, 3.08), (7.1, 7.7, .16), concreto)
    for x in (-3.4, 3.4):   # ferros pra cima, esperando o segundo andar
        for d in (-.06, .06):
            cil('verg', (x + d, .3, 3.5), .006, .8, vergalhao)
    cil('caixadagua', (1.6, 2.5, 3.6), .55, .9, mat('fortlev', (.12, .3, .75, 1), .45), v=48)
    cil('tampa', (1.6, 2.5, 4.07), .57, .06, mat('tampa', (.1, .26, .66, 1), .45), v=48)
    # placa VENDE-SE amarrada na grade e o número pintado no muro
    caixa('placa', (.95, -.1, 1.25), (.9, .015, .55), mat('placa', (.95, .94, .9, 1), .5))
    verm = mat('verm', (.78, .05, .04, 1), .45)
    texto('VENDE-SE', (.95, -.12, 1.33), .2, verm)
    texto('TRATAR NO LOCAL', (.95, -.12, 1.08), .075, mat('pt', (.08, .08, .08, 1), .6))
    texto('117', (2.95, -.1, 1.45), .36, mat('num', (.1, .1, .12, 1), .6))

    # ---- vizinho da esquerda: sobrado de tijolo aparente, bar embaixo com porta de enrolar
    tij = tijolo()
    caixa('sobrado', (-7.3, 2.5, 2.9), (4.4, 5.0, 5.8), tij)
    caixa('vigaT', (-7.3, -.01, 2.9), (4.45, .04, .22), concreto)
    caixa('enrolar', (-7.9, -.02, 1.2), (2.6, .04, 2.4), ondulado('aco', (.5, .52, .54, 1), 30, .45, .6, 'Z'))
    caixa('barpintura', (-7.3, -.03, 2.55), (4.3, .02, .4), mat('faixa', (.85, .7, .15, 1), .8))
    texto('BAR DO NENÊ', (-7.3, -.05, 2.45), .24, mat('ltr', (.6, .05, .05, 1), .6))
    caixa('portinha', (-5.8, -.02, 1.05), (.8, .04, 2.1), mat('portinha', (.08, .08, .09, 1), .5))
    for x in (-8.6, -6.6):
        caixa('jan2', (x, -.02, 4.3), (1.0, .04, 1.0), vidro)   # janela sem esquadria ainda
    caixa('laje2', (-7.3, 2.5, 5.86), (4.5, 5.1, .14), concreto)
    for x in (-9.4, -5.2): cil('verg2', (x, .1, 6.3), .006, .8, vergalhao)
    for k, c in enumerate([(.8, .2, .2, 1), (.2, .4, .8, 1), (.95, .9, .8, 1), (.9, .7, .1, 1)]):   # roupa no varal da laje
        caixa('roupa', (-8.6 + k * .6, .5, 6.25), (.4, .02, .5), mat('roupa%d' % k, c, .9), rot=(0, 0, .05 * k))
    fio([(-9.3, .5, 6.55), (-7.3, .5, 6.45), (-5.4, .5, 6.55)], .004)
    cil('cerveja', (-4.9, -.4, .55), .3, .9, mat('engr', (.12, .3, .1, 1), .6))   # engradado (simplificado) na calçada

    # ---- vizinho da direita: casa amarela, muro baixo com grade, telhado de fibrocimento, parabólica
    amarela = pintada('amarela', (.9, .68, .2, 1), .4)
    caixa('murob', (6.4, 0, .5), (4.6, .18, 1.0), amarela)
    for k in range(22): caixa('gradeb', (4.25 + k * .2, 0, 1.45), (.02, .02, .9), ferro)
    caixa('gradebT', (6.4, 0, 1.9), (4.6, .03, .03), ferro)
    caixa('casaAm', (6.4, 3.5, 1.4), (4.6, 4.5, 2.8), amarela)
    caixa('janAm', (6.0, 1.24, 1.6), (1.3, .04, 1.0), vidro)
    caixa('portaAm', (7.6, 1.24, 1.05), (.85, .04, 2.1), mat('portaAm', (.35, .2, .1, 1), .6))
    caixa('telhado', (6.4, 3.2, 3.15), (5.0, 5.3, .05), ondulado('fibro', (.55, .56, .55, 1), 18, .85, 0, 'X'), rot=(math.radians(-8), 0, 0))
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.45, location=(5.0, 2.6, 3.9)); pr = bpy.context.object
    pr.scale = (1, .25, 1); pr.rotation_euler = (math.radians(20), 0, math.radians(-15)); pr.data.materials.append(mat('parab', (.75, .75, .72, 1), .4, metal=.3))

    # ---- vizinho mais à direita (só um pedaço): casa rosa
    caixa('rosa', (11.2, 2.0, 1.6), (4.8, 4.5, 3.2), pintada('rosa', (.78, .5, .5, 1)))

    # ---- poste de concreto, transformador e a fiação
    bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=.16, radius2=.09, depth=9, location=(-3.3, -1.45, 4.5)); bpy.context.object.data.materials.append(concreto)
    caixa('cruzeta', (-3.3, -1.45, 8.3), (1.6, .1, .1), concreto)
    cil('trafo', (-3.3, -1.2, 7.2), .32, .8, mat('trafo', (.4, .42, .42, 1), .5, metal=.5))
    for dz, sag in ((8.35, .45), (8.1, .5), (7.6, .6), (6.9, .7)):
        queda((-3.3, -1.45, dz), (14, -1.5, dz - .3), sag); queda((-3.3, -1.45, dz), (-16, -1.4, dz - .2), sag * .8)
    for x in (-1.0, -6.0, 5.5):   # ramais caindo pras casas
        queda((-3.3, -1.45, 7.4), (x, .1, 2.9 if x != -6.0 else 5.4), .35)
    queda((-3.3, -1.45, 6.0), (16, -12, 6.5), 1.0)   # um fio cruzando a rua

    luz('SUN', (0, -5, 8), 5.5, (1, .76, .52))
    sol = bpy.context.object; sol.rotation_euler = (math.radians(81), 0, math.radians(-115)); sol.data.angle = math.radians(1.5)
    camera((.4, -7.6, 1.6), (-.6, 0, 2.9), 22)

bpy.ops.render.render(write_still=True)
print('OK', sc.render.filepath)
