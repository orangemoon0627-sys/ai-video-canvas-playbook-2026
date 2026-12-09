# Indie Game Trailer AI Video Node Pipeline (2026 Field Guide)

> Practical node-canvas architecture for solo indie developers and small studios producing 15s–30s vertical/widescreen game teasers without burning 3x–5x 720p reroll budgets.

Back to Playbook: [README](../README.md) · [Live Web Edition](https://orangemoon0627-sys.github.io/ai-video-canvas-playbook-2026/)

## Why Indie Game Trailers Fail on Blank Prompt Boxes

Game trailers combine three failure modes that cause heavy retry waste in text-only prompt boxes:
1. **Inconsistent world palette & lighting** between establishing environment shots and boss/hero close-ups.
2. **Broken character armor/weapon silhouettes** when switching camera angles.
3. **Expensive hook iteration**: testing 3 opening teasers directly at 720p (`~$0.178/s`) burns 3x the budget before pacing is even validated.

## Recommended 4-Node Canvas Pipeline

1. **Spatial Blocking Node (`$0.00`)**: Lock 16:9 camera trajectory and scale proportions in matte-white 3D previs before invoking paid video models ([3D White-Model Previs Spec](https://pandadraw.net/docs/3d-white-model-previs)). Community practitioners also recommend locking true object/environment scale in the white-model frame first and branching cuts from that shared spatial anchor.
2. **Style & Asset Lock Node (`$0.16–$0.43`)**: Feed in-engine screenshots or concept art into Seedream 4.5 / 5.0 Pro to lock protagonist armor, lighting ratio, and HUD-free composition.
3. **A/B Hook Branching at 480p (`~$0.49` per 15s cut)**: Fork 3 opening 3-second hooks off the same mid-body and end-card node using Seedance 2.0 Mini (`$0.021/s`), reshooting only weak shots ([Infinite Node Canvas Docs](https://pandadraw.net/docs/canvas)).
4. **720p Flagship Upgrade + `$0` FFmpeg Finishing**: Upgrade only the winning branch to Seedance 2.5 720p (`$2.85` for 15s / `$5.82` for 30s) and add synced title beats and sound effects via server FFmpeg.

## Budget Estimator & Live Reference

- Interactive per-usable-second cost calculator (no signup): https://pandadraw.net/tools/cost-calculator
- Node Canvas technical reference: https://pandadraw.net/docs/canvas
- Rendered 16:9 showcase clips: https://pandadraw.net/modes
