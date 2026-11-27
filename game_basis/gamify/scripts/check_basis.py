#!/usr/bin/env python3
"""
Детерминированная проверка целостности проектных документов game_basis
без траты токенов LLM:
- валидность JSON в config/
- битые относительные .md-ссылки в specs/, WORLD_BIBLE/, GDD.md
- неразрешённые [[wikilinks]] в WORLD_BIBLE/
- наличие базового setting.md и индексных файлов
"""

import json
import pathlib
import re
import sys


def check_project(root: pathlib.Path) -> int:
    errors: list[str] = []
    warnings: list[str] = []

    # 1. JSON configs
    config_dir = root / "config"
    if config_dir.exists():
        for jf in sorted(config_dir.rglob("*.json")):
            try:
                json.loads(jf.read_text(encoding="utf-8"))
            except Exception as exc:
                errors.append(f"Invalid JSON in {jf.relative_to(root)}: {exc}")

    # 2. Relative .md links in docs
    doc_roots = [root / "specs", root / "WORLD_BIBLE"]
    md_files: list[pathlib.Path] = []
    for d in doc_roots:
        if d.exists():
            md_files.extend(sorted(d.rglob("*.md")))
    gdd = root / "GDD.md"
    if gdd.exists():
        md_files.append(gdd)

    checked_links = 0
    for f in md_files:
        txt = f.read_text(encoding="utf-8")
        for m in re.finditer(r"\[[^\]]+\]\(([^)#]+\.md)(?:#[^)]+)?\)", txt):
            rel = m.group(1)
            if rel.startswith(("http://", "https://")):
                continue
            checked_links += 1
            target = (f.parent / rel).resolve()
            if not target.exists():
                errors.append(f"Broken link in {f.relative_to(root)} -> {rel}")

    # 3. Obsidian-style [[wikilinks]] inside WORLD_BIBLE/
    wb = root / "WORLD_BIBLE"
    checked_wiki = 0
    if wb.exists():
        if not (wb / "setting.md").exists():
            warnings.append("WORLD_BIBLE/ exists, but WORLD_BIBLE/setting.md is missing")
        stems = {p.stem.lower() for p in wb.rglob("*.md")}
        for f in sorted(wb.rglob("*.md")):
            txt = f.read_text(encoding="utf-8")
            # skip fenced code blocks
            cleaned = re.sub(r"```.*?```", "", txt, flags=re.S)
            for m in re.finditer(r"\[\[([^\]|#]+)(?:[|#][^\]]+)?\]\]", cleaned):
                target_name = m.group(1).strip()
                if not target_name or target_name == "...":
                    continue
                checked_wiki += 1
                if pathlib.Path(target_name).stem.lower() not in stems:
                    errors.append(
                        f"Unresolved [[{target_name}]] in {f.relative_to(root)}"
                    )

    print(
        f"Checked md_files={len(md_files)}, md_links={checked_links}, "
        f"wikilinks={checked_wiki}, warnings={len(warnings)}, errors={len(errors)}"
    )
    for w in warnings:
        print("WARN:", w)
    for e in errors:
        print("ERR:", e)
    return 1 if errors else 0


if __name__ == "__main__":
    project_root = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path.cwd()
    sys.exit(check_project(project_root.resolve()))
