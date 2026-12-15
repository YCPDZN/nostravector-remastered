"""Young Thomas Hawthorne (16, New London 2090) in NOSTRAVECTOR's own art style.
Starts from the adult Terra Imperia model (assets/models/terra_imperia/thomas_hawthorne.glb) and gives him the look he has in the
Orion prequel (ORION: The Third World War): rust-red armour plates over a dark olive undersuit, olive webbing, brown boots,
short black hair, blue eyes, a clean-shaven face. The beard, moustache, cheek scar, brow lines and the three service bars go:
he has not earned any of them yet. Geometry is otherwise untouched, so the parts keep their names and haw_rig.py still rigs him.
Usage: python3 young_thomas.py assets/models/terra_imperia/thomas_hawthorne.glb assets/models/terra_imperia/thomas_hawthorne_young.glb"""
import json, re, struct, sys
import numpy as np

src, dst = sys.argv[1:3]
b = open(src, 'rb').read(); jl = struct.unpack('<I', b[12:16])[0]; J = json.loads(b[20:20 + jl]); o = 20 + jl
bl = struct.unpack('<I', b[o:o + 4])[0]; BIN = b[o + 8:o + 8 + bl]
assert J['nodes'][0].get('name') == 'Thomas Hawthorne', 'expected the adult Thomas Hawthorne model'

def lin(h):  # sRGB hex -> linear, as glTF's baseColorFactor wants
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return [round(x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4, 4) for x in c]

# the Orion palette, in his own words: red plates, olive suit, black hair
PLATE_FACE, PLATE_BEVEL, PLATE_EDGE = lin('#9a3326'), lin('#c45b40'), lin('#3e1511')
SUIT, WEBBING, BOOT, GLOVE = lin('#3f4438'), lin('#4c4b3b'), lin('#4a2b20'), lin('#3a3a32')
STEEL, CYAN, SCREEN, TREAD = lin('#8b8e91'), lin('#9fe9f3'), lin('#142430'), lin('#1d1a18')
HAIR, HAIR_SHINE, BROW, IRIS = lin('#121212'), lin('#2c2d31'), lin('#151515'), lin('#4f86c6')
SKIN, SKIN_SHADE = lin('#e9c7b2'), lin('#cc9884')

DROP = re.compile(r'^(Beard |Moustache |Cheek scar|Brow detail |Military service bar )')
PLATES = r'(Breastplate|Chest wing -?1|Pauldron -?1|Bicep -?1|Bracer -?1|Thigh -?1|Knee -?1|Shin -?1|Boot toe -?1|Abdominal lamella \d|Belt clasp)'
RULES = [  # (pattern, colour, metallic, roughness); first match wins
    (PLATES + r' face$', PLATE_FACE, .15, .6), (PLATES + r' bevel$', PLATE_BEVEL, .15, .55), (PLATES + r' recessed edge$', PLATE_EDGE, .1, .8),
    (r'^(Puffer body|Collar|Pants hips|[LR] (upperArm|lowerArm|lowerArm cuff|thigh|shin))$', SUIT, .05, .85),
    (r'^[LR] foot boot$', BOOT, .05, .7), (r'^Boot tread', TREAD, .05, .9),
    (r'^(Palm|Thumb|Finger)', GLOVE, .05, .8), (r'^Knuckle cap', PLATE_EDGE, .1, .7),
    (r'^(Shoulder harness|Utility belt|Belt pouch|Pauldron seam|Communications housing|Microphone)', WEBBING, .05, .85),
    (r'^(Armour fastener|Collar ring|Comms boom|Elbow flex rib|Suit cable|Pouch clasp)', STEEL, .6, .4),
    (r'^(Insignia chevron|Belt indicator|Earpiece light|Wrist status line)', CYAN, .05, .5),
    (r'^(Faction shield|Wrist screen)', SCREEN, .2, .4),
    (r'^Hair scalp$', HAIR, .05, .7), (r'^Hair swept ridge', None, .05, .6), (r'^Eyebrow', BROW, .05, .8), (r'^Iris', IRIS, .05, .4),
    (r'^(Face|Jaw|Nose|Neck|Ear -?1|Lower lip)$', SKIN, .02, .8), (r'^(Ear inner|Nostril|Upper lip)', SKIN_SHADE, .02, .8),
]

N = J['nodes']; meshes = J['meshes']
for n in N:  # drop the adult's beard, scar, brow lines and service bars
    if 'children' in n:
        n['children'] = [c for c in n['children'] if not DROP.match(N[c].get('name') or (meshes[N[c]['mesh']]['name'] if 'mesh' in N[c] else ''))]
for m in meshes:
    for p in m['primitives']:
        mat = J['materials'][p['material']]; pb = mat.setdefault('pbrMetallicRoughness', {})
        for pat, col, metal, rough in RULES:
            if re.search(pat, m['name']):
                if col is None:  # hair ridges: black, every third one with a dark sheen (the adult's were grey)
                    col = HAIR_SHINE if pb['baseColorFactor'][0] > .5 else HAIR
                pb['baseColorFactor'] = [*col, 1]; pb['metallicFactor'] = metal; pb['roughnessFactor'] = rough
                break
N[0]['name'] = 'Young Thomas Hawthorne'

# a full head of short black hair: the adult's was thin and grey on top. The cap is fitted to his own head by casting rays from its
# centre at the face mesh, then pushed out a little; its hairline sits on the forehead, above the ears and at the nape.
def arr(a):
    A = J['accessors'][a]; bv = J['bufferViews'][A['bufferView']]; off = bv.get('byteOffset', 0) + A.get('byteOffset', 0)
    k = {'VEC3': 3, 'SCALAR': 1}[A['type']]; dt = {5126: '<f4', 5123: '<u2', 5125: '<u4'}[A['componentType']]
    return np.frombuffer(BIN, dtype=dt, count=A['count'] * k, offset=off).reshape(-1, k)
HEAD = next(i for i, n in enumerate(N) if n.get('name') == 'head')
face = next(meshes[N[c]['mesh']] for c in N[HEAD]['children'] if 'mesh' in N[c] and meshes[N[c]['mesh']]['name'] == 'Face')['primitives'][0]
FV = arr(face['attributes']['POSITION']).astype(float); FI = arr(face['indices']).reshape(-1, 3)
T0, E1, E2 = FV[FI[:, 0]], FV[FI[:, 1]] - FV[FI[:, 0]], FV[FI[:, 2]] - FV[FI[:, 0]]
C = np.array([0, .5, 0])
def reach(D):  # distance from C to the face surface along each unit direction (furthest hit, Moller-Trumbore)
    out = np.zeros(len(D))
    for s0 in range(0, len(D), 512):
        d = D[s0:s0 + 512, None, :]; pv = np.cross(d, E2[None]); det = (E1[None] * pv).sum(-1); det = np.where(abs(det) < 1e-12, 1e-12, det)
        tv = (C - T0)[None]; u = (tv * pv).sum(-1) / det; qv = np.cross(tv, E1[None]); v = (d * qv).sum(-1) / det; t = (E2[None] * qv).sum(-1) / det
        ok = (u >= 0) & (v >= 0) & (u + v <= 1) & (t > 0); out[s0:s0 + 512] = np.where(ok, t, 0).max(1)
    return out
def dirs(th, ph): return np.stack([np.sin(ph) * np.sin(th), np.cos(ph), np.sin(ph) * np.cos(th)], -1)  # th=0 faces forward (+z)
U, V = 72, 28
th = np.linspace(0, 2 * np.pi, U, endpoint=False)
hairline = lambda t: .6275 + .195 * np.cos(t) - .0325 * np.cos(2 * t)  # height: forehead .79 (t=0), just above the ears .66 (t=pi/2), nape .40 (t=pi)
fine = np.radians(np.linspace(0, 150, 151))
edge = []
for t in th:  # how far down from the crown the hair reaches, along this side of the head
    y = (C[1] + dirs(np.full_like(fine, t), fine)[:, 1] * reach(dirs(np.full_like(fine, t), fine)))
    edge.append(fine[np.argmax(y < hairline(t))])
edge = np.array(edge)
TH, J2 = np.meshgrid(th, np.arange(1, V + 1) / V, indexing='ij'); PH = J2 * edge[:, None]
D = dirs(TH, PH).reshape(-1, 3); R = reach(D)
w = J2.ravel(); thick = .07 - .045 * w ** 3  # fuller on top, thin at the hairline
P = C + D * (R + thick)[:, None]
P = np.vstack([C + np.array([0, 1, 0]) * (reach(np.array([[0., 1, 0]]))[0] + .07), P])  # crown
idx = []
g = lambda i, j: 1 + i * V + j
for i in range(U):
    i2 = (i + 1) % U; idx += [0, g(i, 0), g(i2, 0)][::-1]
    for j in range(V - 1): idx += [g(i, j), g(i, j + 1), g(i2, j + 1), g(i, j), g(i2, j + 1), g(i2, j)][::-1]
idx = np.array(idx, dtype='<u2')
tri = idx.reshape(-1, 3); fn = np.cross(P[tri[:, 1]] - P[tri[:, 0]], P[tri[:, 2]] - P[tri[:, 0]])
if (fn * (P[tri].mean(1) - C)).sum() < 0: idx = idx.reshape(-1, 3)[:, ::-1].ravel().copy(); tri = idx.reshape(-1, 3); fn = -fn
NRM = np.zeros_like(P)
for k in range(3): np.add.at(NRM, tri[:, k], fn)
NRM /= np.linalg.norm(NRM, axis=1, keepdims=True)
BINX = bytearray(BIN)
def put(a, typ, comp, target):
    while len(BINX) % 4: BINX.append(0)
    J['bufferViews'].append({'buffer': 0, 'byteOffset': len(BINX), 'byteLength': a.nbytes, 'target': target}); BINX.extend(a.tobytes())
    acc = {'bufferView': len(J['bufferViews']) - 1, 'componentType': comp, 'count': len(a) if typ == 'VEC3' else a.size, 'type': typ}
    if typ == 'VEC3': acc.update(min=a.min(0).tolist(), max=a.max(0).tolist())
    J['accessors'].append(acc); return len(J['accessors']) - 1
pa, na, ia = put(P.astype('<f4'), 'VEC3', 5126, 34962), put(NRM.astype('<f4'), 'VEC3', 5126, 34962), put(idx, 'SCALAR', 5123, 34963)
J['materials'].append({'name': 'Hair cap', 'pbrMetallicRoughness': {'baseColorFactor': [*HAIR, 1], 'metallicFactor': .05, 'roughnessFactor': .7}})
meshes.append({'name': 'Hair cap', 'primitives': [{'attributes': {'POSITION': pa, 'NORMAL': na}, 'indices': ia, 'material': len(J['materials']) - 1}]})
N.append({'name': 'Hair cap', 'mesh': len(meshes) - 1}); N[HEAD]['children'].append(len(N) - 1)
BIN = bytes(BINX)

# keep only what the scene still reaches, and repack the binary
keep_nodes = []
def walk(i):
    keep_nodes.append(i)
    for c in N[i].get('children', []): walk(c)
for r in J['scenes'][0]['nodes']: walk(r)
nmap = {old: new for new, old in enumerate(keep_nodes)}
mmap = {}; amap = {}; matmap = {}; bvmap = {}; newBIN = bytearray(); newMeshes = []; newMats = []; newAcc = []; newBV = []
def acc(a):
    if a in amap: return amap[a]
    A = dict(J['accessors'][a]); bv = A['bufferView']
    if bv not in bvmap:
        V = dict(J['bufferViews'][bv]); s = V.get('byteOffset', 0)
        while len(newBIN) % 4: newBIN.append(0)
        V['byteOffset'] = len(newBIN); newBIN.extend(BIN[s:s + V['byteLength']]); bvmap[bv] = len(newBV); newBV.append(V)
    A['bufferView'] = bvmap[bv]; amap[a] = len(newAcc); newAcc.append(A); return amap[a]
newNodes = []
for old in keep_nodes:
    n = dict(N[old])
    if 'children' in n: n['children'] = [nmap[c] for c in n['children']]
    if 'mesh' in n:
        mi = n['mesh']
        if mi not in mmap:
            m = json.loads(json.dumps(meshes[mi]))
            for p in m['primitives']:
                p['attributes'] = {k: acc(v) for k, v in p['attributes'].items()}
                if 'indices' in p: p['indices'] = acc(p['indices'])
                if 'material' in p:
                    if p['material'] not in matmap: matmap[p['material']] = len(newMats); newMats.append(J['materials'][p['material']])
                    p['material'] = matmap[p['material']]
            mmap[mi] = len(newMeshes); newMeshes.append(m)
        n['mesh'] = mmap[mi]
    newNodes.append(n)
J.update(nodes=newNodes, meshes=newMeshes, materials=newMats, accessors=newAcc, bufferViews=newBV)
J['scenes'] = [{'nodes': [nmap[r] for r in J['scenes'][0]['nodes']]}]
while len(newBIN) % 4: newBIN.append(0)
J['buffers'] = [{'byteLength': len(newBIN)}]
js = json.dumps(J, separators=(',', ':')).encode()
while len(js) % 4: js += b' '
open(dst, 'wb').write(struct.pack('<4sII', b'glTF', 2, 28 + len(js) + len(newBIN)) + struct.pack('<I4s', len(js), b'JSON') + js + struct.pack('<I4s', len(newBIN), b'BIN\x00') + bytes(newBIN))
print(f'{dst}: {len(newNodes)} nodes (was {len(N)}), {len(newMats)} materials, {len(newBIN)} bytes of geometry')
