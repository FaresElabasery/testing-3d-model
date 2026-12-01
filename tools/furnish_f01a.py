# فرش شقة A (الدور 1) وتصديرها للويب. بيتشغّل جوه Blender وملف SkyVista مفتوح.
# آمن يتكرر: بيمسح الفرش القديم ("F01-A int | F | ...") ويبنيه من جديد.
import bpy, bmesh, os
from mathutils import Matrix, Vector

ROOT = r"D:\freelance\skyvista-lab"
PREFIX = "F01-A int | F | "
Z = 6.46  # سطح الأرضية
col = bpy.data.collections["Interior_F01_A"]

for o in [o for o in col.objects if o.name.startswith(PREFIX)]:
    mesh = o.data
    bpy.data.objects.remove(o)
    if mesh.users == 0:
        bpy.data.meshes.remove(mesh)


def mat(name, color=None, rough=0.6, metal=0.0):
    m = bpy.data.materials.get(name)
    if m is None:
        m = bpy.data.materials.new(name)
        m.use_nodes = True
        p = m.node_tree.nodes["Principled BSDF"]
        p.inputs["Base Color"].default_value = (*color, 1)
        p.inputs["Roughness"].default_value = rough
        p.inputs["Metallic"].default_value = metal
        m.diffuse_color = (*color, 1)
    return m


OAK = mat("Int Oak floor"); DARK = mat("Int Dark wood"); WHITE = mat("Int White")
GREY = mat("Int Fabric grey"); PLUM = mat("Int Fabric plum"); BRASS = mat("Int Brass")
STONE = mat("Int Counter stone"); RUG = mat("Int Rug"); GREEN = mat("Int Plant")
NAVY = mat("Int Navy", (0.018, 0.035, 0.10), 0.8)
SCREEN = mat("Int Screen", (0.006, 0.007, 0.01), 0.2)
GLASS = mat("Int Mirror", (0.55, 0.66, 0.70), 0.08, 0.9)


def finish(bm, name, m, bevel):
    if bevel:
        bmesh.ops.bevel(bm, geom=bm.edges[:], offset=bevel, segments=2, affect="EDGES", clamp_overlap=True)
    me = bpy.data.meshes.new(PREFIX + name)
    bm.to_mesh(me); bm.free()
    me.materials.append(m)
    o = bpy.data.objects.new(PREFIX + name, me)
    col.objects.link(o)
    return o


def box(name, x0, x1, y0, y1, z0, z1, m, bevel=0.015):
    """أبعاد مطلقة في X/Y، وارتفاع بالنسبة للأرضية."""
    bm = bmesh.new()
    size = Vector((x1 - x0, y1 - y0, z1 - z0))
    center = Vector(((x0 + x1) / 2, (y0 + y1) / 2, Z + (z0 + z1) / 2))
    bmesh.ops.create_cube(bm, size=1, matrix=Matrix.LocRotScale(center, None, size))
    return finish(bm, name, m, min(bevel, min(size) * 0.3))


def cyl(name, x, y, z0, z1, r, m, r2=None, seg=20):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r, radius2=r if r2 is None else r2,
                          depth=z1 - z0, matrix=Matrix.Translation((x, y, Z + (z0 + z1) / 2)))
    return finish(bm, name, m, 0)


def ball(name, x, y, z, r, m):
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=2, radius=r, matrix=Matrix.Translation((x, y, Z + z)))
    return finish(bm, name, m, 0)


def legs(name, x0, x1, y0, y1, h, m, inset=0.07, r=0.025):
    for i, (x, y) in enumerate([(x0 + inset, y0 + inset), (x1 - inset, y0 + inset),
                                (x0 + inset, y1 - inset), (x1 - inset, y1 - inset)]):
        cyl(f"{name} leg {i}", x, y, 0, h, r, m, seg=10)


def plant(name, x, y):
    cyl(name + " pot", x, y, 0, 0.42, 0.17, BRASS, r2=0.23)
    cyl(name + " stem", x, y, 0.42, 0.85, 0.025, DARK, seg=8)
    for i, (dx, dy, z, r) in enumerate([(0, 0, 1.05, 0.28), (0.14, 0.08, 0.85, 0.2), (-0.13, -0.07, 0.9, 0.19)]):
        ball(f"{name} leaves {i}", x + dx, y + dy, z, r, GREEN)


# ---------- الليفنج ----------
box("rug", -10.15, -6.85, -7.55, -5.05, 0, 0.018, RUG)
box("sofa base", -9.75, -7.25, -7.9, -6.95, 0.1, 0.4, NAVY, 0.06)
box("sofa back", -9.75, -7.25, -7.9, -7.65, 0.4, 0.85, NAVY, 0.09)
for i, (a, b) in enumerate([(-9.75, -9.52), (-7.48, -7.25)]):
    box(f"sofa arm {i}", a, b, -7.65, -6.95, 0.4, 0.62, NAVY, 0.07)
for i, a in enumerate([-9.5, -8.5]):
    box(f"sofa seat {i}", a, a + 0.99, -7.64, -6.97, 0.4, 0.52, NAVY, 0.05)
box("sofa cushion 0", -9.45, -9.0, -7.67, -7.48, 0.52, 0.86, PLUM, 0.08)
box("sofa cushion 1", -8.0, -7.55, -7.67, -7.48, 0.52, 0.86, RUG, 0.08)
legs("sofa", -9.75, -7.25, -7.9, -6.95, 0.1, BRASS)
box("coffee top", -9.1, -7.9, -6.4, -5.75, 0.36, 0.42, DARK)
legs("coffee", -9.1, -7.9, -6.4, -5.75, 0.36, BRASS)
box("coffee book", -8.85, -8.5, -6.2, -5.95, 0.42, 0.46, WHITE)
cyl("coffee vase", -8.15, -6.05, 0.42, 0.62, 0.07, BRASS, r2=0.045)
box("tv unit", -9.5, -7.55, -4.72, -4.3, 0.15, 0.55, DARK)
legs("tv unit", -9.5, -7.55, -4.72, -4.3, 0.15, BRASS)
box("tv", -9.25, -7.8, -4.34, -4.28, 0.9, 1.72, SCREEN)
box("armchair seat", -11.15, -10.35, -6.55, -5.75, 0.14, 0.45, PLUM, 0.07)
box("armchair back", -11.15, -10.93, -6.55, -5.75, 0.45, 0.9, PLUM, 0.08)
for i, a in enumerate([-6.55, -5.9]):
    box(f"armchair arm {i}", -10.93, -10.35, a, a + 0.15, 0.45, 0.62, PLUM, 0.05)
legs("armchair", -11.15, -10.35, -6.55, -5.75, 0.14, BRASS)
cyl("lamp base", -11.3, -7.55, 0, 0.04, 0.18, BRASS)
cyl("lamp pole", -11.3, -7.55, 0.04, 1.5, 0.018, BRASS, seg=8)
cyl("lamp shade", -11.3, -7.55, 1.42, 1.72, 0.25, WHITE, r2=0.16)
plant("plant SW", -11.3, -9.25)
plant("plant NW", -11.35, -4.7)

# ---------- السفرة ----------
box("dining top", -5.95, -4.45, -8.05, -7.15, 0.72, 0.77, OAK)
legs("dining", -5.95, -4.45, -8.05, -7.15, 0.72, DARK, r=0.035)
for i, x in enumerate([-5.7, -5.2, -4.7]):
    for side, (y0, y1, back) in {"S": (-8.5, -8.08, -8.5), "N": (-7.12, -6.7, -6.76)}.items():
        n = f"chair {side}{i}"
        box(n + " seat", x - 0.2, x + 0.2, y0, y1, 0.43, 0.49, GREY)
        box(n + " back", x - 0.2, x + 0.2, back, back + 0.06, 0.49, 0.92, GREY, 0.025)
        legs(n, x - 0.2, x + 0.2, y0, y1, 0.43, DARK, 0.04, 0.018)
cyl("dining vase", -5.2, -7.6, 0.77, 1.0, 0.09, BRASS, r2=0.05)

# ---------- المطبخ (على الحيطة الشرقية، شمال باب المدخل) ----------
box("kitchen base", -3.16, -2.56, -7.55, -5.05, 0, 0.86, NAVY)
box("kitchen counter", -3.2, -2.56, -7.58, -5.05, 0.86, 0.92, STONE)
box("kitchen upper", -2.94, -2.56, -7.55, -5.05, 1.55, 2.25, WHITE)
for i, y in enumerate([-6.95, -6.33, -5.7]):
    box(f"kitchen handle {i}", -3.19, -3.165, y - 0.22, y + 0.22, 0.7, 0.73, BRASS, 0.005)
box("kitchen hob", -3.08, -2.68, -7.25, -6.65, 0.92, 0.935, SCREEN, 0.004)
box("kitchen sink", -3.05, -2.72, -6.0, -5.45, 0.92, 0.93, GLASS, 0.004)
cyl("kitchen tap", -2.66, -5.72, 0.92, 1.2, 0.018, BRASS, seg=8)
box("fridge", -3.22, -2.56, -5.02, -4.3, 0, 1.95, WHITE, 0.04)
box("fridge handle", -3.25, -3.22, -4.98, -4.95, 0.8, 1.55, BRASS, 0.005)


# ---------- أوضتين النوم ----------
def wardrobe(name, x0, x1, y0, y1, front):
    box(name, x0, x1, y0, y1, 0, 2.15, OAK)
    mid = (y0 + y1) / 2
    for i, y in enumerate([mid - 0.07, mid + 0.07]):
        box(f"{name} handle {i}", front - 0.012, front + 0.012, y - 0.012, y + 0.012, 0.8, 1.35, BRASS, 0.004)


# أوضة 1: السرير راسه على الحيطة الشرقية
box("bed1 frame", -9.9, -7.96, -3.05, -1.4, 0.08, 0.3, DARK, 0.03)
box("bed1 headboard", -7.96, -7.87, -3.15, -1.3, 0.08, 1.15, NAVY, 0.04)
box("bed1 mattress", -9.86, -7.98, -3.01, -1.44, 0.3, 0.52, WHITE, 0.07)
box("bed1 duvet", -9.89, -8.65, -3.04, -1.41, 0.46, 0.56, PLUM, 0.04)
for i, y in enumerate([-2.62, -1.85]):
    box(f"bed1 pillow {i}", -8.45, -8.05, y - 0.31, y + 0.31, 0.52, 0.66, WHITE, 0.06)
box("bed1 nightstand", -8.34, -7.9, -3.62, -3.2, 0, 0.48, OAK)
cyl("bed1 light stem", -8.12, -3.41, 0.48, 0.68, 0.015, BRASS, seg=8)
cyl("bed1 light shade", -8.12, -3.41, 0.66, 0.84, 0.13, WHITE, r2=0.09)
wardrobe("bed1 wardrobe", -11.75, -11.15, -3.0, -1.32, -11.15)

# أوضة 2: السرير راسه على الحيطة الشمالية
box("bed2 frame", -6.08, -4.98, -3.35, -1.4, 0.08, 0.3, OAK, 0.03)
box("bed2 headboard", -6.1, -4.96, -1.4, -1.32, 0.08, 1.05, OAK, 0.04)
box("bed2 mattress", -6.05, -5.01, -3.31, -1.42, 0.3, 0.5, WHITE, 0.07)
box("bed2 duvet", -6.07, -4.99, -3.34, -2.15, 0.45, 0.54, NAVY, 0.04)
box("bed2 pillow", -5.85, -5.2, -1.85, -1.48, 0.5, 0.64, WHITE, 0.06)
box("bed2 nightstand", -4.85, -4.45, -1.75, -1.34, 0, 0.48, DARK)
ball("bed2 light", -4.65, -1.55, 0.6, 0.12, WHITE)
wardrobe("bed2 wardrobe", -4.2, -3.69, -2.95, -1.34, -4.2)

# ---------- الحمام ----------
box("shower tray", -7.7, -6.3, -2.15, -1.3, 0, 0.1, WHITE, 0.03)
cyl("shower pipe", -7.0, -1.33, 0.1, 2.1, 0.018, BRASS, seg=8)
cyl("shower head", -7.0, -1.45, 2.06, 2.1, 0.13, BRASS)
box("shower screen frame", -7.7, -7.05, -2.17, -2.14, 1.95, 1.99, BRASS, 0.005)
box("shower screen post", -7.08, -7.05, -2.17, -2.14, 0.1, 1.99, BRASS, 0.005)
box("toilet tank", -7.72, -7.52, -2.88, -2.4, 0.35, 0.82, WHITE, 0.05)
cyl("toilet bowl", -7.32, -2.64, 0, 0.42, 0.14, WHITE, r2=0.22)
box("vanity", -6.74, -6.29, -3.25, -2.4, 0.3, 0.82, DARK)
box("vanity top", -6.77, -6.28, -3.27, -2.38, 0.82, 0.87, STONE)
cyl("basin", -6.53, -2.82, 0.87, 0.98, 0.14, WHITE, r2=0.19)
box("mirror", -6.29, -6.265, -3.15, -2.5, 1.15, 1.95, GLASS, 0.005)

# ---------- تصدير GLB: نسخ مؤقتة متمركزة عند الأصل (من غير footprint) ----------
src = [o for o in col.objects if o.type == "MESH" and "footprint" not in o.name]
shift = Matrix.Translation((7.15, 5.5, -Z))  # مركز الشقة = (-7.15, -5.5)
bpy.context.view_layer.update()
copies = []
for o in src:
    c = o.copy()
    c.parent = None
    bpy.context.scene.collection.objects.link(c)
    c.matrix_world = shift @ o.matrix_world
    copies.append(c)
selected = list(bpy.context.selected_objects)
active = bpy.context.view_layer.objects.active
bpy.ops.object.select_all(action="DESELECT")
for c in copies:
    c.select_set(True)
out = os.path.join(ROOT, "public", "models", "apt-F01-A.glb")
try:
    bpy.ops.export_scene.gltf(filepath=out, export_format="GLB", use_selection=True, export_yup=True,
                              export_apply=True, export_cameras=False, export_lights=False)
finally:
    for c in copies:
        bpy.data.objects.remove(c)
    for o in selected:
        o.select_set(True)
    bpy.context.view_layer.objects.active = active

# نسخة من الملف (الأصل ما بيتغيرش على الديسك)
blend = os.path.join(ROOT, "tools", "SkyVista-interior.blend")
bpy.ops.wm.save_as_mainfile(filepath=blend, copy=True)

result = {"furniture": sum(o.name.startswith(PREFIX) for o in col.objects),
          "exported": len(src), "glb_bytes": os.path.getsize(out), "blend": blend}
