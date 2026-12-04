# Sketch-Style Character Animation Workflow

Reproducible pipeline for creating hand-drawn sketch animations with visible construction lines, similar to the Anomalyco promotional video (character "Doug" auditioning for tech roles).

## Style Characteristics
- Pencil/ink sketch look with blue construction guidelines
- Anthropomorphic boxy character with expressive faces and simple limbs
- Frame-by-frame or keyframed animation with lip-sync potential
- Clean white/off-white background

## Recommended Tool: Blender Grease Pencil
Blender is free, open-source, and excellent for this exact style using Grease Pencil (2D drawing in 3D space).

### Setup on Another Machine
1. Install Blender (latest stable, https://www.blender.org/download/)
2. Clone this repo:
   ```bash
   git clone https://github.com/DiegoLopezInc/sketch-style-animation-workflow.git
   cd sketch-style-animation-workflow
   ```
3. Open Blender and run the provided Python script or follow the step-by-step in `blender/SETUP.md`

## Workflow Steps
1. **Character Design**: Sketch base shapes with construction lines (blue grease pencil layer).
2. **Rigging / Keyframing**: Animate body, arms, expressions using Grease Pencil layers and frames.
3. **Voiceover**: Record audio separately (e.g. with Audacity or AI voice).
4. **Lip Sync & Timing**: Match mouth shapes to audio in the Timeline.
5. **Render**: Output image sequence or video with transparent or solid background.
6. **Compositing**: Add subtitles in Blender VSE or external tool (DaVinci Resolve, CapCut).

## Files in This Repo
- `blender/create_basic_character.py` — bpy script to generate a starting boxy character with construction lines
- `blender/SETUP.md` — Detailed Blender setup and animation tips
- `examples/` — Placeholder for reference frames or scripts

This is a starting point. Extend with your own character designs, audio, and timing to match specific scripts like the original Anomalyco video.

## License
MIT
