#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Миграция технологий из T → skynet/реальные_данные/технологии/<технология>.md (§12.2, Этап 3)."""

import json, re
from pathlib import Path

SKYNET = Path("/home/z/my-project/repos/skynet")
OUT_DIR = SKYNET / "реальные_данные" / "технологии"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def slugify(s: str) -> str:
    s = re.sub(r'[/\\:*?"<>|\s]+', '_', s.lower())
    s = re.sub(r'[^\wа-яё_-]', '', s, flags=re.UNICODE)
    return s[:80]


def build_markdown(t: dict) -> str:
    tid = t.get('id', 'unknown')
    name = t.get('name', tid)
    category = t.get('category', 'прочее')
    developer = t.get('developer', '')
    year = t.get('year', '')
    
    specs = t.get('specifications', {})
    if not isinstance(specs, dict):
        specs = {}
    
    sources = t.get('sources', [])
    if not isinstance(sources, list):
        sources = []
    
    used_in = t.get('used_in_models', [])
    if not isinstance(used_in, list):
        used_in = []
    
    slug = slugify(tid)
    
    md = f"""---
id: {slug}
тип: технология
категория: {category}
область_применения: []
версия: реальная
статус: извлечено
мигрировано_из: T/registries/technologies.json#{tid}
основные:
  разработчик: "{developer}"
  год: {year}
  мощность_W: {t.get('power_W', '')}
  срок_службы_лет: {t.get('lifetime_years', '')}
наследуемые: {{}}
дополнительные:
  confidence_score: {t.get('confidence_score', '')}
  usage_status: "{t.get('usage_status', '')}"
  used_in_count: {t.get('used_in_count', 0)}
  verified: {t.get('verified', False)}
дата_создания: 2026-10-28
дата_обновления: 2026-10-28
---

# {name}

## Описание
Технология `{tid}`, категория «{category}». Разработчик: {developer} ({year}).

## Входные ресурсы
[заполняется после веб-верификации]

## Операции
[заполняется после веб-верификации]

## Параметры режима
| Параметр | Значение | Единица |
|---|---|---|
| Мощность | {t.get('power_W', '?')} | Вт |
| Срок службы | {t.get('lifetime_years', '?')} | лет |
| Нейроны | {t.get('neurons', '?')} | — |
| Синапсы | {t.get('synapses', '?')} | — |
"""
    
    if specs:
        md += "\n## Спецификации\n| Параметр | Значение |\n|---|---|\n"
        for k, v in specs.items():
            md += f"| {k} | {v} |\n"
    
    md += f"""
## Выходной результат
[заполняется после веб-верификации]

## Оборудование
[заполняется после связывания с изделиями]

## Ограничения и допуски
[заполняется после веб-верификации]

## Альтернативные технологии
[заполняется после анализа]

## Источники
"""
    if sources:
        for i, s in enumerate(sources[:10], 1):
            if isinstance(s, dict):
                md += f"[{i}] {s.get('title', s.get('name', '?'))}. URL: {s.get('url', '?')}\n"
            else:
                md += f"[{i}] {s}\n"
    else:
        md += f"[1] T/registries/technologies.json#{tid} (внутренний архив)\n"
    
    return md


def main():
    with open('/tmp/technologies_merged.json') as f:
        techs = json.load(f)
    
    print(f"Миграция {len(techs)} технологий → реальные_данные/технологии/")
    created = 0
    for t in techs:
        tid = t.get('id', '')
        if not tid:
            continue
        slug = slugify(tid)
        out_file = OUT_DIR / f"{slug}.md"
        if out_file.exists():
            continue
        content = build_markdown(t)
        out_file.write_text(content, encoding='utf-8')
        created += 1
    
    print(f"  Создано: {created}")
    
    lines = ["# Сводный список реальных технологий\n", f"**Всего:** {len(techs)}\n", ""]
    lines.append("| # | ID | Имя | Категория | Разработчик | Мощность (Вт) |")
    lines.append("|---|---|---|---|---|---|")
    for i, t in enumerate(techs, 1):
        tid = t.get('id', '?')
        name = t.get('name', '?')[:40]
        cat = t.get('category', '?')
        dev = t.get('developer', '?')[:25]
        pw = t.get('power_W', '?')
        slug = slugify(tid)
        lines.append(f"| {i} | [{tid}]({slug}.md) | {name} | {cat} | {dev} | {pw} |")
    (OUT_DIR / "_список_технологий.md").write_text("\n".join(lines), encoding='utf-8')
    print(f"  Создано: _список_технологий.md")


if __name__ == "__main__":
    main()
