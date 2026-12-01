import bpy, re, json
from collections import defaultdict
bpy.ops.wm.open_mainfile(filepath="SkyVista.blend")
pat = re.compile(r'^F(\d\d)(-[A-E])?\s*\|')
floors = defaultdict(list); static = []
for o in list(bpy.data.objects):
    if o.type != 'MESH': continue
    if ' int |' in o.name: continue   # الإنتيريور بيتصدّر لوحده (furnish_f01a.py)
    m = pat.match(o.name)
    if m:
        if 'footprint' in o.name: continue   # الإنتيريور هييجي لاحقاً بملفات منفصلة
        floors[int(m.group(1))].append(o)
    else:
        static.append(o)

def merge(objs, name, anchor=None):
    for o in objs:
        for md in list(o.modifiers): o.modifiers.remove(md)   # بيفل خفيف مش مهم للويب
    active = anchor or objs[0]
    for o in bpy.context.view_layer.objects: o.select_set(False)
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active = active
    with bpy.context.temp_override(active_object=active, selected_editable_objects=objs, selected_objects=objs):
        bpy.ops.object.join()
    active.name = name; active.data.name = name
    return active

keep = []
meta = {}
for n in sorted(floors):
    objs = floors[n]
    slab = next(o for o in objs if 'Floor slab' in o.name)
    base_z = slab.location.z
    j = merge(objs, f"Floor_{n:02d}", anchor=slab)
    keep.append(j)
    meta[n] = {"slabZ": base_z, "tris": sum(len(p.vertices)-2 for p in j.data.polygons)}
st = merge(static, "Static_Base", anchor=static[0])
keep.append(st)

# بيانات الأدوار للكود
zs = [meta[n]["slabZ"] for n in sorted(meta)]
pitch = zs[1]-zs[0]
out = {"floors": len(zs), "firstSlabZ": zs[0], "pitch": pitch, "pitchUniform": all(abs((zs[i+1]-zs[i])-pitch)<1e-3 for i in range(len(zs)-1))}
json.dump(out, open("public/models/tower-meta.json","w"), indent=2)
print(out, "static tris", sum(len(p.vertices)-2 for p in st.data.polygons))

for o in bpy.context.view_layer.objects: o.select_set(False)
for o in keep: o.select_set(True)
bpy.ops.export_scene.gltf(
    filepath="public/models/skyvista-tower.glb",
    export_format='GLB', use_selection=True, export_yup=True,
    export_apply=False, export_cameras=False, export_lights=False,
    export_draco_mesh_compression_enable=True, export_draco_mesh_compression_level=6,
    export_image_format='WEBP' if False else 'AUTO')
print("exported")
