"""Shared paths and state shape for the character-settei pipeline.

The stage table, file names, and state keys live here. SKILL.md tells the
agent to ask the scripts, so this file stays the only copy.
"""

from __future__ import annotations

import json
from pathlib import Path

STAGES = (
    "portrait_3view",
    "fullbody",
    "fullbody_3view",
    "seiza_3view",
)

STAGE_STEM = {
    "portrait_3view": "portrait-3view",
    "fullbody": "fullbody",
    "fullbody_3view": "fullbody-3view",
    "seiza_3view": "seiza-3view",
}

EXAMPLES = {
    "portrait_3view": "assets/characters/template/example/profile_3views.jpg",
    "fullbody": "assets/characters/template/example/full_body.PNG",
    "fullbody_3view": "assets/characters/template/example/full_body_3views.jpg",
    "seiza_3view": "assets/characters/template/example/seiza_3views.jpg",
    "uniform": "assets/characters/template/school_uniform_standard.png",
}

BODY_TEMPLATE_NAMES = ("X", "A", "O", "H", "V")

SET_KEYS = (
    "name",
    "appearance.hair",
    "appearance.face",
    "appearance.eyes",
    "appearance.ears",
    "appearance.marks",
    "appearance.legs",
    "appearance.notes",
    "costume.notes",
    "body.request",
    "body.template",
    "links.materials",
    "links.portrait",
    "links.settei",
    "source.portrait",
)

APPEARANCE_KEYS = (
    "hair",
    "face",
    "eyes",
    "ears",
    "marks",
    "legs",
    "notes",
)


def repo_root() -> Path:
    here = Path(__file__).resolve()
    for parent in here.parents:
        if (parent / "AGENTS.md").is_file() and (parent / "assets" / "characters").is_dir():
            return parent
    raise SystemExit("找不到仓库根目录（需要 AGENTS.md 和 assets/characters）")


def settei_dir(character_id: str) -> Path:
    return repo_root() / "assets" / "characters" / "settei" / character_id


def state_path(character_id: str) -> Path:
    return settei_dir(character_id) / "pipeline.json"


def template_dir() -> Path:
    return repo_root() / "assets" / "characters" / "template"


def body_dir() -> Path:
    return template_dir() / "body"


def body_candidates_dir() -> Path:
    return body_dir() / "_candidates"


def example_path(name: str) -> Path:
    relative = EXAMPLES.get(name)
    if relative is None:
        known = ", ".join(EXAMPLES)
        raise SystemExit(f"未知示例：{name}。可用：{known}")
    return repo_root() / relative


def valid_id(character_id: str) -> bool:
    if not character_id or character_id in {".", ".."}:
        return False
    if character_id.startswith("."):
        return False
    return "/" not in character_id and "\\" not in character_id


def empty_state(character_id: str) -> dict:
    return {
        "id": character_id,
        "name": "",
        "current": STAGES[0],
        "stages": {
            stage: {"status": "pending", "file": "", "candidates": []}
            for stage in STAGES
        },
        "appearance": {key: "" for key in APPEARANCE_KEYS},
        "costume": {"notes": ""},
        "body": {"request": "", "template": ""},
        "links": {"materials": "", "portrait": "", "settei": ""},
        "source": {"portrait": ""},
        "updated": "",
    }


def load_state(character_id: str) -> dict:
    path = state_path(character_id)
    if not path.is_file():
        raise SystemExit(f"没有进度文件：{path}。先运行 pipeline.py init --id {character_id}")
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def write_state(state: dict) -> Path:
    path = state_path(state["id"])
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(".json.tmp")
    temporary.write_text(
        json.dumps(state, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    temporary.replace(path)
    return path


def assign(state: dict, key: str, value: str) -> None:
    if key not in SET_KEYS:
        raise SystemExit(f"不能写这个字段：{key}。运行 pipeline.py keys 查看")
    parent = state
    parts = key.split(".")
    for part in parts[:-1]:
        parent = parent[part]
    parent[parts[-1]] = value
