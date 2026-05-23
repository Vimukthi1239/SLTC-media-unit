"""Storage module — saves scores to scores.json in the same folder.

Data structure:
{
  "scores": {
    "<candidate_id>": {
      "<round_num>": [
        {"panellist": "John Doe", "marks": {"key1": 20, "key2": 15, ...}, "total": 78},
        ...
      ]
    }
  }
}
"""

import json
import os
from pathlib import Path
from datetime import datetime

DATA_FILE = Path(__file__).parent / "scores.json"


def _load():
    if not DATA_FILE.exists():
        return {"scores": {}}
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        return {"scores": {}}


def _save(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def add_score(candidate_id, round_num, panellist, marks, total):
    """Add a panellist's scores for a candidate in a round."""
    data = _load()
    cid = str(candidate_id)
    rnd = str(round_num)

    if cid not in data["scores"]:
        data["scores"][cid] = {}
    if rnd not in data["scores"][cid]:
        data["scores"][cid][rnd] = []

    now = datetime.now().isoformat(timespec="seconds")

    # Check if this panellist already scored this candidate in this round.
    # If yes, replace; if no, append.
    existing = data["scores"][cid][rnd]
    found = False
    for entry in existing:
        if entry["panellist"].strip().lower() == panellist.strip().lower():
            entry["marks"] = marks
            entry["total"] = total
            entry["updated_at"] = now
            found = True
            break
    if not found:
        existing.append({
            "panellist": panellist,
            "marks": marks,
            "total": total,
            "updated_at": now,
        })

    _save(data)


def get_panellist_scores(candidate_id, round_num):
    """Return list of {panellist, marks, total, updated_at} for a candidate in a round."""
    data = _load()
    scores = data["scores"].get(str(candidate_id), {}).get(str(round_num), [])
    for entry in scores:
        if "updated_at" not in entry:
            entry["updated_at"] = ""
    return scores


def delete_panellist_score(candidate_id, round_num, panellist_name):
    """Remove a specific panellist's score."""
    data = _load()
    cid = str(candidate_id)
    rnd = str(round_num)
    if cid in data["scores"] and rnd in data["scores"][cid]:
        data["scores"][cid][rnd] = [
            e for e in data["scores"][cid][rnd]
            if e["panellist"].strip().lower() != panellist_name.strip().lower()
        ]
        _save(data)


def get_round_average(candidate_id, round_num):
    """Average score for a round (across all panellists who scored)."""
    scores = get_panellist_scores(candidate_id, round_num)
    if not scores:
        return None
    return sum(s["total"] for s in scores) / len(scores)


def get_final_score(candidate_id, round_weights):
    """Compute weighted final score. Returns dict with breakdown."""
    breakdown = {}
    final = 0.0
    any_scored = False
    for rnd, weight in round_weights.items():
        avg = get_round_average(candidate_id, rnd)
        if avg is None:
            breakdown[rnd] = {"avg": None, "weighted": 0.0, "weight": weight}
        else:
            weighted = avg * weight
            breakdown[rnd] = {"avg": avg, "weighted": weighted, "weight": weight}
            final += weighted
            any_scored = True
    return {
        "breakdown": breakdown,
        "final": final if any_scored else None,
    }
