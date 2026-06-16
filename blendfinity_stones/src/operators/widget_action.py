"""
WidgetActionOperator — activates the Infinity Stone at widget_index.
"""

import bpy
from bpy.types import Operator
from bpy.props import IntProperty

from ..config.widget_registry import WIDGET_REGISTRY


class WidgetActionOperator(Operator):
    bl_idname = "object.widget_action"
    bl_label = "Activate Widget"
    bl_description = "Activate this Infinity Stone to trigger its power"

    widget_index: IntProperty()

    def execute(self, context):
        widget = context.scene.widget_items[self.widget_index]

        if widget.function_identifier in WIDGET_REGISTRY:
            try:
                WIDGET_REGISTRY[widget.function_identifier](context)
                return {'FINISHED'}
            except Exception as e:
                widget.error_message = str(e)
                self.report({'ERROR'}, str(e))
        else:
            widget.error_message = f"Function '{widget.function_identifier}' not found in registry"

        return {'CANCELLED'}