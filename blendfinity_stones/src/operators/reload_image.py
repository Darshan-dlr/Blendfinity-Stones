import bpy
from bpy.types import Operator
from bpy.props import IntProperty

class ReloadImageOperator(Operator):
    bl_idname = "object.reload_image"
    bl_label = "Reload Image"
    
    widget_index: IntProperty()

    def execute(self, context):
        widget = context.scene.widget_items[self.widget_index]
        from ..utils.image_loader import ImageLoader
        ImageLoader.load_widget_image(widget)
        return {'FINISHED'}