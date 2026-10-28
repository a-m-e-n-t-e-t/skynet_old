#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Миграция материалов из T → skynet/реальные_данные/материалы/<материал>.md (§12.3, Этап 2)."""

import json, re
from pathlib import Path

SKYNET = Path("/home/z/my-project/repos/skynet")
OUT_DIR = SKYNET / "реальные_данные" / "материалы"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def slugify(s: str) -> str:
    s = re.sub(r'[/\\:*?"<>|\s]+', '_', s.lower())
    s = re.sub(r'[^\wа-яё_-]', '', s, flags=re.UNICODE)
    return s[:80]


def build_markdown(m: dict) -> str:
    mid = m.get('id', 'unknown')
    name = m.get('name', mid)
    klass = m.get('category', 'прочее')
    composition = m.get('composition', '') or m.get('chemical_composition', '')
    
    # Свойства
    density = m.get('density_kg_m3', '')
    vickers = m.get('vickers_gpa', '')
    melting = m.get('melting_point_c', '')
    tensile = m.get('tensile_strength_mpa', '')
    protection = m.get('protection_level', '')
    
    # Дополнительные свойства (из поля properties)
    props = m.get('properties', {})
    if not isinstance(props, dict):
        props = {}
    
    # Источники
    sources = m.get('sources', [])
    if not isinstance(sources, list):
        sources = []
    
    # Использование в моделях
    used_in = m.get('used_in_models', [])
    if not isinstance(used_in, list):
        used_in = []
    
    slug = slugify(mid if mid else name)
    
    md = f"""---
id: {slug}
тип: материал
класс: {klass}
химический_состав: "{composition}"
версия: реальная
статус: извлечено
статус_реальности: real
мигрировано_из: T/registries/materials.json#{mid}
основные:
  плотность_kg_m3: {density}
  твёрдость_vickers_gpa: {vickers}
  температура_плавления_c: {melting}
  прочность_МПа: {{min: null, max: null, nominal: {tensile}}}
  уровень_защиты: "{protection}"
наследуемые: {{}}
дополнительные:
  confidence_score: {m.get('confidence_score', '')}
  usage_status: "{m.get('usage_status', '')}"
  used_in_count: {m.get('used_in_count', 0)}
дата_создания: 2026-10-28
дата_обновления: 2026-10-28
---

# {name}

## Описание
Материал `{mid}`, класс «{klass}».

## Химический состав
{composition or '_не указан_'}

## Физические свойства
| Параметр | Значение | Единица |
|---|---|---|
| Плотность | {density} | кг/м³ |
| Твёрдость (Vickers) | {vickers} | ГПа |
| Температура плавления | {melting} | °C |

## Механические свойства
| Параметр | Значение | Единица |
|---|---|---|
| Прочность на разрыв | {tensile} | МПа |
| Уровень защиты | {protection} | — |

## Дополнительные свойства
"""
    
    if props:
        md += "| Параметр | Значение |\n|---|---|\n"
        for k, v in props.items():
            md += f"| {k} | {v} |\n"
    else:
        md += "_дополнительные свойства не указаны_\n"
    
    md += f"""
## Технологии получения
[заполняется на Этапе 3 — связывание с технологиями]

## Применение в изделиях
"""
    
    if used_in:
        md += "| Модель | Количество использований |\n|---|---|\n"
        for u in used_in[:10]:
            if isinstance(u, dict):
                md += f"| {u.get('model_id', '?')} | {u.get('count', '?')} |\n"
            else:
                md += f"| {u} | — |\n"
    else:
        md += "_информация будет добавлена после Этапа 4_\n"
    
    md += "\n## Аналоги и заменители\n[заполняется после веб-верификации]\n\n"
    
    md += "## Источники\n"
    if sources:
        for i, s in enumerate(sources[:10], 1):
            if isinstance(s, dict):
                md += f"[{i}] {s.get('title', s.get('name', '?'))}. URL: {s.get('url', '?')}\n"
            else:
                md += f"[{i}] {s}\n"
    else:
        md += f"[1] T/registries/materials.json#{mid} (внутренний архив)\n"
    
    return md


def main():
    with open('/tmp/materials_merged.json') as f:
        materials = json.load(f)
    
    print(f"Миграция {len(materials)} материалов → реальные_данные/материалы/")
    created = 0
    for m in materials:
        mid = m.get('id', '')
        if not mid:
            continue
        slug = slugify(mid)
        out_file = OUT_DIR / f"{slug}.md"
        if out_file.exists():
            continue
        content = build_markdown(m)
        out_file.write_text(content, encoding='utf-8')
        created += 1
    
    print(f"  Создано: {created}")
    
    # Сводный список
    lines = ["# Сводный список реальных материалов\n", f"**Всего:** {len(materials)}\n", ""]
    lines.append("| # | ID | Имя | Класс | Плотность (кг/м³) | Прочность (МПа) |")
    lines.append("|---|---|---|---|---|---|")
    for i, m in enumerate(materials, 1):
        mid = m.get('id', '?')
        name = m.get('name', '?')[:40]
        klass = m.get('category', '?')
        density = m.get('density_kg_m3', '?')
        tensile = m.get('tensile_strength_mpa', '?')
        slug = slugify(mid)
        lines.append(f"| {i} | [{mid}]({slug}.md) | {name} | {klass} | {density} | {tensile} |")
    (OUT_DIR / "_список_материалов.md").write_text("\n".join(lines), encoding='utf-8')
    print(f"  Создано: _список_материалов.md")


if __name__ == "__main__":
    main()
