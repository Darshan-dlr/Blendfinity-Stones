"""
WidgetManager — creates and holds the list of Infinity Stone widget definitions.

All image paths are resolved relative to the add-on's assets/images/ folder so
the add-on works on any machine regardless of where it is installed.
"""

import os

# Resolve the assets directory relative to this file:
#   src/config/widget_manager.py  →  ../../assets
_SRC_CONFIG_DIR = os.path.dirname(os.path.abspath(__file__))
_SRC_DIR        = os.path.dirname(_SRC_CONFIG_DIR)
_ADDON_DIR      = os.path.dirname(_SRC_DIR)
ASSETS_DIR      = os.path.join(_ADDON_DIR, "assets")
IMAGES_DIR      = os.path.join(ASSETS_DIR, "images")
BLENDS_DIR      = os.path.join(ASSETS_DIR, "blends")


class WidgetManager:
    """Holds widget definitions and populates the Blender scene collection."""

    widgets_data: list = []

    @staticmethod
    def create_widgets():
        """Initialise widgets with asset paths resolved from the add-on folder."""
        import bpy

        WidgetManager.widgets_data = [
            {
                "name": "Time Stone",
                "image_path": os.path.join(IMAGES_DIR, "time.jpg"),
                "function": "time_function",
                "description": "Reverses the animation of the selected object and appends it after the original.",
            },
            {
                "name": "Reality Stone",
                "image_path": os.path.join(IMAGES_DIR, "reality.jpg"),
                "function": "reality_function",
                "description": "Fractures the selected mesh into pieces with rigid-body physics.",
            },
            {
                "name": "Space Stone",
                "image_path": os.path.join(IMAGES_DIR, "space.jpg"),
                "function": "space_function",
                "description": "Opens a space portal — links the Portal collection into the scene.",
            },
            {
                "name": "Power Stone",
                "image_path": os.path.join(IMAGES_DIR, "power.jpg"),
                "function": "power_function",
                "description": "Connects two selected objects with a lightning-bolt curve.",
            },
            {
                "name": "Soul Stone",
                "image_path": os.path.join(IMAGES_DIR, "soul.jpg"),
                "function": "soul_function",
                "description": "Takes you to the Soul World — applies the Soul World HDRI environment.",
            },
            {
                "name": "Mind Stone",
                "image_path": os.path.join(IMAGES_DIR, "mind.jpg"),
                "function": "mind_function",
                "description": "This will influence your mind to hire me.",
            },
            {
                "name": "Thanos Snap",
                "image_path": os.path.join(IMAGES_DIR, "snap.jpg"),
                "function": "snap_function",
                "description": "Dusts the selected object — applies the Infinity Snap disintegration effect.",
            },
        ]

        scene = bpy.context.scene
        scene.widget_items.clear()

        for widget in WidgetManager.widgets_data:
            item = scene.widget_items.add()
            item.name = widget["name"]
            item.image_path = os.path.abspath(widget["image_path"]).replace("\\", "/")
            item.function_identifier = widget["function"]
            item.function_description = widget["description"]
