bl_info = {
    "name": "Blendfinity Stones",
    "author": "Darshan",
    "version": (1, 0, 0),
    "blender": (4, 0, 0),
    "location": "View3D > Sidebar > Blendfinity Stones",
    "description": "Infinity Stone-powered Blender tools: animate, fracture, portal, snap and more.",
    "category": "Object",
}

from .src.main import register, unregister
