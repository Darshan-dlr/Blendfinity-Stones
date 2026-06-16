import bpy
from bpy.types import Panel

class WidgetListPanel(Panel):
    bl_label = "Blendfinity Stones"
    bl_idname = "VIEW3D_PT_widget_list"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = "Blendfinity Stones"

    def draw(self, context):
        layout = self.layout
        scene = context.scene
        
        for idx, widget in enumerate(scene.widget_items):
            self.draw_widget(layout, widget, idx)

    def draw_widget(self, layout, widget, index):
        box = layout.box()
        main_col = box.column(align=True)
        
        content_row = main_col.row(align=True)
        content_row.alignment = 'CENTER'
        
        if widget.image_loaded:
            img = bpy.data.images.get(f"widget_{widget.name}")
            if img and img.preview:
                content_row.template_icon(img.preview.icon_id, scale=6)
            else:
                content_row.label(text="", icon='IMAGE')
        else:
            content_row.label(text="", icon='ERROR')
        
        name_row = main_col.row()
        name_row.alignment = 'CENTER'
        name_row.label(text=widget.name)

        button_row = main_col.row()
        button_row.alignment = 'CENTER'
        
        btn_col = button_row.column(align=True)
        btn_row = btn_col.row(align=True)
        
        activate = btn_row.operator("object.widget_action", text="Activate", icon='PLAY')
        activate.widget_index = index
        
        info_button = btn_row.operator("object.show_info_message", text="", icon='INFO')
        info_button.widget_index = index

        if widget.error_message:
            err_row = main_col.row()
            err_row.alignment = 'CENTER'
            err_row.alert = True
            err_row.label(text=widget.error_message, icon='ERROR')