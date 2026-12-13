# Copyright DFT Games Studios. All Rights Reserved.
"""Export one model from its .blend to the FBX the engine imports.

Run inside Blender with the model's .blend open. Run as a script, it exports the collection named after the
.blend file (PlayerShip.blend exports the "PlayerShip" collection) to SM_<Model>.fbx beside the .blend.

The collection (and any collections inside it) holds the model's mesh parts and its socket empties, named
SOCKET_<Name>. Each part is baked into a new mesh with its modifiers and world transform applied, the baked
parts are joined into one mesh named SM_<Model> at the world origin, and the sockets are copied as empties
parented to it, taking the sockets' names for the export. Every copy is removed afterwards and the selection
restored, so the .blend is left as it was. Settings: Sources/README.md, "FBX export settings".
"""
import os
import re

import bpy
from mathutils import Matrix

SOCKET_NAME = re.compile(r"^SOCKET_[A-Za-z0-9_]+$")


def _check_inputs(model: str):
    if not bpy.data.filepath:
        raise RuntimeError("save the .blend first: the FBX is written beside it")
    collection = bpy.data.collections.get(model)
    if collection is None:
        raise RuntimeError(f"no collection named {model!r}: a model's parts live in a collection named after it")
    if bpy.context.scene.unit_settings.scale_length != 1.0:
        raise RuntimeError("the scene's unit scale must be 1.0 (models are made in metres)")
    objects = list(collection.all_objects)
    parts = [o for o in objects if o.type == 'MESH']
    sockets = [o for o in objects if o.type == 'EMPTY' and o.name.startswith("SOCKET_")]
    if not parts:
        raise RuntimeError(f"collection {model!r} has no meshes")
    # An empty that parents other objects is a grouping helper; a childless one without the prefix is a misnamed socket.
    other = [o.name for o in objects if o not in parts and o not in sockets and not (o.type == 'EMPTY' and o.children)]
    if other:
        raise RuntimeError(f"not a mesh part or a SOCKET_ empty (rename, convert to a mesh, or move it out): {other}")
    in_layer = set(bpy.context.view_layer.objects)
    excluded = [o.name for o in parts + sockets if o not in in_layer]
    if excluded:
        # An excluded collection's objects are not evaluated, so their modifiers would be lost without a word.
        raise RuntimeError(f"in a collection excluded from the view layer (tick it in the Outliner): {excluded}")
    bad = [o.name for o in parts if o.name.startswith(("UCX_", "UBX_", "USP_", "UCP_"))]
    if bad:
        raise RuntimeError(f"collision meshes are not exported (the game uses its own shapes): {bad}")
    bad = [o.name for o in sockets if not SOCKET_NAME.match(o.name)]
    if bad:
        raise RuntimeError(f"socket names must be SOCKET_ plus letters, digits and underscores: {bad}")
    return collection, parts, sockets


def _bake_parts(parts, target, created_meshes):
    """One new object per part, with modifiers and world transform baked into its mesh, unparented.

    Every mesh made is appended to created_meshes at once, so the caller can remove them even if this raises."""
    depsgraph = bpy.context.evaluated_depsgraph_get()
    baked = []
    for part in parts:
        mesh = bpy.data.meshes.new_from_object(part.evaluated_get(depsgraph), preserve_all_data_layers=True,
                                               depsgraph=depsgraph)
        created_meshes.append(mesh)
        mesh.transform(part.matrix_world)
        if part.matrix_world.determinant() < 0:
            mesh.flip_normals()
        obj = bpy.data.objects.new(part.name + "_bake", mesh)
        target.objects.link(obj)
        baked.append(obj)
    return baked


def _join(baked, name):
    bpy.ops.object.select_all(action='DESELECT')
    for obj in baked:
        obj.select_set(True)
    bpy.context.view_layer.objects.active = baked[0]
    if len(baked) > 1:
        bpy.ops.object.join()
    joined = bpy.context.view_layer.objects.active
    joined.name = name
    joined.data.name = name
    if joined.name != name:
        raise RuntimeError(f"an object named {name!r} already exists in this file; rename it")
    if joined.matrix_world != Matrix.Identity(4) or joined.parent is not None:
        raise RuntimeError("the joined mesh is not at the world origin")
    if not joined.data.vertices:
        raise RuntimeError("the model has no geometry after its modifiers")
    return joined


def export_model(model: str, filepath: str = "") -> str:
    """Export the model's collection; returns the FBX path. filepath overrides SM_<Model>.fbx beside the .blend."""
    if bpy.context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    collection, parts, sockets = _check_inputs(model)
    out = filepath or os.path.join(os.path.dirname(bpy.data.filepath), f"SM_{model}.fbx")

    view_layer = bpy.context.view_layer
    was_selected = [o for o in view_layer.objects if o.select_get()]
    was_active = view_layer.objects.active
    staging = bpy.data.collections.new("_Export")
    bpy.context.scene.collection.children.link(staging)
    created_meshes = []
    renamed = []  # (source socket, its own name), restored in finally
    try:
        baked = _bake_parts(parts, staging, created_meshes)
        joined = _join(baked, f"SM_{model}")
        socket_copies = []
        for socket in sockets:
            copy = bpy.data.objects.new(socket.name + "_exp", None)
            staging.objects.link(copy)
            copy.parent = joined
            copy.matrix_world = socket.matrix_world.copy()
            socket_copies.append((copy, socket))
        # The FBX carries object names, so each copy takes its source socket's name for the export.
        for copy, socket in socket_copies:
            own = socket.name
            socket.name = own + "_src"
            renamed.append((socket, own))
            copy.name = own
            if copy.name != own:
                raise RuntimeError(f"could not name the socket copy {own!r}")
        bpy.ops.object.select_all(action='DESELECT')
        joined.select_set(True)
        for copy, _ in socket_copies:
            copy.select_set(True)
        bpy.ops.export_scene.fbx(
            filepath=out, use_selection=True, object_types={'MESH', 'EMPTY'},
            apply_unit_scale=True, apply_scale_options='FBX_SCALE_NONE', global_scale=1.0,
            axis_forward='-Z', axis_up='Y', bake_space_transform=True,
            mesh_smooth_type='FACE', use_mesh_modifiers=True,
            add_leaf_bones=False, bake_anim=False, path_mode='AUTO')
    finally:
        for obj in list(staging.objects):
            bpy.data.objects.remove(obj)
        bpy.data.collections.remove(staging)
        for socket, own in renamed:
            socket.name = own
        for mesh in created_meshes:
            try:
                if mesh.users == 0:
                    bpy.data.meshes.remove(mesh)
            except ReferenceError:
                pass  # already removed
        for obj in view_layer.objects:
            obj.select_set(obj in was_selected)
        view_layer.objects.active = was_active if was_active is not None and was_active.name in view_layer.objects else None
    return out


if __name__ == "__main__":
    print(export_model(os.path.splitext(os.path.basename(bpy.data.filepath))[0]))
