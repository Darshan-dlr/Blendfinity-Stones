import os
import bpy

def load_hdri(hdri_path: str, switch_to_rendered: bool = True):
    """
    Loads an HDRI image into the world environment and optionally switches the viewport to Rendered mode.

    :param hdri_path: Absolute path to the HDRI file (e.g., .hdr or .exr)
    :param switch_to_rendered: If True, sets the viewport shading to 'RENDERED'
    """
    if not os.path.isfile(hdri_path):
        raise FileNotFoundError(f"HDRI file not found: {hdri_path}")

    # Ensure world uses nodes
    world = bpy.data.worlds.get("World")
    if not world:
        world = bpy.data.worlds.new("World")
        bpy.context.scene.world = world
    world.use_nodes = True
    node_tree = world.node_tree
    nodes = node_tree.nodes
    links = node_tree.links

    # Clear existing nodes
    nodes.clear()

    # Create environment texture node
    env_node = nodes.new(type="ShaderNodeTexEnvironment")
    env_node.image = bpy.data.images.load(hdri_path)
    env_node.location = (-300, 0)

    # Create background node
    bg_node = nodes.new(type="ShaderNodeBackground")
    bg_node.location = (0, 0)

    # Create output node
    output_node = nodes.new(type="ShaderNodeOutputWorld")
    output_node.location = (300, 0)

    # Link nodes
    links.new(env_node.outputs["Color"], bg_node.inputs["Color"])
    links.new(bg_node.outputs["Background"], output_node.inputs["Surface"])

    # Optionally switch viewport to rendered mode
    if switch_to_rendered:
        for area in bpy.context.screen.areas:
            if area.type == 'VIEW_3D':
                for space in area.spaces:
                    if space.type == 'VIEW_3D':
                        space.shading.type = 'RENDERED'
                        break