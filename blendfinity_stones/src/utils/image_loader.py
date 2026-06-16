"""
ImageLoader — loads thumbnail images for Infinity Stone widgets.
"""

import os
import bpy


class ImageLoader:
    @staticmethod
    def load_widget_image(widget_item):
        """
        Load the thumbnail image for a widget item into Blender's image data block.

        :param widget_item: A WidgetItem PropertyGroup instance from scene.widget_items.
        :returns: True on success, False on failure (error stored in widget_item.error_message).
        """
        try:
            if not os.path.exists(widget_item.image_path):
                raise FileNotFoundError(f"Image not found: {widget_item.image_path}")

            img_name = f"widget_{widget_item.name}"

            # Clean up any stale existing image with the same name
            if img_name in bpy.data.images:
                img = bpy.data.images[img_name]
                if img.users <= 1:
                    bpy.data.images.remove(img)
                else:
                    img.user_clear()

            # Load and register the image
            img = bpy.data.images.load(widget_item.image_path)
            img.name = img_name
            img.preview_ensure()

            bpy.ops.wm.redraw_timer(type='DRAW_WIN_SWAP', iterations=1)

            widget_item.image_loaded = True
            widget_item.error_message = ""
            return True

        except Exception as e:
            widget_item.image_loaded = False
            widget_item.error_message = str(e)
            return False