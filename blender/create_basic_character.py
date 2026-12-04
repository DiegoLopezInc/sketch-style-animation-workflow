import bpy
import math

# Clear existing objects
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)

# Create Grease Pencil object
bpy.ops.object.gpencil_add(type='EMPTY')
gp = bpy.context.active_object
gp.name = "SketchCharacter"

# Get or create layers
gp_data = gp.data

# Construction layer (blue)
const_layer = gp_data.layers.new("Construction", set_active=True)
const_layer.color = (0.2, 0.4, 0.8, 1.0)
const_layer.line_change = 0
const_layer.use_onion_skinning = False

# Outline layer
outline_layer = gp_data.layers.new("Outline", set_active=False)
outline_layer.color = (0.0, 0.0, 0.0, 1.0)

# Create a simple frame with boxy body construction lines
frame = const_layer.frames.new(0)

# Simple box body construction (example strokes)
# You would expand this with actual drawing or more points
print("Basic Grease Pencil character created.")
print("Add strokes manually or extend this script with bpy.ops.gpencil.stroke_draw or data API.")
print("Switch to Draw mode and start sketching the boxy character with construction guidelines.")
