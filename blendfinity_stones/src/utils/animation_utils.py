"""
animation_utils — Time Stone functionality.

Reverses an object's existing animation and appends it directly after the
original, creating a seamless forward-then-backward loop.
"""

import bpy
from typing import Optional, Tuple


def get_frame_range(obj: bpy.types.Object, frame_range: Optional[Tuple[int, int]] = None) -> Tuple[int, int]:
    """
    Return the (start, end) frame range for the given object.
    Uses the provided range if given, otherwise auto-detects from keyframes.
    """
    action = obj.animation_data.action
    keyframes = [kp.co.x for fc in action.fcurves for kp in fc.keyframe_points]

    if not keyframes:
        raise ValueError(f"No keyframes found for object '{obj.name}'.")

    if frame_range is not None:
        return frame_range

    return int(min(keyframes)), int(max(keyframes))


def collect_keyframes(obj: bpy.types.Object, start: int, end: int) -> dict:
    """
    Collect keyframe data (frame, value, interpolation) from the object within [start, end].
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
    Mirror each keyframe in time and insert it after the original animation ends.
    """
    insert_start = end + 1

    for fcurve, keyframes in keyframe_data.items():
        for frame, value, interpolation in keyframes:
            mirrored_frame = insert_start + (end - frame)
            new_kf = fcurve.keyframe_points.insert(mirrored_frame, value)
            new_kf.interpolation = interpolation
        fcurve.update()


def reverse_and_append_animation(
    obj: Optional[bpy.types.Object] = None,
    frame_range: Optional[Tuple[int, int]] = None,
) -> None:
    """
    Reverse the animation of *obj* and append it after the original.

    :param obj: Target object. Defaults to the active selection.
    :param frame_range: Optional (start, end) override; auto-detected otherwise.
    """
    obj = obj or bpy.context.active_object

    if obj is None:
        raise ValueError("No object selected or provided.")

    if not obj.animation_data or not obj.animation_data.action:
        raise ValueError(f"Object '{obj.name}' has no animation data.")

    start_frame, end_frame = get_frame_range(obj, frame_range)
    keyframes = collect_keyframes(obj, start_frame, end_frame)
    append_reversed_keyframes(obj, keyframes, start_frame, end_frame)

    print(f"[✓] Time Stone: animation reversed and appended for '{obj.name}' (frames {start_frame}–{end_frame}).")