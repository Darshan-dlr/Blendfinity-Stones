"""
Main entry point for the Blendfinity Stones add-on.
Handles class registration with Blender and wires up widget initialisation.
"""

import bpy
from bpy.props import CollectionProperty
from bpy.utils import register_class, unregister_class

from .config.widget_registry import WIDGET_REGISTRY          # noqa: F401 – populates registry as side-effect
from .config.widget_manager import WidgetManager
from .types.widget_item import WidgetItem
from .panels.widget_list_panel import WidgetListPanel
from .operators.widget_action import WidgetActionOperator
from .operators.reload_image import ReloadImageOperator
from .operators.show_info_message import ShowInfoMessageOperator
from .utils.image_loader import ImageLoader

# Import stone action handlers so their @widget_register decorators run
from . operators import stone_actions  # noqa: F401

classes = (
    WidgetItem,
    WidgetActionOperator,
    ReloadImageOperator,
    ShowInfoMessageOperator,
    WidgetListPanel,
)


def register():
    for cls in classes:
        register_class(cls)

    bpy.types.Scene.widget_items = CollectionProperty(type=WidgetItem)

    # Populate the stone list
    WidgetManager.create_widgets()

    # Load thumbnail images after a short delay so Blender's UI is ready
    bpy.app.timers.register(
        lambda: [ImageLoader.load_widget_image(w) for w in bpy.context.scene.widget_items],
        first_interval=2.0,
    )


def unregister():
    for cls in reversed(classes):
        unregister_class(cls)

    del bpy.types.Scene.widget_items


if __name__ == "__main__":
    register()