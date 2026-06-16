"""
WidgetItem — Blender PropertyGroup that holds per-stone data in the scene.
"""

import bpy
from bpy.props import StringProperty, BoolProperty
from bpy.types import PropertyGroup


class WidgetItem(PropertyGroup):
    """Custom PropertyGroup storing all data for one Infinity Stone widget."""

    image_path: StringProperty(
        name="Image Path",
        description="Path to the stone's thumbnail image",
        subtype='FILE_PATH',
    )
    image_loaded: BoolProperty(
        name="Image Loaded",
        description="Whether the thumbnail image loaded successfully",
        default=False,
    )
    error_message: StringProperty(
        name="Error Message",
        description="Last error message for this widget",
        default="",
    )
    function_identifier: StringProperty(
        name="Function ID",
        description="Key used to look up this stone's handler in the WIDGET_REGISTRY",
        default="",
    )
    function_description: StringProperty(
        name="Description",
        description="Human-readable description of what this stone does",
        default="",
    )