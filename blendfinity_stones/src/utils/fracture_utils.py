"""
fracture_utils — Reality Stone functionality.

Fractures the selected mesh using Blender's Cell Fracture add-on, applies
Rigid Body physics (Active) to every shard, and optionally bakes the sim.

Dependency: the 'Cell Fracture' add-on must be enabled in
  Edit → Preferences → Add-ons → search "Cell Fracture".
"""

import bpy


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