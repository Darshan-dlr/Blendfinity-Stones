"""
Mind Stone — influences your mind (and your scene's materials).

When activated it adds a glowing emission material to every selected object,
tinted with the Mind Stone's distinctive golden-yellow colour.
"""

import bpy


_MIND_STONE_COLOR = (1.0, 0.82, 0.1, 1.0)   # RGBA golden-yellow
_EMISSION_STRENGTH = 3.0


def apply_mind_stone(context):
    """
    For each selected object:
      1. Creates (or reuses) a Mind Stone emission material.
      2. Assigns it as the first material slot on the object.

    The material uses a Principled BSDF + Emission node setup so it glows
    in EEVEE (Bloom) and Cycles alike.
    """
    selected = context.selected_objects
    if not selected:
        raise ValueError("Select at least one object to influence with the Mind Stone.")

    mat = _get_or_create_mind_material()

    for obj in selected:
        if obj.type not in {'MESH', 'CURVE', 'SURFACE', 'META', 'FONT', 'VOLUME'}:
            continue  # skip lights, cameras, empties, etc.

        if obj.data.materials:
            obj.data.materials[0] = mat
        else:
            obj.data.materials.append(mat)

    print(f"[Mind Stone] Influenced {len(selected)} object(s).")


def _get_or_create_mind_material():
    """Return the shared Mind Stone material, creating it if needed."""
    mat_name = "MindStone_Emission"
    mat = bpy.data.materials.get(mat_name)
    if mat:
        return mat

    mat = bpy.data.materials.new(name=mat_name)
    mat.use_nodes = True
    nodes = mat.node_tree.nodes
    links = mat.node_tree.links
    nodes.clear()

    # ── Emission node (the glow) ────────────────────────────────────────────
    emit = nodes.new("ShaderNodeEmission")
    emit.location = (-200, 100)
    emit.inputs["Color"].default_value = _MIND_STONE_COLOR
    emit.inputs["Strength"].default_value = _EMISSION_STRENGTH

    # ── Principled BSDF (base colour so it looks right in solid mode too) ───
    bsdf = nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.location = (-200, -150)
    bsdf.inputs["Base Color"].default_value = _MIND_STONE_COLOR
    bsdf.inputs["Roughness"].default_value = 0.2
    bsdf.inputs["Metallic"].default_value = 0.8

    # ── Mix shader ───────────────────────────────────────────────────────────
    mix = nodes.new("ShaderNodeMixShader")
    mix.location = (100, 0)
    mix.inputs["Fac"].default_value = 0.6   # 60 % emission, 40 % BSDF

    # ── Output ───────────────────────────────────────────────────────────────
    out = nodes.new("ShaderNodeOutputMaterial")
    out.location = (350, 0)

    links.new(bsdf.outputs["BSDF"],       mix.inputs[1])
    links.new(emit.outputs["Emission"],   mix.inputs[2])
    links.new(mix.outputs["Shader"],      out.inputs["Surface"])

    return mat
