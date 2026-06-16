"""
ShowInfoMessageOperator — displays a stone's description in Blender's info bar.
"""

import bpy
from bpy.types import Operator
from bpy.props import IntProperty

from ..config.widget_manager import WidgetManager


class ShowInfoMessageOperator(Operator):
    bl_idname = "object.show_info_message"
    bl_label = "Show Stone Info"
    bl_description = "Show a description of this Infinity Stone's power"

    widget_index: IntProperty()

    def execute(self, context):
        widget = context.scene.widget_items[self.widget_index]

        # Look up description from WidgetManager (source of truth for metadata)
        widget_data = next(
            (item for item in WidgetManager.widgets_data if item["name"] == widget.name),
            None,
        )

        if widget_data and "description" in widget_data:
            self.report({'INFO'}, widget_data["description"])
        elif widget.function_description:
            self.report({'INFO'}, widget.function_description)
        else:
            self.report({'INFO'}, "No description available.")

        return {'FINISHED'}