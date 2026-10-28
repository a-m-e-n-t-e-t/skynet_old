#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Миграция изделий (компонентов) из T v2.12 → skynet/реальные_данные/изделия/ (§12.1, Этап 4).

ВАЖНО: декомпозиция comp002/comp011/comp021 (§11) выполняется отдельным скриптом
decompose_T_components.py. Этот скрипт создаёт базовые файлы изделий.
"""

import json, re
from pathlib import Path
from collections import Counter

SKYNET = Path("/home/z/my-project/repos/skynet")
OUT_DIR = SKYNET / "реальные_данные" / "изделия"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def slugify(s: str) -> str:
    s = re.sub(r'[/\\:*?"<>|\s]+', '_', s.lower())
    s = re.sub(r'[^\wа-яё_-]', '', s, flags=re.UNICODE)
    return s[:80]


def build_markdown(c: dict) -> str:
    identity = c.get('identity', {})
    defaults = c.get('defaults', {})
    fk = c.get('fk_references', {})
    classification = c.get('classification', {})
    degradation = c.get('degradation', {})
    
    cid = identity.get('id', 'unknown')
    name = identity.get('name', cid)
    subsystem_type = identity.get('subsystem_type', 'прочее')
    scaling_type = identity.get('scaling_type', 'QUANTITATIVE')
    
    mass = defaults.get('default_mass_kg_each', '')
    dims = defaults.get('default_dims_mm', '')
    material_str = defaults.get('default_material_str', '')
    instance_count = defaults.get('instance_count', 0)
    first_seen = defaults.get('first_seen_in', '')
    
    reality_status = classification.get('reality_status', 'MODERN_ANALOGUE')
    confidence = classification.get('confidence_score', 0)
    usage_status = classification.get('usage_status', '')
    
    # Определить уровень иерархии
    # Если instance_count > 5 → верхний уровень (требует декомпозиции)
    # Если degradation имеет sub_assemblies → промежуточный
    # Иначе → неделимый
    sub_assemblies = degradation.get('sub_assemblies', []) if isinstance(degradation, dict) else []
    if sub_assemblies:
        level = 'промежуточный'
        level_num = 3
    elif instance_count and instance_count > 5:
        level = 'верхний'  # помечаем для будущей декомпозиции
        level_num = 2
    else:
        level = 'неделимый'
        level_num = 4
    
    # Статус реальности
    if reality_status == 'CANON':
        status_real = 'canon'
    elif reality_status == 'MODERN_ANALOGUE':
        status_real = 'real'
    else:
        status_real = 'canon_with_real_analogue'
    
    slug = slugify(cid)
    
    md = f"""---
id: {slug}
тип: изделие
категория: {subsystem_type}
уровень_иерархии: {level}
уровень_номер: {level_num}
родитель: null
дочерние_части: {sub_assemblies if sub_assemblies else []}
материалы_частей: []
scaling_type: {'количественный' if scaling_type == 'QUANTITATIVE' else 'качественный'}
соединители: []
версия: реальная
статус: извлечено
статус_реальности: {status_real}
ии_перепроектирован:
  статус: false
  верификация: []
основные:
  масса_kg: {{min: null, max: null, nominal: {mass}}}
  габариты_mm: "{dims}"
наследуемые: {{}}
дополнительные:
  confidence_score: {confidence}
  usage_status: "{usage_status}"
  instance_count: {instance_count}
  first_seen_in: "{first_seen}"
  материал_строка: "{material_str}"
дата_создания: 2026-10-28
дата_обновления: 2026-10-28
мигрировано_из: T/archive/v2.12/archive.json#reg_components/{cid}
источник_разбора: T
декомпозиция_статус: {"pending" if level == "верхний" and instance_count and instance_count > 5 else "ok"}
---

# {name}

## Описание
Изделие `{cid}`, тип подсистемы «{subsystem_type}». 
Масштабирование: {'количественное' if scaling_type == 'QUANTITATIVE' else 'качественное'}.
Используется в {instance_count} моделях (первое появление: {first_seen}).

## Технические характеристики
| Параметр | Значение | Единица | Источник |
|---|---|---|---|
| Масса | {mass} | кг | T v2.12 |
| Габариты | {dims} | мм | T v2.12 |
| Материал | {material_str} | — | T v2.12 |
| Confidence | {confidence} | — | T v2.12 |

## Состав
"""
    
    if sub_assemblies:
        md += "Дочерние части:\n"
        for s in sub_assemblies:
            md += f"- {s}\n"
    else:
        if level == 'верхний' and instance_count and instance_count > 5:
            md += f"""⚠️ **ТРЕБУЕТСЯ ДЕКОМПОЗИЦИЯ** (Принцип P005, §11)

Это изделие используется в {instance_count} моделях. Согласно §11 (запрет P1):
- Если >5 моделей → обязательная декомпозиция на варианты по категориям моделей
- Статус: `декомпозиция_статус: pending`

Запустить `scripts/decompose_T_components.py` для автоматической декомпозиции.
"""
        else:
            md += "Неделимая часть (нет дочерних).\n"
    
    md += f"""
## Используемые технологии
[заполняется на Этапе 5 — связывание]

## Используемые материалы
{material_str or '_не указан_'}

## Принцип работы
[заполняется после веб-верификации]

## Источники
[1] T/archive/v2.12/archive.json#reg_components/{cid}
"""
    
    return md


def main():
    with open('/tmp/components_merged.json') as f:
        comps = json.load(f)
    
    # v2.12 имеет 255 компонентов — перечитаем
    import os
    t_repo = Path("/home/z/my-project/repos/T")
    with open(t_repo / 'archive/v2.12/archive.json') as f:
        arch = json.load(f)
    records = arch.get('registries', {}).get('reg_components', {}).get('records', [])
    
    print(f"Миграция {len(records)} изделий → реальные_данные/изделия/")
    
    # Статистика по уровням
    levels = Counter()
    needs_decomp = 0
    created = 0
    for c in records:
        identity = c.get('identity', {})
        cid = identity.get('id', '')
        if not cid:
            continue
        slug = slugify(cid)
        out_file = OUT_DIR / f"{slug}.md"
        if out_file.exists():
            continue
        
        content = build_markdown(c)
        out_file.write_text(content, encoding='utf-8')
        created += 1
        
        # Определить уровень
        instance_count = c.get('defaults', {}).get('instance_count', 0)
        sub_assemblies = c.get('degradation', {}).get('sub_assemblies', []) if isinstance(c.get('degradation'), dict) else []
        if sub_assemblies:
            levels['промежуточный'] += 1
        elif instance_count and instance_count > 5:
            levels['верхний (требует декомпозиции)'] += 1
            needs_decomp += 1
        else:
            levels['неделимый'] += 1
    
    print(f"  Создано: {created}")
    print(f"  Распределение по уровням:")
    for l, n in levels.most_common():
        print(f"    {l}: {n}")
    print(f"  Требуют декомпозиции: {needs_decomp}")
    
    # Сводный список
    lines = ["# Сводный список реальных изделий\n", f"**Всего:** {len(records)}\n", ""]
    lines.append("| # | ID | Имя | Подсистема | Уровень | Instance count | Декомпозиция |")
    lines.append("|---|---|---|---|---|---|---|")
    for i, c in enumerate(records, 1):
        identity = c.get('identity', {})
        cid = identity.get('id', '?')
        name = identity.get('name', '?')[:30]
        st = identity.get('subsystem_type', '?')
        ic = c.get('defaults', {}).get('instance_count', 0)
        sub_assemblies = c.get('degradation', {}).get('sub_assemblies', []) if isinstance(c.get('degradation'), dict) else []
        if sub_assemblies:
            lvl = 'промежуточный'
            decomp = 'ok'
        elif ic and ic > 5:
            lvl = 'верхний'
            decomp = '⚠️ pending'
        else:
            lvl = 'неделимый'
            decomp = 'ok'
        slug = slugify(cid)
        lines.append(f"| {i} | [{cid}]({slug}.md) | {name} | {st} | {lvl} | {ic} | {decomp} |")
    (OUT_DIR / "_список_изделий.md").write_text("\n".join(lines), encoding='utf-8')
    print(f"  Создано: _список_изделий.md")
    
    # Иерархия (пока плоская — будет перестроена после декомпозиции)
    (OUT_DIR / "_иерархия_изделий.md").write_text(
        "# Иерархия изделий\n\n**Статус:** частичная — декомпозиция pending\n\n"
        "Иерархия будет перестроена после запуска `scripts/decompose_T_components.py`.\n",
        encoding='utf-8'
    )
    print(f"  Создано: _иерархия_изделий.md (частичная)")


if __name__ == "__main__":
    main()
