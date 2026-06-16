import bpy
import os
import threading
import time
from bpy.props import (StringProperty, BoolProperty, IntProperty, CollectionProperty)
from bpy.types import (Panel, Operator, PropertyGroup)

# ======================
# CONFIGURATION
# ======================
class WidgetItem(PropertyGroup):
    """Custom widget class containing all widget data and functionality"""
    image_path: StringProperty(
        name="Image Path",
        description="Path to the widget image",
        subtype='FILE_PATH'
    )
    image_loaded: BoolProperty(
        name="Image Loaded",
        description="Whether the image loaded successfully",
        default=False
    )
    error_message: StringProperty(
        name="Error Message",
        description="Last error message for this widget",
        default=""
    )
    function_identifier: StringProperty(
        name="Function ID",
        description="Identifier for associated function",
        default=""
    )
    function_description : StringProperty(
        name="'Description about the function",
        default=""
    )

SUPPORTED_EXTENSIONS = {'.jpg', '.jpeg', '.png', '.tga', '.bmp', '.exr'}
WIDGET_REGISTRY = {}

# ======================
# CORE FUNCTIONALITY
# ======================
def widget_register(name):
    """Decorator to register widget functions"""
    def decorator(func):
        WIDGET_REGISTRY[name] = func
        return func
    return decorator

class WidgetManager:
    widgets_data = []
    @staticmethod
    def create_widgets():
        """Initialize widgets with associated data"""
        WidgetManager.widgets_data = [  # Store to class variable
            {
                "name": "Time Stone",
                "image_path": r"C:/Users/Darshan/Downloads/time.jpg",
                "function": "time_function",
                "description": "This will reverse the animation for the selected object "
            },
            {
                "name": "Reality Stone",
                "image_path": r"C:/Users/Darshan/Downloads/reality.jpg",
                "function": "reality_function",
                "description": "This will convert the human to peices of stone."
            },
            {
                "name": "Space Stone",
                "image_path": r"C:/Users/Darshan/Downloads/space.jpg",
                "function": "space_function",
                "description": "This will open a space portal."
            },
            {
                "name": "Power Stone",
                "image_path": r"C:/Users/Darshan/Downloads/power.jpg",
                "function": "power_function",
                "description": "This will shots the thunder laser kind of energy"
            },
            {
                "name": "Soul Stone",
                "image_path": r"C:/Users/Darshan/Downloads/soul.jpg",
                "function": "soul_function",
                "description": "This will take you to the soul world."
            },
            {
                "name": "Mind Stone",
                "image_path": r"C:/Users/Darshan/Downloads/mind.jpg",
                "function": "mind_function",
                "description": "This will influence your mind to hire me"
            },
            {
                "name": "Thanos Snap",
                "image_path": r"C:/Users/Darshan/Downloads/snap.jpg",
                "function": "snap_function",
                "description": "dusts the object selected"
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

# ======================
# IMAGE MANAGEMENT
# ======================
class ImageLoader:
    @staticmethod
    def load_widget_image(widget_item):
        """Load image for a specific widget"""
        try:
            if not os.path.exists(widget_item.image_path):
                raise FileNotFoundError(f"File not found: {widget_item.image_path}")
            
            img_name = f"widget_{widget_item.name}"
            
            # Clean existing image
            if img_name in bpy.data.images:
                img = bpy.data.images[img_name]
                if img.users == 1:
                    bpy.data.images.remove(img)
                else:
                    img.user_clear()
            
            # Load new image
            img = bpy.data.images.load(widget_item.image_path)
            img.name = img_name
            img.preview_ensure()
            
            # Force UI update
            bpy.ops.wm.redraw_timer(type='DRAW_WIN_SWAP', iterations=1)
            
            widget_item.image_loaded = True
            widget_item.error_message = ""
            return True
            
        except Exception as e:
            widget_item.image_loaded = False
            widget_item.error_message = str(e)
            return False
# ======================
# UI PANEL (VERTICAL LIST)
# ======================
class WidgetListPanel(Panel):
    bl_label = "Infinity Stones"
    bl_idname = "VIEW3D_PT_widget_list"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = "Infinity Stones"

    def draw(self, context):
        layout = self.layout
        scene = context.scene
        
        for idx, widget in enumerate(scene.widget_items):
            self.draw_widget(layout, widget, idx)

    def draw_widget(self, layout, widget, index):
        box = layout.box()
        main_col = box.column(align=True)
        
        # Centered content row
        content_row = main_col.row(align=True)
        content_row.alignment = 'CENTER'
        
        # Image Preview
        if widget.image_loaded:
            img = bpy.data.images.get(f"widget_{widget.name}")
            if img and img.preview:
                content_row.template_icon(img.preview.icon_id, scale=6)
            else:
                content_row.label(text="", icon='IMAGE')
        else:
            content_row.label(text="", icon='ERROR')
        
        # Stone Name (centered below image)
        name_row = main_col.row()
        name_row.alignment = 'CENTER'
        name_row.label(text=widget.name)

        # Centered buttons
        button_row = main_col.row()
        button_row.alignment = 'CENTER'
        
        # Create inner column for buttons
        btn_col = button_row.column(align=True)
        btn_row = btn_col.row(align=True)
        
        # Activate button (full width)
        activate = btn_row.operator("object.widget_action", text="Activate", icon='PLAY')
        activate.widget_index = index
        
        # Reload button (aligned with activate)
        # btn_row.operator("object.reload_image", text="", icon='FILE_REFRESH').widget_index = index
        
        # # Info button to show a message (centered)
        info_button = btn_row.operator("object.show_info_message", text="", icon='INFO')
        info_button.widget_index = index

        # Error message (centered)
        if widget.error_message:
            err_row = main_col.row()
            err_row.alignment = 'CENTER'
            err_row.alert = True
            err_row.label(text=widget.error_message, icon='ERROR')
            
# ======================
# OPERATORS
# ======================


class WidgetActionOperator(Operator):
    bl_idname = "object.widget_action"
    bl_label = "Activate Widget"
    bl_description = "Activate this Infinity Stone to trigger its power"  # ✅ Tooltip here!
    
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
            widget.error_message = f"Function {widget.function_identifier} not found"

        return {'CANCELLED'}

class ReloadImageOperator(Operator):
    bl_idname = "object.reload_image"
    bl_label = "Reload Image"
    widget_index: IntProperty()

    def execute(self, context):
        widget = context.scene.widget_items[self.widget_index]
        ImageLoader.load_widget_image(widget)
        return {'FINISHED'}

class ShowInfoMessageOperator(Operator):
    bl_idname = "object.show_info_message"
    bl_label = "Show Info Message"
    widget_index: IntProperty()
    
    def execute(self, context):
        widget = context.scene.widget_items[self.widget_index]
        widget_data = next((item for item in WidgetManager.widgets_data if item["name"] == widget.name), None)
        print('>>>>>>>>>>>>>>>>>>>>>>>>>>>>')
        print(widget)
        if widget_data and "function_description" in widget_data:
            self.report({'INFO'}, widget_data["function_description"])
        else:
            self.report({'INFO'}, "No description available.")
        
        return {'FINISHED'}


# ======================
# REGISTRATION
# ======================
classes = (
    WidgetItem,
    WidgetActionOperator,
    ReloadImageOperator,
    WidgetListPanel,
    ShowInfoMessageOperator,
)

def register():
    from bpy.utils import register_class
    
    for cls in classes:
        register_class(cls)
    
    bpy.types.Scene.widget_items = CollectionProperty(type=WidgetItem)
    WidgetManager.create_widgets()
    
    # Load initial images after delay
    bpy.app.timers.register(
        lambda: [ImageLoader.load_widget_image(w) for w in bpy.context.scene.widget_items],
        first_interval=2.0
    )

    bpy.app.timers.register(
        lambda: [ShowInfoMessageOperator.execute(w) for w in bpy.context.scene.widget_items],
        first_interval=2.0
    )


def unregister():
    from bpy.utils import unregister_class
    
    for cls in reversed(classes):
        unregister_class(cls)
    
    del bpy.types.Scene.widget_items

# ======================
# EXAMPLE USAGE
# ======================
@widget_register("time_function")
def handle_time_stone(context):
    """Time Stone functionality"""
    print("Activating Time Stone")
    reverse_and_append_animation()   

@widget_register("mind_function")
def handle_mind_stone(context):
    """Mind Stone functionality"""
    print("Activating Mind Stone")

@widget_register("power_function")
def handle_power_stone(context):
    """Power Stone functionality"""
    print("Activating Power Stone")
    # Select two objects in the viewport before running the script
    selected_objs = bpy.context.selected_objects
    if len(selected_objs) != 2:
        raise Exception("Please select exactly two objects")

    # Update this path to point to your thunder.blend file
    blend_file_path = r"C:\Users\Darshan\Documents\Thunder.blend"

    connect_objects_with_curve(selected_objs[0], selected_objs[1], blend_file_path)


@widget_register("space_function")
def handle_space_stone(context):
    """Space Stone functionality"""
    print("Activating Space Stone")
    blend_file_path = r"C:\Users\Darshan\Documents\spacePortalExportable.blend"
    collection_to_link = "Portal"
    link_collection_once(blend_file_path, collection_to_link)


@widget_register("reality_function")
def handle_reality_stone(context):
    """Reality Stone functionality"""
    print("Activating Reality Stone")
    fracture_object_with_rigid_body(run_simulation=True, frame_end=150)

@widget_register("soul_function")
def handle_soul_stone(context):
    """Soul Stone functionality"""
    load_hdri(r"C:\Users\Darshan\Documents\SoulWorld.hdr", switch_to_rendered=True)


@widget_register("snap_function")
def handle_soul_stone(context):
    """snap_function Stone functionality"""
    snap()

################3 for time stone
from typing import Optional, Tuple


def get_frame_range(obj: bpy.types.Object, frame_range: Optional[Tuple[int, int]] = None) -> Tuple[int, int]:
    """
    Determines the start and end frames for the animation range on the given object.
    If a frame range is provided, it uses that. Otherwise, it calculates based on keyframes.
    """
    action = obj.animation_data.action
    keyframes = [kp.co.x for fc in action.fcurves for kp in fc.keyframe_points]

    if not keyframes:
        raise ValueError(f"No keyframes found for object '{obj.name}'.")

    if frame_range is not None:
        return frame_range

    return int(min(keyframes)), int(max(keyframes))


def collect_keyframes(obj: bpy.types.Object, start: int, end: int):
    """
    Collects keyframe data (frame, value, interpolation) from the given object within the specified frame range.
    """
    action = obj.animation_data.action
    fcurve_data = {}

    for fcurve in action.fcurves:
        key_data = []
        for keyframe in fcurve.keyframe_points:
            frame = keyframe.co.x
            if start <= frame <= end:
                key_data.append((frame, keyframe.co.y, keyframe.interpolation))
        fcurve_data[fcurve] = key_data

    return fcurve_data


def append_reversed_keyframes(obj: bpy.types.Object, keyframe_data: dict, start: int, end: int):
    """
    Appends reversed keyframe data to the object's existing animation, starting after the original animation ends.
    """
    duration = end - start
    insert_start = end + 1

    for fcurve, keyframes in keyframe_data.items():
        for frame, value, interpolation in keyframes:
            mirrored_frame = insert_start + (end - frame)
            new_kf = fcurve.keyframe_points.insert(mirrored_frame, value)
            new_kf.interpolation = interpolation
        fcurve.update()


def reverse_and_append_animation(obj: Optional[bpy.types.Object] = None, frame_range: Optional[Tuple[int, int]] = None) -> None:
    """
    Main entry point: reverses the animation of the given object and appends it after the original.
    If no object is provided, uses the active selection.
    """
    obj = obj or bpy.context.active_object

    if obj is None:
        raise ValueError("No object selected or provided.")

    if not obj.animation_data or not obj.animation_data.action:
        raise ValueError(f"Object '{obj.name}' has no animation data.")

    start_frame, end_frame = get_frame_range(obj, frame_range)
    keyframes = collect_keyframes(obj, start_frame, end_frame)
    append_reversed_keyframes(obj, keyframes, start_frame, end_frame)

    print(f"[✓] Animation reversed and appended for '{obj.name}' from frames {start_frame}–{end_frame}.")



# reality stone
def fracture_object_with_rigid_body(
    collection_name: str = "Fracture_Collection",
    cell_scale=(0.95, 0.95, 0.95),
    run_simulation: bool = False,
    frame_end: int = 100,
    ground_offset: float = 2.0
):
    """
    Fractures the selected mesh object using Cell Fracture and applies rigid body physics (Active)
    to all fractured pieces. Optionally runs the simulation after setup.

    :param collection_name: Name of the collection to place fractured objects into.
    :param cell_scale: Tuple for the scale of the fracture cells.
    :param run_simulation: If True, runs the simulation from frame 1 to `frame_end`.
    :param frame_end: End frame for the rigid body simulation (used if run_simulation is True).
    :param ground_offset: Vertical gap between object and the generated ground plane.
    """
    selected_objects = bpy.context.selected_objects
    if len(selected_objects) != 1 or selected_objects[0].type != 'MESH':
        raise ValueError("Please select exactly one mesh object to fracture.")

    original_obj = selected_objects[0]

       # Create ground plane if missing
    plane_name = "FractureGroundPlane"
    if plane_name not in bpy.data.objects:
        bpy.ops.mesh.primitive_plane_add(size=10, location=(0, 0, 0))
        plane = bpy.context.active_object
        plane.name = plane_name

        # Offset the plane far below the object
        bottom_z = original_obj.location.z - original_obj.dimensions.z / 2
        plane.location.z = bottom_z - ground_offset

        bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
        bpy.ops.rigidbody.object_add()
        plane.rigid_body.type = 'PASSIVE'
    else:
        plane = bpy.data.objects[plane_name]
        if not plane.rigid_body:
            bpy.context.view_layer.objects.active = plane
            bpy.ops.rigidbody.object_add()
            plane.rigid_body.type = 'PASSIVE'


    # Ensure only target object is selected
    bpy.ops.object.select_all(action='DESELECT')
    original_obj.select_set(True)
    bpy.context.view_layer.objects.active = original_obj

    # Add Rigid Body World if missing
    if not bpy.context.scene.rigidbody_world:
        bpy.ops.rigidbody.world_add()

    # Perform cell fracture
    try:
        bpy.ops.object.add_fracture_cell_objects(
            source={'VERT_OWN'},
            cell_scale=cell_scale,
            recursion=0,
            margin=0.0,
            use_smooth_faces=False,
            use_sharp_edges=False,
            source_limit=100,
            collection_name=collection_name
        )
    except Exception as e:
        raise RuntimeError(f"Cell fracture failed: {e}")

    # Hide original object
    original_obj.hide_set(True)
    original_obj.hide_render = True

    fracture_collection = bpy.data.collections.get(collection_name)
    if not fracture_collection:
        raise RuntimeError(f"Fracture collection '{collection_name}' not found.")

    # Add rigid body to fractured chunks
    bpy.ops.object.select_all(action='DESELECT')
    for obj in fracture_collection.objects:
        if obj.type == 'MESH' and obj.name != original_obj.name:
            obj.select_set(True)

    for obj in bpy.context.selected_objects:
        bpy.context.view_layer.objects.active = obj
        bpy.ops.rigidbody.object_add()
        obj.rigid_body.type = 'ACTIVE'

    print(f"Fracture complete. {len(bpy.context.selected_objects)} rigid bodies added to '{collection_name}'.")

    bpy.ops.object.select_all(action='DESELECT')
    # Run simulation if requested
    if run_simulation:
        scene = bpy.context.scene
        scene.frame_start = 1
        scene.frame_end = frame_end
        scene.frame_set(1)

        print(f"Running simulation from frame 1 to {frame_end}...")
        for frame in range(1, frame_end + 1):
            scene.frame_set(frame)


# Snap

import bpy
import math
import mathutils

def create_subdivision_modifier(obj, levels=2, render_levels=2):
    """
    Adds a subdivision surface modifier to the object.

    :param obj: The object to add the modifier to.
    :param levels: Number of subdivision levels for viewport.
    :param render_levels: Number of subdivision levels for rendering.
    """
    subsurf = obj.modifiers.new(name="Subdivision", type='SUBSURF')
    subsurf.levels = levels
    subsurf.render_levels = render_levels
    subsurf.subdivision_type = 'CATMULL_CLARK'
    return subsurf

def create_particle_system(obj, lifetime=100, grid_resolution=50, frame_end=56):
    """
    Adds a particle system to the object with specified settings.

    :param obj: The object to add the particle system to.
    :param lifetime: Lifetime of the particles.
    :param grid_resolution: Resolution of the particle grid.
    :param frame_end: End frame for particle system.
    """
    particle_settings = bpy.data.particles.new(name="ParticleSettings")
    particle_settings.render_type = 'NONE'
    particle_settings.effector_weights.gravity = 0.567
    particle_settings.lifetime = lifetime
    particle_settings.distribution = 'GRID'
    particle_settings.invert_grid = True
    particle_settings.hexagonal_grid = True
    particle_settings.grid_resolution = grid_resolution
    particle_settings.frame_end = frame_end

    particle_mod = obj.modifiers.new(name="ParticleSystem", type='PARTICLE_SYSTEM')
    psys = obj.particle_systems[-1]
    psys.settings = particle_settings
    return particle_mod

def create_explode_modifier(obj):
    """
    Adds an explode modifier to the object.

    :param obj: The object to add the explode modifier to.
    """
    explode = obj.modifiers.new(name="Explode", type='EXPLODE')
    explode.show_alive = True
    explode.show_dead = False
    explode.show_unborn = True
    explode.use_edge_cut = False
    explode.use_size = False
    return explode

def move_modifier(obj, mod_name, target_index):
    """
    Moves the specified modifier to the target index.

    :param obj: The object to modify.
    :param mod_name: The name of the modifier.
    :param target_index: The target index to move the modifier to.
    """
    mods = obj.modifiers
    mod = mods.get(mod_name)
    while mods.find(mod.name) > target_index:
        bpy.ops.object.modifier_move_up({'object': obj}, modifier=mod.name)
    while mods.find(mod.name) < target_index:
        bpy.ops.object.modifier_move_down({'object': obj}, modifier=mod.name)

def add_wind_effector_old(obj, strength=10, offset=(-2.0, -1.7, -0.88), rotation_angle=60):
    """
    Adds a wind effector to the scene and positions it relative to the object.

    :param obj: The object to position the wind effector relative to.
    :param strength: The strength of the wind.
    :param offset: Offset for the wind's position relative to the object.
    :param rotation_angle: Rotation angle for the wind effector.
    """
    bpy.ops.object.effector_add(type='WIND', align='WORLD', location=(0, 0, 0))
    wind = bpy.context.object
    wind.name = "Wind"
    wind.field.strength = strength

    wind.location = obj.location + mathutils.Vector(offset)
    direction = (obj.location - wind.location).normalized()
    rotation = direction.to_track_quat('Z', 'Y').to_euler()
    rotation.z += math.radians(rotation_angle)
    wind.rotation_euler = rotation
    return wind

def add_wind_force(obj, strength=15, offset=(-2.0, -1.7, -0.88), rotation_xyz=(53, -23, 151)):
    """
    Adds a wind force field at an offset to the given object with a hardcoded rotation.
    
    Parameters:
        obj (bpy.types.Object): The target object near which the wind is added.
        strength (float): Strength of the wind.
        offset (tuple): Offset from the object's location.
        rotation_xyz (tuple): Rotation in degrees (x, y, z).
    
    Returns:
        wind (bpy.types.Object): The wind object.
    """
    bpy.ops.object.effector_add(type='WIND', align='WORLD', location=(0, 0, 0))
    wind = bpy.context.object
    wind.name = "Wind"
    wind.field.strength = strength

    # Place wind at the offset from the object
    wind.location = obj.location + mathutils.Vector(offset)

    # Hardcoded rotation (convert degrees to radians)
    x_deg, y_deg, z_deg = rotation_xyz
    wind.rotation_euler = (
        math.radians(x_deg),
        math.radians(y_deg),
        math.radians(z_deg)
    )

    return wind

def add_turbulence_effector(obj, strength=20):
    """
    Adds a turbulence effector to the scene at the object's location.

    :param obj: The object to position the turbulence effector at.
    :param strength: The strength of the turbulence.
    """
    bpy.ops.object.effector_add(type='TURBULENCE', align='WORLD', location=obj.location)
    turb = bpy.context.object
    turb.name = "Turbulence"
    turb.field.strength = strength
    return turb

def snap():
    obj = bpy.context.active_object
    if obj is None:
        raise ValueError("No object selected")

    # === Create Modifiers ===
    create_subdivision_modifier(obj)
    create_particle_system(obj)
    create_explode_modifier(obj)

    # === Ensure Modifier Order: Subdivision -> ParticleSystem -> Explode ===
    move_modifier(obj, "Subdivision", 0)
    move_modifier(obj, "ParticleSystem", 1)
    move_modifier(obj, "Explode", 2)

    # === Add Effectors ===
    add_wind_force(obj)
    add_turbulence_effector(obj)

    obj.select_set(True)
    bpy.context.scene.tool_settings.use_transform_data_origin = True
    
    # Rotate 180 degrees around X axis (π radians)
    bpy.ops.transform.rotate(
        value=math.pi,          # 180 degrees in radians
        orient_axis='X',        # Changed to X axis
        orient_type='GLOBAL',   # Use global coordinates
        constraint_axis=(False, False, True))



# soul stone
import os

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




# Space stone

def link_collection_once(blend_path, collection_name):
    """
    Links a collection from a .blend file and adds one instance of it to the scene.
    
    :param blend_path: Path to the .blend file.
    :param collection_name: Name of the collection to link and instance.
    :return: The created instance object.
    """
    if not os.path.exists(blend_path):
        print(f"Blend file not found: {blend_path}")
        return None

    # Construct the directory and filepath for linking the collection
    collection_dir = blend_path + "\\Collection\\"
    collection_path = collection_dir + collection_name

    # If collection already exists in bpy.data, skip linking again
    if collection_name not in bpy.data.collections:
        bpy.ops.wm.link(
            filepath=collection_path,
            directory=collection_dir,
            filename=collection_name
        )

    # Get the linked collection
    linked_collection = bpy.data.collections.get(collection_name)
    if not linked_collection:
        print(f"Collection '{collection_name}' not found after linking.")
        return None

    # Avoid duplicate instances: delete existing instances if needed
    for obj in bpy.data.objects:
        if obj.instance_type == 'COLLECTION' and obj.instance_collection == linked_collection:
            print(f"Instance of collection '{collection_name}' already exists.")
            return obj

    # Create one instance object of the collection
    instance_obj = bpy.data.objects.new(collection_name + "_instance", None)
    instance_obj.instance_type = 'COLLECTION'
    instance_obj.instance_collection = linked_collection
    bpy.context.scene.collection.objects.link(instance_obj)

    print(f"Successfully linked and instanced collection '{collection_name}'.")
    return instance_obj

# Power stone





import bpy
import os

def connect_objects_with_curve(obj1, obj2, blend_file_path):
    """
    Appends a BezierCurve from a .blend file and connects its start and end points to two selected objects.
    
    Parameters:
        obj1 (bpy.types.Object): First selected object (start point)
        obj2 (bpy.types.Object): Second selected object (end point)
        blend_file_path (str): Full path to the thunder.blend file
    """
    # Append the BezierCurve from the specified .blend file
    inner_path = "Object"
    curve_name = "BezierCurve"
    
    try:
        # Append the curve object
        bpy.ops.wm.append(
            filepath=os.path.join(blend_file_path, inner_path, curve_name),
            directory=os.path.join(blend_file_path, inner_path),
            filename=curve_name
        )
    except RuntimeError:
        raise Exception(f"Could not append '{curve_name}' from {blend_file_path}")
    
    # Get the appended curve object
    curve_obj = bpy.data.objects.get(curve_name)
    if not curve_obj:
        raise Exception("Appended curve not found in the scene")
    
    # Ensure the curve data is a Bezier curve
    if not curve_obj.data:
        raise Exception("Appended object is not a curve")
    
    curve_data = curve_obj.data
    if len(curve_data.splines) == 0 or curve_data.splines[0].type != 'BEZIER':
        raise Exception("Appended curve has no Bezier splines")
    
    spline = curve_data.splines[0]
    bezier_points = spline.bezier_points
    if len(bezier_points) < 2:
        raise Exception("Appended curve needs at least two Bezier points")
    
    # Calculate the local coordinates relative to the curve's transform
    matrix = curve_obj.matrix_world.inverted()
    local_start = matrix @ obj1.location
    local_end = matrix @ obj2.location
    
    # Update the Bezier points' coordinates
    bezier_points[0].co = local_start
    bezier_points[-1].co = local_end
    
    # Update the curve data to reflect changes
    curve_data.update()





if __name__ == "__main__":
    register()
    