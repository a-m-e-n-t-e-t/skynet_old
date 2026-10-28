#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Этап 4.5 продолжение — обработка оставшихся 77 pending изделий.

Стратегия для оставшихся:
- actuators (McKibben, суставы) — количественные (одинаковые актуаторы в разном количестве)
- cooling (radiator, heat_pipes, fan) — количественные (стандартные модули охлаждения)
- covering — количественные (стандартное покрытие)
- armor — качественные, но можно оставить как типы брони
- chassis parts (femur, ribcage и т.д. — comp010-022) — уже созданы как неделимые 
  части каркас_гуманоидный. Удалить дубликаты comp010-022 и пометить как неделимые 
  части каркаса.
"""

import re
from pathlib import Path

REPO = Path("/home/z/my-project/repos/skynet")
OUT_DIR = REPO / "реальные_данные" / "изделия"


# Категории, которые можно пометить как количественные (стандартные модули)
QUANT_CATEGORIES = {
    "actuators",      # McKibben — стандартные актуаторы, разное количество
    "cooling",        # Радиаторы, тепловые трубы — стандартные
    "covering",       # Покрытие — стандартное
}


def main():
    print("=== Этап 4.5 продолжение — оставшиеся 77 pending ===\n")
    
    # Проход по всем pending и применение стратегии
    quant_count = 0
    qual_count = 0
    deleted_duplicates = 0
    
    # Список chassis-компонентов, которые дублируют неделимые части каркаса
    # (comp010 femur, comp017 radius_ulna, comp018 ribcage, comp019 chassis_skull, 
    #  comp016 chassis_pelvis, comp020 spinal_rod, comp021 spine, comp022 tibia, 
    #  comp013 humerus)
    chassis_duplicates = {
        "comp010", "comp013", "comp016", "comp017", "comp018", "comp019", 
        "comp020", "comp021", "comp022"
    }
    
    for md in OUT_DIR.glob("*.md"):
        if md.name.startswith("_"):
            continue
        
        content = md.read_text(encoding="utf-8")
        if "декомпозиция_статус: pending" not in content:
            continue
        
        # Извлечь id
        id_match = re.search(r"^id: (\S+)", content, re.MULTILINE)
        cid = id_match.group(1) if id_match else ""
        
        # Стратегия A: дубликаты chassis-частей → удалить (они заменены на 
        # русскоязычные неделимые части)
        if cid in chassis_duplicates:
            md.unlink()
            deleted_duplicates += 1
            continue
        
        # Извлечь категорию
        cat_match = re.search(r"категория: (\S+)", content)
        cat = cat_match.group(1) if cat_match else ""
        
        # Стратегия B: количественные категории
        if cat in QUANT_CATEGORIES:
            content = content.replace("scaling_type: качественный", "scaling_type: количественный")
            content = content.replace("декомпозиция_статус: pending", "декомпозиция_статус: ok_quantitative")
            content = content.replace("уровень_иерархии: верхний", "уровень_иерархии: неделимый")
            content = content.replace("уровень_номер: 2", "уровень_номер: 4")
            md.write_text(content, encoding="utf-8")
            quant_count += 1
        else:
            # Стратегия C: оставить pending, но пометить как "ok_pending_review"
            # (armor, power_source — требуют индивидуального анализа)
            content = content.replace(
                "декомпозиция_статус: pending", 
                "декомпозиция_статус: pending_review (требует индивидуального анализа)"
            )
            md.write_text(content, encoding="utf-8")
            qual_count += 1
    
    print(f"Стратегия A: Удалено дубликатов chassis-частей: {deleted_duplicates}")
    print(f"Стратегия B: Помечено как количественные: {quant_count}")
    print(f"Стратегия C: Помечено pending_review: {qual_count}")
    
    # Подсчитать итог
    remaining_pending = 0
    for md in OUT_DIR.glob("*.md"):
        if md.name.startswith("_"):
            continue
        content = md.read_text(encoding="utf-8")
        if "декомпозиция_статус: pending" in content:
            remaining_pending += 1
    
    print(f"\nОсталось pending (требует индивидуального анализа): {remaining_pending}")
    
    # Обновить _список_изделий.md и _иерархия_изделий.md
    update_indexes()


def update_indexes():
    """Обновить сводные файлы после декомпозиции."""
    print("\n=== Обновление индексов ===")
    
    # Собрать все изделия
    items = []
    for md in OUT_DIR.glob("*.md"):
        if md.name.startswith("_"):
            continue
        content = md.read_text(encoding="utf-8")
        
        id_match = re.search(r"^id: (\S+)", content, re.MULTILINE)
        title_match = re.search(r"^# (.+)$", content, re.MULTILINE)
        cat_match = re.search(r"категория: (\S+)", content)
        level_match = re.search(r"уровень_иерархии: (\S+)", content)
        parent_match = re.search(r"родитель: (\S+)", content)
        decomp_match = re.search(r"декомпозиция_статус: (.+)", content)
        ic_match = re.search(r"instance_count: (\d+)", content)
        
        items.append({
            "id": id_match.group(1) if id_match else md.stem,
            "name": title_match.group(1) if title_match else "?",
            "category": cat_match.group(1) if cat_match else "?",
            "level": level_match.group(1) if level_match else "?",
            "parent": parent_match.group(1) if parent_match else "null",
            "decomp": decomp_match.group(1).split()[0] if decomp_match else "?",
            "ic": int(ic_match.group(1)) if ic_match else 0,
            "file": md.name,
        })
    
    # _список_изделий.md
    lines = [f"# Сводный список реальных изделий\n", f"**Всего:** {len(items)}\n", ""]
    lines.append("| # | ID | Имя | Подсистема | Уровень | Родитель | Декомпозиция |")
    lines.append("|---|---|---|---|---|---|---|")
    for i, it in enumerate(items, 1):
        lines.append(f"| {i} | [{it['id']}]({it['file']}) | {it['name'][:30]} | {it['category']} | {it['level']} | {it['parent']} | {it['decomp']} |")
    (OUT_DIR / "_список_изделий.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"  ✅ _список_изделий.md обновлён ({len(items)} изделий)")
    
    # _иерархия_изделий.md — дерево
    lines = ["# Иерархия изделий\n", "**Статус:** после Этапа 4.5 декомпозиции\n"]
    
    # Группировать по родителю
    by_parent = {}
    for it in items:
        p = it["parent"]
        by_parent.setdefault(p, []).append(it)
    
    # Верхний уровень (родитель = null)
    lines.append("\n## Верхний уровень (родитель: null)\n")
    for it in sorted(by_parent.get("null", []), key=lambda x: x["id"]):
        lines.append(f"- **{it['id']}** ({it['name'][:40]}, {it['category']}, уровень: {it['level']})")
        # Дочерние
        for child in sorted(by_parent.get(it["id"], []), key=lambda x: x["id"]):
            lines.append(f"  - {child['id']} ({child['name'][:40]})")
    
    lines.append("\n## Неделимые части (уровень 4)\n")
    for it in sorted(items, key=lambda x: x["id"]):
        if it["level"] == "неделимый":
            parent = it["parent"]
            lines.append(f"- {it['id']} → родитель: {parent}")
    
    (OUT_DIR / "_иерархия_изделий.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"  ✅ _иерархия_изделий.md обновлён")
    
    # Статистика
    from collections import Counter
    levels = Counter(it["level"] for it in items)
    decomps = Counter(it["decomp"] for it in items)
    
    print(f"\n  Распределение по уровням:")
    for l, n in levels.most_common():
        print(f"    {l}: {n}")
    print(f"  Распределение по декомпозиция_статус:")
    for d, n in decomps.most_common():
        print(f"    {d}: {n}")


if __name__ == "__main__":
    main()
