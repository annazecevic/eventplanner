"""
output.py - Generisanje izlaznih fajlova sa stanjem simulacije
"""

import json
import os
from datetime import datetime


def save_text_report(history: list, filepath: str = "output/simulation_report.txt"):
    """Generiše tekstualni izveštaj sa stanjem po iteracijama."""
    os.makedirs(os.path.dirname(filepath), exist_ok=True)

    with open(filepath, "w", encoding="utf-8") as f:
        f.write("=" * 60 + "\n")
        f.write("   VIRTUAL EVENT PLANNER - IZVEŠTAJ SIMULACIJE\n")
        f.write(f"   Generisano: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("=" * 60 + "\n\n")

        for state in history:
            iteration = state["iteration"]

            activity_parts = []
            for name, data in state["activities"].items():
                activity_parts.append(f"{name}: {data['guest_count']} guests")
            f.write(f"Iteration {iteration}: " + " | ".join(activity_parts) + "\n")

            f.write(f"  Prostorije:\n")
            for room_name, room_data in state["rooms"].items():
                bar = _make_bar(room_data["occupancy_percent"])
                f.write(
                    f"    {room_name} [{room_data['activity'] or 'prazna'}]: "
                    f"{room_data['occupancy']}/{room_data['capacity']} "
                    f"({room_data['occupancy_percent']}%) {bar}\n"
                )

            unassigned = state["unassigned_guests"]
            if unassigned:
                f.write(f"  Nedodeljeni gosti: {unassigned}\n")

            f.write("\n")

        f.write("=" * 60 + "\n")
        f.write("STATISTIKE\n")
        f.write("=" * 60 + "\n")
        _write_statistics(f, history)

    print(f"Tekstualni izveštaj sačuvan: {filepath}")


def save_json_report(history: list, filepath: str = "output/simulation_data.json"):
    """Generiše JSON fajl sa kompletnim stanjem po iteracijama."""
    os.makedirs(os.path.dirname(filepath), exist_ok=True)

    output = {
        "metadata": {
            "generated_at": datetime.now().isoformat(),
            "total_iterations": len(history)
        },
        "iterations": history
    }

    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(output, f, indent=2, ensure_ascii=False)

    print(f"JSON podaci sačuvani: {filepath}")


def save_csv_report(history: list, filepath: str = "output/simulation_stats.csv"):
    """Generiše CSV fajl za analizu."""
    os.makedirs(os.path.dirname(filepath), exist_ok=True)

    if not history:
        return

    activity_names = list(history[0]["activities"].keys())
    room_names = list(history[0]["rooms"].keys())

    headers = ["iteration"] + activity_names + [f"{r}_occupancy%" for r in room_names] + ["unassigned_guests"]

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(",".join(headers) + "\n")

        for state in history:
            row = [str(state["iteration"])]
            for name in activity_names:
                row.append(str(state["activities"][name]["guest_count"]))
            for name in room_names:
                row.append(str(state["rooms"][name]["occupancy_percent"]))
            row.append(str(len(state["unassigned_guests"])))
            f.write(",".join(row) + "\n")

    print(f"CSV podaci sačuvani: {filepath}")


def _make_bar(percent: float, width: int = 20) -> str:
    """Kreira ASCII progress bar."""
    filled = int(width * percent / 100)
    return "[" + "█" * filled + "░" * (width - filled) + "]"


def _write_statistics(f, history: list):
    """Upisuje statistike po aktivnostima."""
    if not history:
        return

    activity_names = list(history[0]["activities"].keys())

    for name in activity_names:
        counts = [s["activities"][name]["guest_count"] for s in history]
        avg = sum(counts) / len(counts)
        max_c = max(counts)
        min_c = min(counts)
        f.write(f"\n  {name}:\n")
        f.write(f"    Prosek gostiju po iteraciji: {avg:.1f}\n")
        f.write(f"    Maksimum: {max_c} | Minimum: {min_c}\n")