"""
curve_utils — Power Stone functionality.

Appends a Bezier lightning-bolt curve from an external .blend file and
stretches it to connect two selected objects.
"""

import os
import bpy


def connect_objects_with_curve(obj1, obj2, blend_file_path):
    inner_path = "Object"
    curve_name = "BezierCurve"
    
    try:
        bpy.ops.wm.append(
            filepath=os.path.join(blend_file_path, inner_path, curve_name),
            directory=os.path.join(blend_file_path, inner_path),
            filename=curve_name
        )
    except RuntimeError:
        raise Exception(f"Could not append '{curve_name}' from {blend_file_path}")
    
    curve_obj = bpy.data.objects.get(curve_name)
    if not curve_obj:
        raise Exception("Appended curve not found in the scene")
    
    if not curve_obj.data:
        raise Exception("Appended object is not a curve")
    
    curve_data = curve_obj.data
    if len(curve_data.splines) == 0 or curve_data.splines[0].type != 'BEZIER':
        raise Exception("Appended curve has no Bezier splines")
    
    spline = curve_data.splines[0]
    bezier_points = spline.bezier_points
    if len(bezier_points) < 2:
        raise Exception("Appended curve needs at least two Bezier points")
    
    matrix = curve_obj.matrix_world.inverted()
    local_start = matrix @ obj1.location
    local_end = matrix @ obj2.location
    
    bezier_points[0].co = local_start
    bezier_points[-1].co = local_end
    
    curve_data.update()