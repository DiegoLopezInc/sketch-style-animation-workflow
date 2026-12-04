# Blender Grease Pencil Setup for Sketch Animation

## Quick Start
1. Open Blender → File → New → General (or 2D Animation template)
2. Switch to Grease Pencil mode or add a Grease Pencil object
3. Run `create_basic_character.py` in the Scripting tab (Text Editor → Open → Run Script)

## Tips for Matching the Style
- Use multiple layers: Construction (blue, thin), Outline (black), Fill (light gray), Details (eyes, mouth)
- Enable "Stroke Thickness" and draw with pressure if using tablet
- For construction lines: Draw crosshairs, boxes, and perspective guides first, then build the character on top
- Animate with keyframes on the Grease Pencil data
- Use the Timeline and Dope Sheet for timing
- For expressions: Duplicate frames or use shape keys / multiple GP layers for mouth shapes

## Rendering
- Set output to FFmpeg video or PNG sequence
- Transparent background: Film → Transparent
- Resolution: 720x1280 or 1080x1920 for vertical promo style

See the official Blender Grease Pencil docs for advanced techniques.
