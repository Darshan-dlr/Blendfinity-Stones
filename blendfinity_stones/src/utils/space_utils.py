"""
space_utils — Space Stone functionality.

Links an external .blend collection into the current scene as an instance.
"""

import os
import bpy


def link_collection_once(blend_path: str, collection_name: str):
    """
    Links a collection from a .blend file and creates one instance of it in the scene.
    Safe to call multiple times — returns the existing instance if one already exists.

    :param blend_path: Absolute path to the source .blend file.
    :param collection_name: Name of the collection inside that .blend file.
    :returns: The instance object, or None on failure.
    """
    if not os.path.exists(blend_path):
        raise FileNotFoundError(
            f"Space Stone: .blend file not found at '{blend_path}'.\n"
            f"Place 'spacePortalExportable.blend' in the add-on's assets/blends/ folder."
        )

    collection_dir  = blend_path + "\\Collection\\"
    collection_path = collection_dir + collection_name

    # Link only if not already in bpy.data
    if collection_name not in bpy.data.collections:
        bpy.ops.wm.link(
            filepath=collection_path,
            directory=collection_dir,
            filename=collection_name,
        )

    linked_collection = bpy.data.collections.get(collection_name)
    if not linked_collection:
        raise RuntimeError(f"Space Stone: collection '{collection_name}' not found after linking.")

    # Avoid creating duplicate instances
    for obj in bpy.data.objects:
        if obj.instance_type == 'COLLECTION' and obj.instance_collection == linked_collection:
            print(f"Space Stone: instance of '{collection_name}' already in scene.")
            return obj

    # Create the collection instance
    instance_obj = bpy.data.objects.new(collection_name + "_instance", None)
    instance_obj.instance_type = 'COLLECTION'
    instance_obj.instance_collection = linked_collection
    bpy.context.scene.collection.objects.link(instance_obj)

    print(f"[✓] Space Stone: linked and instanced collection '{collection_name}'.")
    return instance_obj