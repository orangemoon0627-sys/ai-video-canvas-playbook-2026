# Character Consistency Sheets & Multi-Shot Continuity Guide (Film Students & Indie Teams)

> How to build reusable close-up face locks, A-pose three-view sheets, and 180-degree dialogue axis anchors so actors stay recognizable across multi-shot short films.

Back to Playbook: [README](../README.md) · [Live Web Edition](https://orangemoon0627-sys.github.io/ai-video-canvas-playbook-2026/)

## The Two-Sheet Rule for Consistent Casts

Relying on a single prompt description or one wide image fails as soon as you cut from a wide establishing shot to an over-the-shoulder close-up. Reliable multi-shot continuity separates character locking into two assets:

1. **High-Res Close-Up Bust Sheet**: Locks eye color, brow structure, jawline, hair parting, and skin/shader finish for tight dialogue reactions.
2. **Neutral-Background Three-View Turnaround (Front / Side / Back)**: Locks wardrobe collar, sleeve cuffs, belt hardware, and silhouette proportions for wide and tracking shots.

**Critical Mistake to Avoid**: Never feed the gray-background three-view sheet directly as the first frame of a video model. Always compose the locked character into the lit scene keyframe first (e.g., Seedream 4.5 / 5.0 Pro), then run Image-to-Video.

## Locking Spatial Continuity Across Cuts

- **180-Degree Dialogue Axis**: Assign protagonist screen-left and rival screen-right inside a `$0` 3D white-model previs stage before generating video so shot-reverse-shot cuts never flip eye-lines ([3D White-Model Previs Spec](https://pandadraw.net/docs/3d-white-model-previs)).
- **Shared Spatial Anchor**: Lock true subject scale relative to props and furniture in one master blocking pass, then derive individual shot frames from that consistent lighting geometry.
- **Persistent Story Bible**: Store both sheets plus the assigned voice profile so episodes 2–10 reuse base character sheets (cutting reference image spend by ~40% on subsequent episodes).

## Verifiable References

- Art Direction & Character Turnaround Bot Spec (Deer): https://pandadraw.net/crew/deer
- Multi-Episode Short Drama Continuity Guide: https://pandadraw.net/use-cases/ai-short-drama-series
- Interactive Episode Cost Calculator: https://pandadraw.net/tools/cost-calculator
