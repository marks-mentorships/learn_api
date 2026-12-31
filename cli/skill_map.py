"""The skill map: what the learner has proved so far, from 0 to 5 per skill.

Every stage but the last is one skill. Its passed exercises give up to 4 points. The final exercises name the skills
they prove (`proves:` in curriculum.yaml), with no lesson next to them. A passed final gives 4, or 5 with a full stage.
"""

import os
from pathlib import Path

import yaml
from learn_engine.state import read_state


def progress(root: Path) -> dict:
    return read_state(Path(os.environ.get("STATE_DIR") or root) / "progress.txt", "")


def levels(root: Path, verified: set[str]) -> dict[str, int]:
    """Stage id -> level."""
    *stages, final = yaml.safe_load((root / "curriculum.yaml").read_text(encoding="utf-8"))["stages"]
    found = {}
    for stage in stages:
        exercises = [item["id"] for item in stage["items"] if item["type"] == "exercise"]
        level = 4 * len(verified.intersection(exercises)) // len(exercises)
        proofs = [item["id"] for item in final["items"] if stage["id"] in item.get("proves", [])]
        if proofs and verified.issuperset(proofs):
            level = 5 if level == 4 else 4
        found[stage["id"]] = level
    return found


def _stages(root: Path) -> list[dict]:
    return yaml.safe_load((root / "curriculum.yaml").read_text(encoding="utf-8"))["stages"]


def skill_name(stage: dict) -> str:
    return stage["title"].partition("— ")[2] or stage["title"]


def render(root: Path) -> str:
    state = progress(root)
    found = levels(root, set(state["verified"]))
    here = next((s["id"] for s in _stages(root) if any(i["id"] == state["current"] for i in s["items"])), "")
    percent = 100 * sum(found.values()) // (5 * len(found))
    lines = [f"Skill map: APIs{'overall':>32}  {'█' * (percent // 10):░<10}  {percent}%", "-" * 68]
    for stage in _stages(root)[:-1]:
        level = found[stage["id"]]
        mark = "  <- you are here" if stage["id"] == here else ""
        lines.append(f"{skill_name(stage):<28}{'█' * (2 * level):░<10}  {level}/5{mark}")
    lines += ["-" * 68, "A stage gives up to 4. The fifth point comes from the final, with no lesson next to it."]
    return "\n".join(lines)


def after_pass(root: Path, item_id: str) -> str | None:
    """One line when passing `item_id` raises a level, else None."""
    before = set(progress(root)["verified"])
    old, new = levels(root, before), levels(root, before | {item_id})
    raised = [f"{skill_name(s)} {old[s['id']]}/5 to {new[s['id']]}/5"
              for s in _stages(root)[:-1] if new[s["id"]] > old[s["id"]]]
    return "Skill map: " + ", ".join(raised) + ". See it all with: api-learn map" if raised else None
