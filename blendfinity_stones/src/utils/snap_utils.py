"""
snap_utils — Thanos Snap disintegration effect.

Applies Subdivision Surface + Particle System + Explode modifiers to the
selected object, then adds Wind and Turbulence force fields to carry the
particles away — recreating the iconic Infinity Snap dusting effect.
"""

import bpy
import math
import mathutils


def create_subdivision_modifier(obj, levels=2, render_levels=2):
    """
    Adds a Subdivision Surface modifier to increase mesh resolution,
    giving the particle system more geometry to work with.

    # TODO: expose levels as a user-facing add-on preference so artists
    #       can trade off quality vs. performance per object.
    """
    subsurf = obj.modifiers.new(name="Subdivision", type='SUBSURF')
    subsurf.levels = levels
    subsurf.render_levels = render_levels
    subsurf.subdivision_type = 'CATMULL_CLARK'
    return subsurf


def create_particle_system(obj, lifetime=100, grid_resolution=50, frame_end=56):
    """
    Adds a grid-based particle system that drives the Explode modifier.

    # TODO: lifetime, grid_resolution, and frame_end were tuned by hand for
    #       a specific scene. Future improvement: auto-calculate frame_end
    #       from the scene's current frame range, and scale grid_resolution
    #       to the object's polygon count so dense meshes don't slow down.
    # TODO: gravity (0.567) was eyeballed — expose as a preference or derive
    #       from the scene's existing gravity setting.
    """
    particle_settings = bpy.data.particles.new(name="ParticleSettings")
    particle_settings.render_type = 'NONE'
    particle_settings.effector_weights.gravity = 0.567   # TODO: derive from scene gravity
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
    """Adds an Explode modifier that scatters faces along particle trajectories."""
    explode = obj.modifiers.new(name="Explode", type='EXPLODE')
    explode.show_alive = True
    explode.show_dead = False
    explode.show_unborn = True
    explode.use_edge_cut = False
    explode.use_size = False
    return explode


def move_modifier(obj, mod_name, target_index):
    """Moves a named modifier to the specified stack index."""
    mods = obj.modifiers
    mod = mods.get(mod_name)
    while mods.find(mod.name) > target_index:
        bpy.ops.object.modifier_move_up({'object': obj}, modifier=mod.name)
    while mods.find(mod.name) < target_index:
        bpy.ops.object.modifier_move_down({'object': obj}, modifier=mod.name)


def add_wind_force(obj, strength=15, offset=(-2.0, -1.7, -0.88), rotation_xyz=(53, -23, 151)):
    """
    Adds a Wind force field near the object to carry particles in one direction.

    # TODO: offset (-2.0, -1.7, -0.88) and rotation (53°, -23°, 151°) were
    #       manually tuned to look good for a human-scale object facing the
    #       default camera. For arbitrary scenes they will look wrong.
    #       Future improvement: compute wind direction from the active camera's
    #       view vector so dust always blows "away" from the viewer.
    # TODO: strength=15 is a fixed value — heavier/larger objects should use
    #       a higher strength. Could be auto-scaled by object bounding-box volume.
    """
    bpy.ops.object.effector_add(type='WIND', align='WORLD', location=(0, 0, 0))
    wind = bpy.context.object
    wind.name = "Wind"
    wind.field.strength = strength

    # TODO: offset is relative to the object origin — doesn't account for
    #       object scale or rotation, so it may land inside the mesh for
    #       small objects or far away for large ones.
    wind.location = obj.location + mathutils.Vector(offset)

    x_deg, y_deg, z_deg = rotation_xyz
    wind.rotation_euler = (
        math.radians(x_deg),
        math.radians(y_deg),
        math.radians(z_deg),
    )
    return wind


def add_turbulence_effector(obj, strength=20):
    """
    Adds a Turbulence force field at the object's location to randomise
    particle paths and break up the uniformity of the wind direction.

    # TODO: strength=20 is hardcoded. Very small or very large objects will
    #       need proportionally different values. Consider scaling by
    #       max(obj.dimensions) as a rough heuristic.
    # TODO: turbulence is placed exactly at the object origin — ideally it
    #       should be offset slightly upward so it interacts with particles
    #       as they leave the surface rather than at the pivot point.
    """
    bpy.ops.object.effector_add(type='TURBULENCE', align='WORLD', location=obj.location)
    turb = bpy.context.object
    turb.name = "Turbulence"
    turb.field.strength = strength
    return turb


def snap():
    """
    Main entry point for the Thanos Snap effect.
    Sets up the full modifier + force-field stack on the active object.
    """
    obj = bpy.context.active_object
    if obj is None:
        raise ValueError("No object selected — select a mesh before snapping.")

    # === Build modifier stack ===
    create_subdivision_modifier(obj)
    create_particle_system(obj)
    create_explode_modifier(obj)

    # === Guarantee modifier order: Subdivision → ParticleSystem → Explode ===
    move_modifier(obj, "Subdivision", 0)
    move_modifier(obj, "ParticleSystem", 1)
    move_modifier(obj, "Explode", 2)

    # === Add force fields ===
    add_wind_force(obj)
    add_turbulence_effector(obj)

    obj.select_set(True)
    bpy.context.scene.tool_settings.use_transform_data_origin = True

    # TODO: this rotation (180° around X, constrained to Z) was tuned for a
    #       specific test scene to make dust fly upward. It may look wrong on
    #       objects with non-standard orientations. A better approach would be
    #       to skip the rotation entirely and rely purely on the wind/turbulence
    #       direction for visual directionality.
    bpy.ops.transform.rotate(
        value=math.pi,
        orient_axis='X',
        orient_type='GLOBAL',
        constraint_axis=(False, False, True),
    )