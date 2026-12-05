#!/usr/bin/env python3
"""
Effective Cost Per Usable Second & Waste-Rate Benchmark Calculator (2026).

Compares blind prompt-box generation (where entire clips are retried at full 720p/1080p rates)
against a Previs + 480p Draft-First + Single-Shot Reshoot pipeline.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

DATA_PATH = Path(__file__).with_name("scenarios.json")


def compute_matrix(waste_multipliers: tuple[int, ...] = (1, 2, 3, 4, 5)) -> list[dict[str, object]]:
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    rows: list[dict[str, object]] = []
    for sc in data["scenarios"]:
        usable_sec = sc["duration_sec"] * sc["episodes"]
        final_usd = sc["final_usd"]
        ref_usd = sc["ref_images_usd"]
        audio_usd = sc["audio_usd"]
        video_only_usd = round(final_usd - ref_usd - audio_usd, 2)
        draft_add_usd = round(usable_sec * (0.15 / data["fx_cny_per_usd"]), 2)

        for mult in waste_multipliers:
            raw_generated_sec = usable_sec * mult
            blind_total_usd = round(raw_generated_sec * sc["prompt_box_per_sec_usd"] + ref_usd * mult + audio_usd, 2)
            blind_per_usable_sec = round(blind_total_usd / usable_sec, 3)

            single_shot_redo_usd = round(video_only_usd * (0.08 * (mult - 1)), 2) if mult > 1 else 0.0
            previs_total_usd = round(final_usd + draft_add_usd + single_shot_redo_usd, 2)
            previs_per_usable_sec = round(previs_total_usd / usable_sec, 3)

            rows.append(
                {
                    "scenario": sc["id"],
                    "usable_sec": usable_sec,
                    "waste_multiplier": f"{mult}x",
                    "prompt_box_total_usd": blind_total_usd,
                    "prompt_box_per_usable_sec": blind_per_usable_sec,
                    "previs_draft_first_total_usd": previs_total_usd,
                    "previs_draft_first_per_usable_sec": previs_per_usable_sec,
                    "savings_pct": round((1 - previs_total_usd / blind_total_usd) * 100, 1),
                }
            )
    return rows


def main() -> None:
    parser = argparse.ArgumentParser(description="Compute Cost Per Usable Second across waste-rate multipliers.")
    parser.add_argument("--json", action="store_true", help="Output JSON instead of Markdown table.")
    args = parser.parse_args()

    rows = compute_matrix()
    if args.json:
        print(json.dumps(rows, indent=2))
        return

    print("| Scenario | Usable Sec | Retry Multiplier | Prompt-Box Total | Prompt-Box /s | Previs + 480p Draft Total | Previs + Draft /s | Savings |")
    print("| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |")
    for r in rows:
        print(
            f"| {r['scenario']} | {r['usable_sec']}s | {r['waste_multiplier']} | "
            f"${r['prompt_box_total_usd']:.2f} | ${r['prompt_box_per_usable_sec']:.2f}/s | "
            f"${r['previs_draft_first_total_usd']:.2f} | ${r['previs_draft_first_per_usable_sec']:.2f}/s | "
            f"{r['savings_pct']}% |"
        )


if __name__ == "__main__":
    main()
