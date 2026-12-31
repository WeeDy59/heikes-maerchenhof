"""Titelbild fürs Hauptmenü: Heike mit Hund und Katze vor See, Häuschen und Mühle, im Sommer oder verschneit.

Aufruf mit installiertem Blender, danach mit normalem Python (Pillow, numpy) den Himmel dahinter setzen:
  OUT=<Ordner> blender -b --factory-startup -P titelbild.py -- sommer|winter [Breite Höhe Strahlen]
  python titelbild.py <Ordner>/titel_sommer.png <Ziel.jpg>
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
try:
    import bpy
except ImportError:
    bpy = None


def szene(winter, W_, H_, spp):
    import kit, land
    from land import np, math, Vector, rgb, mix, G, T, R, Sc, S2, noise, sm, mesh, blades, place, person, HEIKE, D, picket, tree, bush, fir, flower, rock, TREES, PINK, WHITE, HONEY, LAV, LEAF, BERRY, sun, cam_persp, soil_, reed, lilypad, W2
    import plants, buildings, animals
    kit.reset()

    # ---- Grafikkarte benutzen, falls vorhanden
    s = bpy.context.scene
    try:
        pr = bpy.context.preferences.addons['cycles'].preferences
        for art in ('OPTIX', 'CUDA'):
            try:
                pr.compute_device_type = art
                pr.get_devices()
                if any(x.type == art for x in pr.devices):
                    for x in pr.devices: x.use = x.type == art
                    s.cycles.device = 'GPU'
                    break
            except Exception: pass
    except Exception: pass

    # ---- Schnee: legt sich auf alles, was nach oben zeigt. Figuren bleiben frei davon.
    schnee = dict(an=winter)
    alt, fertig = kit.mat, {}
    ohne = {'skin', 'fur', 'cloth', 'hair', 'eye', 'flat', 'glow', 'glass', 'water', 'fruit', 'metal'}

    def mat(kind):
        if not schnee['an'] or kind in ohne: return alt(kind)
        if kind in fertig: return fertig[kind]
        m = alt(kind).copy(); m.name = kind + '_schnee'; nt = m.node_tree; N, L = nt.nodes, nt.links
        p = [n for n in N if n.type == 'BSDF_PRINCIPLED'][0]; base = p.inputs['Base Color'].links[0].from_socket
        ziele = [l.to_socket for l in L if l.from_socket == base and l.to_node.type in ('BSDF_PRINCIPLED', 'BSDF_TRANSLUCENT') and l.to_socket.name in ('Base Color', 'Color')]
        geo = N.new('ShaderNodeNewGeometry'); sep = N.new('ShaderNodeSeparateXYZ'); L.new(geo.outputs['Normal'], sep.inputs[0])
        nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 3.2; nz.inputs['Detail'].default_value = 3; L.new(geo.outputs['Position'], nz.inputs['Vector'])
        ad = N.new('ShaderNodeMath'); ad.operation = 'MULTIPLY_ADD'; L.new(nz.outputs[0], ad.inputs[0]); ad.inputs[1].default_value = .55; L.new(sep.outputs['Z'], ad.inputs[2])
        mr = N.new('ShaderNodeMapRange'); mr.interpolation_type = 'SMOOTHSTEP'
        a, b = dict(leaf=(.30, .85), shingle=(.62, .92), wood=(.95, 1.2), stone=(.75, 1.05), plaster=(.9, 1.1), straw=(.6, .95), soil=(.5, .9)).get(kind, (.8, 1.1))
        mr.inputs[1].default_value = a; mr.inputs[2].default_value = b; L.new(ad.outputs[0], mr.inputs[0])
        mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; L.new(mr.outputs[0], mx.inputs[0]); L.new(base, mx.inputs[6]); mx.inputs[7].default_value = (.86, .90, .97, 1)
        for z in ziele: L.new(mx.outputs[2], z)
        fertig[kind] = m
        return m
    kit.mat = mat; land.mat = mat

    def frei(fn):
        """Figuren ohne Schnee bauen"""
        merk = schnee['an']; schnee['an'] = False
        fn(); schnee['an'] = merk

    # ---- Gelände: a = rechts, d = Tiefe
    r = np.random.RandomState(11); g = G(11); N = noise(8, .35); N2 = noise(28, 1.5); Nh = noise(48, .16)
    A = np.array([1, 1]) / S2; Dp = np.array([-1, 1]) / S2; L2 = lambda a, d: (a * A[0] + d * Dp[0], a * A[1] + d * Dp[1])
    HAUS = (1.0, 9.6)
    weg = lambda d: 0.95 - .55 * np.sin((d + 3) * .34) * sm(9, -2, d)
    see = lambda a, d: np.hypot((a + 4.6) / 4.3, (d - 6.6) / 2.7) + .16 * (N(a * 1.3, d * 1.3) - .5)

    def H(a, d):
        h = .08 * N(a, d) + sm(12, 28, d) * (.3 + 2.4 * Nh(a, d * .35)) + sm(28, 62, d) * (.5 + 4.6 * Nh(a * .5 + 4, 0 * d)) + 1.5 * np.exp(-(((a - 10.2) / 5.2) ** 2 + ((d - 15.5) / 4.5) ** 2))
        return h - .55 * sm(1.10, .82, see(a, d))

    def C(a, d):
        w2 = N2(a, d)
        if winter:
            c = rgb('e9f0fb') * (.90 + .14 * N(a, d))[..., None]; pfad = rgb('c9b8a2')
        else:
            t = np.clip(N(a, d) * 1.3 - .15, 0, 1)[..., None]; K = np.array([.62, .62, .46]); c = rgb('6fae35') * K * (1 - t) + rgb('a9cf45') * K * t; pfad = rgb('cfa468')
        q = (sm(.56, .36, np.abs(a - weg(d)) + .2 * (w2 - .5)) * (d < HAUS[1] - 1.2))[..., None] * (.62 if winter else 1)
        c = c * (1 - q) + pfad * (.85 + .3 * N2(a * 2, d * 2))[..., None] * q
        u = sm(1.12, .98, see(a, d))[..., None]; c = c * (1 - u) + (rgb('9a8f78') if winter else rgb('c8b27a')) * u
        m = sm(16, 60, d)[..., None] * .7
        return c * (1 - m) + (rgb('c9d4ea') if winter else rgb('8fae88') * .7) * m
    u = np.linspace(0, 1, 340); d_ = -7 + u ** 2.2 * 75; nx = 380; AA = np.linspace(-1, 1, nx)[None] * (9 + (d_[:, None] + 7) * .95); DD = np.tile(d_[:, None], (1, nx)); X, Y = L2(AA, DD)
    i = (np.arange(339)[:, None] * nx + np.arange(nx - 1)[None]).ravel()
    schnee['an'] = False
    mesh(np.stack([X, Y, H(AA, DD)], -1).reshape(-1, 3), np.stack([i, i + 1, i + nx + 1, i + nx], 1), C(AA, DD).reshape(-1, 3), 'plaster')
    # Wasser, im Winter zugefroren
    ww = np.array([(L2(-4.6 + 5.6 * math.cos(t), 6.6 + 3.6 * math.sin(t))) for t in np.linspace(0, 2 * math.pi, 48, endpoint=False)]); m_ = np.concatenate([np.c_[ww, np.full(48, -.17)], [[*L2(-4.6, 6.6), -.17]]])
    mesh(m_, np.array([(k, (k + 1) % 48, 48) for k in range(48)]), np.tile(rgb('cfe4f4') if winter else rgb('4fa6c8'), (49, 1)), 'water')
    n = 130000 if winter else 330000
    d = -6.5 + r.rand(n) ** 1.8 * 32; a = r.uniform(-1, 1, n) * (8 + (d + 7) * .9)
    k = ((np.abs(a - weg(d)) + .2 * (N2(a, d) - .5) > .46) | (d > HAUS[1] - 1.2)) & (see(a, d) > 1.10)
    if winter: k &= N2(a * .6, d * .6) > .53
    a, d = a[k], d[k]; X, Y = L2(a, d)
    hal = (.05 + .09 * N2(a * .8, d * .8) ** 2) * (1 + .03 * np.maximum(d, 0)) * (.8 if winter else 1)
    blades(np.stack([X, Y, H(a, d)], 1), hal, (np.tile(rgb('dfe7f2'), (len(a), 1)) if winter else C(a, d)) * r.uniform(.85, 1.15, len(a))[:, None], 8, wd=.028)
    schnee['an'] = winter

    z = lambda a, d: float(H(np.array(float(a)), np.array(float(d))))
    at = lambda fn, a, d, sc=1, rz=0: place(fn, *L2(a, d), z(a, d) - .02, sc, rz)

    # ---- Häuschen, Mühle, Scheune
    at(buildings.farmhouse, *HAUS, 1.42); at(buildings.barn, -7.6, 15.8, 1.35)
    if W_ >= H_: at(lambda: buildings.mill(), 10.4, 15.5, 1.75); at(land.blades_, 10.4, 15.5, 1.75)  # im Hochformat wäre nur ein Flügel zu sehen
    at(buildings.well, 6.3, 5.0, 1.0)

    # ---- Heike mit Hund, Katze und Pünktchen
    kleid = dict(HEIKE, hat='muetze', hatc=rgb('d8434a')) if winter else dict(HEIKE, hat='stroh')
    frei(lambda: at(lambda: person(kleid, dict(arms=((22, 16), (158, 34)), mouth='lach', sway=6, head=(-2, 4)), yaw=40), 2.75, -2.75, 2.35))
    if winter:
        def warm():
            w = G(7); w.push(R(0, 0, 40)); rot, hell = rgb('d8434a'), rgb('fff0d8')
            for k in range(26):  # Strickschal aus dicken Maschen
                t = k * 2 * math.pi / 26; w.ball(.098 * math.cos(t), -.004 + .088 * math.sin(t), .628, .030, .030, .036, col=rot if k // 2 % 2 else hell, kind='cloth', rot=(0, 0, math.degrees(t)), n=9)
            for j in range(7): w.ball(.062 + .004 * j, -.098 - .012 * min(j, 4), .600 - .032 * j, .036, .018, .022, col=rot if j // 2 % 2 else hell, kind='cloth', n=9)
            for k in range(12): t = k * 2 * math.pi / 12; w.ball(.022 * math.cos(t), .02 + .022 * math.sin(t), .985 + .012 * (k % 3), .034, col=hell, kind='cloth', n=8)
            w.pop(); w.build()
        frei(lambda: at(warm, 2.75, -2.75, 2.35))
    frei(lambda: at(lambda: animals.hund(0), 1.30, -2.65, 1.80, 28))
    frei(lambda: at(lambda: animals.katze(0), 4.10, -2.75, 1.85, -6))
    frei(lambda: at(lambda: animals.huhn(0), -.75, .4, 1.25, 25)); frei(lambda: at(lambda: animals.huhn(2), -1.7, 1.3, 1.2, 60))
    frei(lambda: at(lambda: animals.kaninchen(0), 4.7, .9, 1.3, 0))
    if not winter:
        for (a, d_, rz) in ((-4.0, 6.0, 40), (-5.6, 7.1, -20)): frei(lambda: place(lambda: animals.ente(0, True), *L2(a, d_), -.20, 1.35, rz))

    # ---- Zaun, Beete, Schmuck
    at(D['laterne'], -.35, 2.6, 1.35); at(D['laterne'], 2.35, 5.2, 1.3)
    zaun = 1.6
    g.push(T(*L2(4.2, zaun), z(4.2, zaun)) @ R(0, 0, 45)); picket(g, (0, 0, 0), (9, 0, 0), .62, WHITE); g.pop()
    frei(lambda: place(lambda: animals.puenktchen(0), *L2(5.05, zaun), z(5.05, zaun) + .60, 1.5, 20))
    if winter:
        at(D['schneemann'], 6.35, -.6, 1.75, 30); at(D['lichterbaum'], -1.6, 9.2, 1.7, 0); at(D['lichterbaum'], 7.6, 3.6, 1.5, 0)
    else:
        for i in range(7):
            for j, c in enumerate(('walderdbeere', 'walderdbeere')): x, y = L2(5.6 + i * 1.0 + .3 * j, -1.6 + j * 1.15); place(lambda: (soil_(), plants.crop(c, 3).build()), x, y, z(5.6 + i, -1.6 + j), .98, 45)
        for i in range(9): x, y = L2(5.3 + i * .92, 2.5); place(lambda: plants.crop('sonnenblume', 3).build(), x, y, z(5.3 + i * .92, 2.5), 1.25, 45)

    # ---- Bäume, Büsche, Blumen
    laub = [rgb('6fb03a'), rgb('6fa84a'), rgb('7ab03a')] if not winter else [rgb('9fb0a8')] * 3
    tr = [land.Proto(lambda g, s=s, b=b, f=f: tree(g, 1.6, .78, laub[s], s, bloom=b, fruit=f, n=2400)) for s, (b, f) in enumerate(((None, None if winter else TREES['apfelbaum'][2]), (None if winter else rgb('ffc3d8'), None), (None, None)))]
    fi = land.Proto(lambda g: fir(g)); bu = [land.Proto(lambda g, b=b: bush(g, 0, 0, .42, rgb('6aa83a') if not winter else rgb('8fa79a'), None if winter else b)) for b in (PINK, WHITE, rgb('ffd36a'))]
    put = lambda p, a, d, s: p.put(*L2(a, d), z(a, d) - .03, s * r.uniform(.9, 1.12), r.uniform(0, 360))
    put(tr[1], -8.6, 2.2, 2.1); put(tr[0], 8.9, 5.6, 1.9); put(tr[1], 5.4, 11.8, 1.9); put(tr[2], -3.2, 12.0, 1.8); put(tr[0], -10.6, 9.8, 2.1); put(fi, 14.4, 11.0, 2.0)
    for i in range(170):
        d = r.uniform(17, 52); a = r.uniform(-1, 1) * (9 + d * .85)
        if d < 23 and (-10.5 < a < -4.6 or 6.5 < a < 14.5): continue
        put(fi if i % 3 == 0 or winter and i % 3 == 1 else tr[i % 3], a, d, 1.3)
    for i in range(12): put(bu[i % 3], HAUS[0] + (-3.6 + i * .28 if i < 6 else 1.9 + (i - 6) * .34), HAUS[1] - 1.55 + r.uniform(-.15, .15), 1.15)
    for i in range(11): put(bu[i % 3], 4.6 + i * .85, zaun + .55, 1.0)
    for i in range(6): put(bu[i % 3], -7.4 + i * .5, -2.6 - i * .22, 1.35)
    for t in np.linspace(.2, 6.2, 26):
        a, d = -4.6 + 4.75 * math.cos(t), 6.6 + 3.0 * math.sin(t); x, y = L2(a, d)
        if int(t * 10) % 3 == 0: rock(g, x, y, z(a, d), .20 + .1 * r.rand())
        elif not winter: reed(g, x, y, z(a, d), .75)
    if not winter:
        for (a, d) in ((-2.4, 5.4), (-2.9, 5.0), (-6.4, 5.4), (-3.1, 7.7)): lilypad(g, *L2(a, d), -.16, .26, True)
        fl = [land.Proto(lambda g, c=c: [flower(g, (0, 0, .14), .075, c, 6), g.tube([(0, 0, 0), (0, 0, .14)], .008, .007, LEAF, 'leaf', n=4)]) for c in (WHITE, PINK, HONEY, LAV)]
        for i in range(460):
            d = -3.9 + r.rand() ** 1.5 * 13; a = r.uniform(-1, 1) * (7 + d * .7)
            if abs(a - weg(d)) < .72 and d < 8.4 or 5.0 < a and d < 3 or see(a, d) < 1.15: continue
            put(fl[i % 4], a, d, r.uniform(.6, 1.05))
    g.build()

    # ---- Licht
    if winter:
        sun(1.9, (-1.35, -.55, .62), (1, .66, .52), .50, (.50, .58, 1.0))
        def lampe(a, d, h, e, rad=.10, c=(1, .62, .26)):
            l = bpy.data.lights.new('l', 'POINT'); l.energy = e; l.color = c; l.shadow_soft_size = rad; o = bpy.data.objects.new('l', l); o.location = (*L2(a, d), z(a, d) + h); s.collection.objects.link(o)
        lampe(-.35, 2.6, 1.62, 75); lampe(2.35, 5.2, 1.58, 75); lampe(HAUS[0] - .3, HAUS[1] - 2.2, 1.3, 95); lampe(HAUS[0] + 2.2, HAUS[1] - 1.8, 1.4, 60); lampe(9.4, 13.4, 1.6, 90); lampe(-6.4, 13.8, 1.5, 80)
        lampe(1.6, -5.2, 2.2, 55, .8, (1, .80, .62))  # warmes Licht auf Heike und die Tiere
    else:
        sun(4.1, (-1.35, -.55, .95), (1, .78, .50), .66, (.80, .76, .98))
    if H_ > W_: cam_persp((*(np.array(L2(3.0, -11.5))), 3.25), (*(np.array(L2(2.3, 6))), .55), 42)  # Hochformat für die Webseite auf dem Handy
    else: cam_persp((*(np.array(L2(.6, -11.5))), 3.25), (*(np.array(L2(.6, 6))), 1.10), 58)
    s.render.resolution_x = W_; s.render.resolution_y = H_; s.render.resolution_percentage = 100; s.cycles.samples = spp
    s.render.filepath = os.path.join(kit.OUT, 'titel_' + ('winter' if winter else 'sommer') + '.png'); bpy.ops.render.render(write_still=True)


def himmel(quelle, ziel):
    """Himmel hinter das berechnete Bild setzen und die Farben wie bei den übrigen Landschaften abstimmen."""
    import numpy as np
    from PIL import Image, ImageFilter
    from sky import sky, grade, paper
    A = np.asarray(Image.open(quelle).convert('RGBA'), float); hh, w = A.shape[:2]; a = A[..., 3:] / 255
    I = A[..., :3] * a + sky(w, hh, hh * .30, 6 if 'winter' in os.path.basename(quelle) else 1) * (1 - a)
    if 'winter' in os.path.basename(quelle):  # Lichter leuchten ein wenig
        hell = np.clip(I - 215, 0, 40) / 40 * np.array([255, 205, 130]) * (A[..., 0:1] > A[..., 2:3] + 18)
        glanz = np.asarray(Image.fromarray(np.clip(hell, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(w / 130)), float)
        I = 255 - (255 - I) * (1 - np.clip(glanz * .55, 0, 255) / 255)
    I = np.clip(grade(I) + paper(hh, w, 1.4), 0, 255).astype(np.uint8)
    Image.fromarray(I).save(ziel, quality=93, subsampling=0); print('gespeichert:', ziel, w, hh)


if __name__ == '__main__':
    if bpy is not None:
        z_ = sys.argv[sys.argv.index('--') + 1:]
        szene(z_[0] == 'winter', *([int(x) for x in z_[1:4]] if len(z_) > 3 else [1920, 900, 96]))
    else: himmel(*sys.argv[1:3])
