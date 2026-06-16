"""
Stone action handlers — each @widget_register-decorated function is the
callable that runs when its Infinity Stone is activated in the panel.
"""

import bpy
from ..config.widget_registry import widget_register
from ..config.widget_manager import BLENDS_DIR
from ..utils.animation_utils import reverse_and_append_animation
from ..utils.fracture_utils import fracture_object_with_rigid_body
from ..utils.hdri_utils import load_hdri
from ..utils.space_utils import link_collection_once
from ..utils.curve_utils import connect_objects_with_curve
from ..utils.snap_utils import snap
import os


# ── Time Stone ──────────────────────────────────────────────────────────────
@widget_register("time_function")
def handle_time_stone(context):
    """Reverses and appends the active object's animation."""
    print("Activating Time Stone")
    reverse_and_append_animation()


# ── Mind Stone ───────────────────────────────────────────────────────────────
@widget_register("mind_function")
def handle_mind_stone(context):
    """This will influence your mind to hire me."""
    # TODO: implement Mind Stone
    # (the description above is the only power this stone has for now)
    print("Activating Mind Stone — did it work? 👀")


# ── Power Stone ──────────────────────────────────────────────────────────────
@widget_register("power_function")
def handle_power_stone(context):
    """Connects two selected objects with a lightning-bolt Bezier curve."""
    print("Activating Power Stone")
    selected_objs = bpy.context.selected_objects
    if len(selected_objs) != 2:
        raise Exception("Please select exactly two objects")

    blend_file_path = os.path.join(BLENDS_DIR, "Thunder.blend")
    connect_objects_with_curve(selected_objs[0], selected_objs[1], blend_file_path)


# ── Space Stone ───────────────────────────────────────────────────────────────
@widget_register("space_function")
def handle_space_stone(context):
    """Links the space portal collection into the current scene."""
    print("Activating Space Stone")
    blend_file_path = os.path.join(BLENDS_DIR, "spacePortalExportable.blend")
    link_collection_once(blend_file_path, "Portal")


# ── Reality Stone ─────────────────────────────────────────────────────────────
@widget_register("reality_function")
def handle_reality_stone(context):
    """Fractures the selected mesh with cell fracture + rigid body physics."""
    print("Activating Reality Stone")
    fracture_object_with_rigid_body(run_simulation=True, frame_end=150)


# ── Soul Stone ────────────────────────────────────────────────────────────────
@widget_register("soul_function")
def handle_soul_stone(context):
    """Applies the Soul World HDRI and switches viewport to Rendered mode."""
    print("Activating Soul Stone")
    hdri_path = os.path.join(BLENDS_DIR, "SoulWorld.hdr")
    load_hdri(hdri_path, switch_to_rendered=True)


# ── Thanos Snap ───────────────────────────────────────────────────────────────
@widget_register("snap_function")
def handle_snap(context):
    """Disintegrates the selected object with a particle+explode effect."""
    print("Activating Thanos Snap")
    snap()