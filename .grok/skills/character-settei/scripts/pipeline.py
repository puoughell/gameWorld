#!/usr/bin/env python3
"""Create, read, and advance a character settei pipeline.

State file: assets/characters/settei/<id>/pipeline.json
Confirmed art: assets/characters/settei/<id>/<stage-stem>.<ext>
Body templates: assets/characters/template/body/
"""

from __future__ import annotations

import argparse
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

from common import (
    BODY_TEMPLATE_NAMES,
    SET_KEYS,
    STAGES,
    STAGE_STEM,
    assign,
    body_candidates_dir,
    body_dir,
    empty_state,
    load_state,
    repo_root,
    settei_dir,
    state_path,
    valid_id,
    write_state,
)


def now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def require_id(character_id: str) -> str:
    if not valid_id(character_id):
        raise SystemExit(f"文件夹名不合法：{character_id}")
    return character_id


def touch(state: dict) -> None:
    state["updated"] = now()


def require_file(path: Path) -> Path:
    path = path.expanduser().resolve()
    if not path.is_file():
        raise SystemExit(f"找不到文件：{path}")
    return path


def suffix_of(path: Path) -> str:
    return path.suffix.lower() if path.suffix else ".png"


def copy_file(src: Path, dest: Path) -> Path:
    dest.parent.mkdir(parents=True, exist_ok=True)
    if src.resolve() != dest.resolve():
        shutil.copy2(src, dest)
    return dest


def relative(path: Path) -> str:
    root = repo_root()
    try:
        return path.resolve().relative_to(root).as_posix()
    except ValueError:
        return str(path.resolve())


def previous_confirmed(state: dict, stage: str) -> None:
    index = STAGES.index(stage)
    for earlier in STAGES[:index]:
        status = state["stages"][earlier]["status"]
        if status != "confirmed":
            raise SystemExit(f"先完成 {earlier}（现在是 {status}），再处理 {stage}")


def next_open(state: dict) -> str:
    for stage in STAGES:
        if state["stages"][stage]["status"] != "confirmed":
            return stage
    return "done"


def mark_later_stale(state: dict, stage: str) -> None:
    index = STAGES.index(stage)
    for later in STAGES[index + 1 :]:
        slot = state["stages"][later]
        if slot["status"] != "pending" or slot["file"] or slot["candidates"]:
            slot["status"] = "stale"


def replace_same_stem(folder: Path, stem: str, dest: Path) -> None:
    if not folder.is_dir():
        return
    for old in folder.glob(f"{stem}.*"):
        if old.is_file() and old.resolve() != dest.resolve():
            old.unlink()


def require_source(state: dict) -> None:
    portrait = state["source"]["portrait"]
    if not portrait:
        raise SystemExit("先写入 source.portrait（素材页肖像的本地路径）")
    path = Path(portrait)
    if not path.is_file():
        rooted = repo_root() / portrait
        if not rooted.is_file():
            raise SystemExit(f"source.portrait 不存在：{portrait}")
    link = state["links"]["portrait"]
    if not link:
        raise SystemExit("先写入 links.portrait（素材页上那张图的稳定引用，不要写会过期的下载地址）")


def require_body(state: dict) -> None:
    template = state["body"]["template"]
    if not template:
        raise SystemExit("先写入 body.template（已确认的身材模版路径）")
    path = Path(template)
    if not path.is_file() and not (repo_root() / template).is_file():
        raise SystemExit(f"body.template 不存在：{template}")


def next_candidate_path(folder: Path, stem: str, ext: str) -> Path:
    folder.mkdir(parents=True, exist_ok=True)
    number = 1
    while True:
        candidate = folder / f"{stem}-{number:02d}{ext}"
        if not candidate.exists():
            return candidate
        number += 1


def cmd_init(args: argparse.Namespace) -> int:
    character_id = require_id(args.id)
    path = state_path(character_id)
    if path.exists() and not args.force:
        raise SystemExit(f"进度已存在：{path}。要重开先让用户确认，再加 --force")
    state = empty_state(character_id)
    if args.name:
        state["name"] = args.name
    touch(state)
    write_state(state)
    print(path)
    return 0


def cmd_keys(_args: argparse.Namespace) -> int:
    for key in SET_KEYS:
        print(key)
    return 0


def format_state(state: dict) -> str:
    lines = [
        f"id: {state['id']}",
        f"name: {state['name'] or '（空）'}",
        f"current: {state['current']}",
        f"updated: {state['updated']}",
        "stages:",
    ]
    for stage in STAGES:
        slot = state["stages"][stage]
        file_text = slot["file"] or "-"
        count = len(slot["candidates"])
        lines.append(f"  {stage}\t{slot['status']}\t{file_text}\tcandidates:{count}")
    lines.append("appearance:")
    for key, value in state["appearance"].items():
        lines.append(f"  {key}: {value or '（空，未记载）'}")
    lines.append(f"costume.notes: {state['costume']['notes'] or '（空）'}")
    lines.append(f"body.request: {state['body']['request'] or '（空）'}")
    lines.append(f"body.template: {state['body']['template'] or '（空）'}")
    lines.append("links:")
    for key, value in state["links"].items():
        lines.append(f"  {key}: {value or '（空）'}")
    lines.append(f"source.portrait: {state['source']['portrait'] or '（空）'}")
    lines.append(f"path: {state_path(state['id'])}")
    return "\n".join(lines)


def cmd_show(args: argparse.Namespace) -> int:
    state = load_state(require_id(args.id))
    print(format_state(state))
    return 0


def cmd_list(_args: argparse.Namespace) -> int:
    root = repo_root() / "assets" / "characters" / "settei"
    found = False
    if root.is_dir():
        for path in sorted(root.glob("*/pipeline.json")):
            state = load_state(path.parent.name)
            print(f"{state['id']}\t{state['current']}\t{path}")
            found = True
    if not found:
        print("（没有进行中的设定图）")
    return 0


def cmd_set(args: argparse.Namespace) -> int:
    state = load_state(require_id(args.id))
    value = " ".join(args.value).strip()
    assign(state, args.key, value)
    if args.key == "body.template":
        require_body(state)
        path = Path(value)
        if not path.is_file():
            path = repo_root() / value
        assign(state, args.key, relative(path))
    if args.key == "source.portrait":
        path = require_file(Path(value))
        assign(state, args.key, relative(path))
    touch(state)
    write_state(state)
    print(format_state(state))
    return 0


def stage_arg(name: str) -> str:
    if name not in STAGES:
        raise SystemExit(f"未知阶段：{name}。可用：{', '.join(STAGES)}")
    return name


def cmd_keep(args: argparse.Namespace) -> int:
    character_id = require_id(args.id)
    stage = stage_arg(args.stage)
    state = load_state(character_id)
    previous_confirmed(state, stage)
    src = require_file(Path(args.src))
    folder = settei_dir(character_id) / "candidates" / stage
    dest = next_candidate_path(folder, stage, suffix_of(src))
    copy_file(src, dest)
    stored = relative(dest)
    state["stages"][stage]["candidates"].append(stored)
    if state["stages"][stage]["status"] == "pending":
        state["stages"][stage]["status"] = "candidates"
    state["current"] = stage
    touch(state)
    write_state(state)
    print(stored)
    return 0


def cmd_save(args: argparse.Namespace) -> int:
    character_id = require_id(args.id)
    stage = stage_arg(args.stage)
    state = load_state(character_id)
    slot = state["stages"][stage]
    if slot["status"] == "confirmed" and not args.replace:
        raise SystemExit(f"{stage} 已确认：{slot['file']}。重选要加 --replace，并先得到用户同意")
    previous_confirmed(state, stage)
    require_source(state)
    if stage != "portrait_3view":
        require_body(state)
    src = require_file(Path(args.src))
    folder = settei_dir(character_id)
    dest = folder / f"{STAGE_STEM[stage]}{suffix_of(src)}"
    replace_same_stem(folder, STAGE_STEM[stage], dest)
    copy_file(src, dest)
    slot["file"] = relative(dest)
    slot["status"] = "confirmed"
    if args.replace:
        mark_later_stale(state, stage)
    state["current"] = next_open(state)
    touch(state)
    write_state(state)
    print(format_state(state))
    return 0


def valid_template_name(name: str) -> bool:
    if not name or name.startswith(".") or name.startswith("_"):
        return False
    return "/" not in name and "\\" not in name and "." not in name


def cmd_keep_template(args: argparse.Namespace) -> int:
    if not valid_template_name(args.name):
        raise SystemExit(f"模版名不合法：{args.name}")
    src = require_file(Path(args.src))
    dest = next_candidate_path(body_candidates_dir(), args.name, suffix_of(src))
    copy_file(src, dest)
    print(relative(dest))
    return 0


def cmd_save_template(args: argparse.Namespace) -> int:
    if not valid_template_name(args.name):
        raise SystemExit(f"模版名不合法：{args.name}")
    src = require_file(Path(args.src))
    folder = body_dir()
    dest = folder / f"{args.name}{suffix_of(src)}"
    existing = []
    if folder.is_dir():
        existing = [path for path in folder.glob(f"{args.name}.*") if path.is_file()]
    if existing and not args.replace:
        raise SystemExit(f"模版已存在：{existing[0]}。重选要加 --replace")
    replace_same_stem(folder, args.name, dest)
    copy_file(src, dest)
    print(relative(dest))
    return 0


def cmd_list_templates(args: argparse.Namespace) -> int:
    folder = body_dir()
    accepted = []
    if folder.is_dir():
        accepted = sorted(
            path for path in folder.iterdir() if path.is_file() and not path.name.startswith(".")
        )
    if not accepted:
        print("accepted: 0")
    else:
        print(f"accepted: {len(accepted)}")
        for path in accepted:
            print(f"accepted\t{path.stem}\t{path}")
    if args.all:
        candidates = body_candidates_dir()
        if candidates.is_dir():
            for path in sorted(candidates.iterdir()):
                if path.is_file():
                    print(f"candidate\t{path.name}\t{path}")
    missing = [name for name in BODY_TEMPLATE_NAMES if not any(path.stem == name for path in accepted)]
    if missing:
        print("missing: " + ", ".join(missing))
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="角色设定图进度")
    sub = parser.add_subparsers(dest="command", required=True)

    init = sub.add_parser("init", help="新建 pipeline.json")
    init.add_argument("--id", required=True)
    init.add_argument("--name", default="")
    init.add_argument("--force", action="store_true")
    init.set_defaults(func=cmd_init)

    keys = sub.add_parser("keys", help="列出可写字段")
    keys.set_defaults(func=cmd_keys)

    show = sub.add_parser("show", help="打印一份进度")
    show.add_argument("--id", required=True)
    show.set_defaults(func=cmd_show)

    listing = sub.add_parser("list", help="列出已有进度")
    listing.set_defaults(func=cmd_list)

    set_cmd = sub.add_parser("set", help="写入一个字段")
    set_cmd.add_argument("--id", required=True)
    set_cmd.add_argument("key")
    set_cmd.add_argument("value", nargs="+")
    set_cmd.set_defaults(func=cmd_set)

    keep = sub.add_parser("keep", help="把候选图收进角色目录")
    keep.add_argument("--id", required=True)
    keep.add_argument("--stage", required=True)
    keep.add_argument("--src", required=True)
    keep.set_defaults(func=cmd_keep)

    save = sub.add_parser("save", help="把用户选定的图存成该阶段的正式文件")
    save.add_argument("--id", required=True)
    save.add_argument("--stage", required=True)
    save.add_argument("--src", required=True)
    save.add_argument("--replace", action="store_true")
    save.set_defaults(func=cmd_save)

    keep_template = sub.add_parser("keep-template", help="暂存一张身材模版候选")
    keep_template.add_argument("--name", required=True)
    keep_template.add_argument("--src", required=True)
    keep_template.set_defaults(func=cmd_keep_template)

    save_template = sub.add_parser("save-template", help="确认并保存一张身材模版")
    save_template.add_argument("--name", required=True)
    save_template.add_argument("--src", required=True)
    save_template.add_argument("--replace", action="store_true")
    save_template.set_defaults(func=cmd_save_template)

    list_templates = sub.add_parser("list-templates", help="列出身材模版")
    list_templates.add_argument("--all", action="store_true")
    list_templates.set_defaults(func=cmd_list_templates)
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except BrokenPipeError:
        sys.exit(0)
