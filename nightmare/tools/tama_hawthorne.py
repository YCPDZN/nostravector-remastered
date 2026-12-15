"""Tama Hawthorne (born 2109), Thomas Hawthorne's estranged daughter, in NOSTRAVECTOR's own art style.
Ad Nostra (the sequel) gave her a realistic model: pale, grey-eyed, long straight black hair, black plate armour over a black
undersuit, a comms earpiece, a ragged cape, and an energy greatsword built like Orion Mascar's with a yellow blade. This builds her
from Malia de Toro's armoured model (assets/models/companions/malia.glb), which shares the build and the earpiece:
  * the armour and undersuit go black, the cyan conduits a dim yellow (her blade's colour);
  * Malia's wrist cannon, backpack and braid go; her short swept hair goes black, and long hair is added, down her back past the
    shoulder blades, with a lock either side of her face;
  * a ragged cape hangs from her shoulders to her knees, charcoal outside and grey inside;
  * pale skin, grey-blue eyes.
Her sword is not in the model: the game builds it (makeTamaBlade in index.html).
Usage: python3 tama_hawthorne.py assets/models/companions/malia.glb assets/models/characters/tama_hawthorne.glb"""
import json, re, struct, sys
import numpy as np

src, dst = sys.argv[1:3]
b = open(src, 'rb').read(); jl = struct.unpack('<I', b[12:16])[0]; J = json.loads(b[20:20 + jl]); o = 20 + jl
bl = struct.unpack('<I', b[o:o + 4])[0]; BIN = b[o + 8:o + 8 + bl]
assert J['nodes'][0].get('name') == 'Malia de Toro', 'expected the Malia de Toro model'

def lin(h):  # sRGB hex -> linear, as glTF's baseColorFactor wants
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return [round(x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4, 4) for x in c]

SUIT, PLATE, BEVEL, METAL, CABLE = lin('#1d1e23'), lin('#34373f'), lin('#50545e'), lin('#3a3c43'), lin('#5d6068')
GLOW = lin('#b8913a'); GLOW_E = [round(x * .3, 4) for x in GLOW]
HAIR, SHEEN, BROW, IRIS = lin('#0f0f12'), lin('#26272d'), lin('#141416'), lin('#7d8fa0')
SKIN, LIP_U, LIP_L = lin('#efd8ca'), lin('#b48d88'), lin('#c69b95')
CAPE, LINING = lin('#202127'), lin('#4a4b50')

DROP = re.compile(r'^(Right wrist weapon|Wrist emitter barrel|Cyan muzzle|Spinal power pack|Backpack charge cell|Braided hair|Braid tie)')
RULES = [  # (pattern, colour, metallic, roughness, emissive); first match wins
    (r'(conduit|Chest seam|reactor crest)', GLOW, .2, .4, GLOW_E),
    (r' plate$', PLATE, .45, .45, None), (r' bevel$', BEVEL, .5, .4, None),
    (r'^(Sealed undersuit|Hip section|Articulated leg|Boot |Sleeve|Glove|Finger|Thumb|Utility belt|Neck seal)', SUIT, .1, .75, None),
    (r'^(Boot tread|Joint socket|Elbow servo|Knuckle|Wrist armour fastener)', METAL, .55, .45, None),
    (r'^(Shoulder power cable|Comms microphone)', CABLE, .6, .4, None),
    (r'^(Malia exposed neck|Malia face|Malia jaw|Malia clean chin|Nose bridge|Nose tip|Ear )', SKIN, .02, .8, None),
    (r'^(Eye liner|Eyebrow)', BROW, .05, .8, None), (r'^Hazel iris', IRIS, .05, .4, None),
    (r'^Upper lip', LIP_U, .02, .7, None), (r'^Lower lip', LIP_L, .02, .7, None),
    (r'^Swept hair', None, .05, .6, None),
]
N = J['nodes']; meshes = J['meshes']
for n in N:
    if 'children' in n:
        n['children'] = [c for c in n['children'] if not DROP.match(N[c].get('name') or '')]
for m in meshes:
    for p in m['primitives']:
        mat = J['materials'][p['material']]; pb = mat.setdefault('pbrMetallicRoughness', {})
        for pat, col, metal, rough, em in RULES:
            if re.search(pat, m['name']):
                if col is None:  # hair: black, every fourth strand with a dark sheen
                    k = re.search(r'(\d+)$', m['name']); col = SHEEN if k and int(k.group(1)) % 4 == 1 else HAIR
                pb['baseColorFactor'] = [*col, 1]; pb['metallicFactor'] = metal; pb['roughnessFactor'] = rough
                if em: mat['emissiveFactor'] = em
                elif 'emissiveFactor' in mat: del mat['emissiveFactor']
                break
N[0]['name'] = 'Tama Hawthorne'
for n in N: n['name'] = (n.get('name') or '').replace('Malia ', '')
for m in meshes: m['name'] = (m.get('name') or '').replace('Malia ', '')

# ---- geometry helpers ----
BINX = bytearray(BIN)
def put(a, typ, comp, target):
    while len(BINX) % 4: BINX.append(0)
    J['bufferViews'].append({'buffer': 0, 'byteOffset': len(BINX), 'byteLength': a.nbytes, 'target': target}); BINX.extend(a.tobytes())
    acc = {'bufferView': len(J['bufferViews']) - 1, 'componentType': comp, 'count': len(a) if typ == 'VEC3' else a.size, 'type': typ}
    if typ == 'VEC3': acc.update(min=a.min(0).tolist(), max=a.max(0).tolist())
    J['accessors'].append(acc); return len(J['accessors']) - 1
def normals(P, idx):
    tri = idx.reshape(-1, 3); fn = np.cross(P[tri[:, 1]] - P[tri[:, 0]], P[tri[:, 2]] - P[tri[:, 0]]); NR = np.zeros_like(P)
    for k in range(3): np.add.at(NR, tri[:, k], fn)
    return NR / np.maximum(1e-9, np.linalg.norm(NR, axis=1, keepdims=True))
def grid_idx(U, V, flip=False):
    idx = []
    for i in range(U - 1):
        for j in range(V - 1):
            a, b_, c, d = i * V + j, i * V + j + 1, (i + 1) * V + j + 1, (i + 1) * V + j
            idx += ([a, b_, c, a, c, d] if not flip else [a, c, b_, a, d, c])
    return np.array(idx, dtype='<u4')
def add_mesh(name, P, idx, col, parent, rough=.7, metal=.05, double=True, nrm_out=None):
    P = P.astype('<f4'); NR = normals(P.astype(float), idx)
    if nrm_out is not None and (NR * nrm_out(P)).sum() < 0: idx = idx.reshape(-1, 3)[:, ::-1].ravel().copy(); NR = -NR
    pa, na, ia = put(P, 'VEC3', 5126, 34962), put(NR.astype('<f4'), 'VEC3', 5126, 34962), put(idx.astype('<u4'), 'SCALAR', 5125, 34963)
    J['materials'].append({'name': name, 'doubleSided': double, 'pbrMetallicRoughness': {'baseColorFactor': [*col, 1], 'metallicFactor': metal, 'roughnessFactor': rough}})
    meshes.append({'name': name, 'primitives': [{'attributes': {'POSITION': pa, 'NORMAL': na}, 'indices': ia, 'material': len(J['materials']) - 1}]})
    N.append({'name': name, 'mesh': len(meshes) - 1}); N[parent]['children'].append(len(N) - 1)
idx_of = lambda nm: next(i for i, n in enumerate(N) if n.get('name') == nm)
HEAD, CAPEG = idx_of('head'), idx_of('cape')
HEAD_Y = 2.35 + 1.03                   # the head group's place in the model (body 2.35, head 1.03 above it)
CAPE_O = np.array([0, 2.35 + .8, -.25])  # the cape group's

# ---- long hair: a sheet from under the crown at the back of her head, straight down past her shoulder blades ----
U, V = 53, 30
TMAX = np.radians(104)
th = np.linspace(-TMAX, TMAX, U)                                 # 0 = straight behind her; at the ends it frames her face, over the ears
rng = np.random.default_rng(2109)
jag = np.repeat(rng.uniform(0, .09, (U + 3) // 4), 4)[:U]      # uneven ends, a few strands at a time
P = []
for i, t in enumerate(th):
    side = abs(t) / TMAX
    y_top = 4.0 - .1 * side                                     # from under the swept crown
    y_bot = 2.86 + .5 * side ** 2.2 + jag[i]                     # longest at the back, short over the shoulder plates
    for j in range(V):
        v = j / (V - 1); y = y_top + (y_bot - y_top) * v
        r = .305 + .03 * min(1, max(0, (3.55 - y) / .4)) + .012 * np.sin(i * 1.7)   # hugs the skull, then falls a little clear
        P.append([np.sin(t) * r, y - HEAD_Y, -np.cos(t) * r])
P = np.array(P); idx = grid_idx(U, V)
add_mesh('Long hair', P, idx, HAIR, HEAD, rough=.55, nrm_out=lambda Q: Q * np.array([1, 0, 1]))
# a lock either side of her face, from the temple down to her collar
for s in (-1, 1):
    U2, V2 = 6, 16; L = []
    for i in range(U2):
        u = i / (U2 - 1)
        for j in range(V2):
            v = j / (V2 - 1); y = 3.98 - .64 * v; w = .11 * (1 - .4 * v)
            x = s * (.275 + .045 * v + .006 * np.sin(u * 3)); z = .06 + (u - .5) * w * 2 + .04 * v
            L.append([x, y - HEAD_Y, z])
    L = np.array(L); add_mesh(f'Face lock {s}', L, grid_idx(U2, V2), HAIR, HEAD, rough=.55, nrm_out=lambda Q, s=s: np.stack([np.full(len(Q), s), np.zeros(len(Q)), np.zeros(len(Q))], 1))

# ---- the cape: from the backs of her shoulders to her knees, torn at the hem; charcoal outside, grey inside ----
U, V = 33, 26
xs = np.linspace(-1, 1, U); tear = rng.uniform(0, 1, U)
hem = 1.38 + .22 * np.where(tear > .7, tear, tear * .35) + .12 * (xs > .35)      # ragged, and shorter on one side, like hers
def cape(off):
    Q = []
    for i, x in enumerate(xs):
        for j in range(V):
            v = j / (V - 1); y = 3.27 + (hem[i] - 3.27) * v
            half = .44 + .2 * v ** 1.3                         # flares as it falls
            z = -.3 - .05 * x * x - .12 * v ** 1.5 - .02 * np.sin(x * 5 + v * 3) + off
            Q.append([x * half, y, z])
    return np.array(Q) - CAPE_O
add_mesh('Torn cape', cape(0), grid_idx(U, V), CAPE, CAPEG, rough=.85, nrm_out=lambda Q: np.tile([0, 0, -1.], (len(Q), 1)))
add_mesh('Cape lining', cape(.012), grid_idx(U, V), LINING, CAPEG, rough=.9, nrm_out=lambda Q: np.tile([0, 0, 1.], (len(Q), 1)))
BIN = bytes(BINX)

# ---- keep only what the scene still reaches, and repack the binary ----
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
        Vw = dict(J['bufferViews'][bv]); s = Vw.get('byteOffset', 0)
        while len(newBIN) % 4: newBIN.append(0)
        Vw['byteOffset'] = len(newBIN); newBIN.extend(BIN[s:s + Vw['byteLength']]); bvmap[bv] = len(newBV); newBV.append(Vw)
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
