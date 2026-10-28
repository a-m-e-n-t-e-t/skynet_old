---
id: comp182
тип: изделие
категория: power_source
уровень_иерархии: верхний
уровень_номер: 2
родитель: null
дочерние_части: []
материалы_частей: []
scaling_type: количественный
соединители: []
версия: реальная
статус: извлечено
статус_реальности: canon_with_real_analogue
ии_перепроектирован:
  статус: true
  верификация:
    - источник: T/principles/current/principles.md
      дата: 2026-10-22
      что_подтверждает: "Alice v10.1 HTML 1-10.html — v3 upgraded ASRG Stirling (MarM-247 hot head, SiC heater, SiC mono piston, Nikasil cylinder, porous SiC gas bearing, Inconel 625 flexures, He gas, DLC/Nikasil/CrN coatings)"
  ии_файл: работа_ии/изделия/stirling_v3__ии.md
основные:
  масса_kg: {min: null, max: null, nominal: 1.5}
  габариты_mm: "ASRG v3: MarM-247 hot head (850°C) + SiC ceramic heater (950°C) + SiC monocrystalline piston + Nikasil cylinder + porous SiC gas bearing + Inconel 625 flexures + He working gas"
наследуемые: {}
дополнительные:
  confidence_score: 0.85
  usage_status: "in_use"
  instance_count: 42
  first_seen_in: "T-800 (Alice v10.1 expert design v3)"
  материал_строка: "Composite: MarM-247 hot head + SiC mono piston + Inconel 625 flexures + He gas + DLC/Nikasil/CrN coatings"
дата_создания: 2026-10-28
дата_обновления: 2026-10-28
мигрировано_из: T/archive/v2.12/archive.json#reg_components/comp182
источник_разбора: T
декомпозиция_статус: pending_review (требует индивидуального анализа)
---

# fpse_stirling_v3_upgraded

## Описание
Изделие `comp182`, тип подсистемы «power_source». 
Масштабирование: количественное.
Используется в 42 моделях (первое появление: T-800 (Alice v10.1 expert design v3)).

## Технические характеристики
| Параметр | Значение | Единица | Источник |
|---|---|---|---|
| Масса | 1.5 | кг | T v2.12 |
| Габариты | ASRG v3: MarM-247 hot head (850°C) + SiC ceramic heater (950°C) + SiC monocrystalline piston + Nikasil cylinder + porous SiC gas bearing + Inconel 625 flexures + He working gas | мм | T v2.12 |
| Материал | Composite: MarM-247 hot head + SiC mono piston + Inconel 625 flexures + He gas + DLC/Nikasil/CrN coatings | — | T v2.12 |
| Confidence | 0.85 | — | T v2.12 |

## Состав
⚠️ **ТРЕБУЕТСЯ ДЕКОМПОЗИЦИЯ** (Принцип P005, §11)

Это изделие используется в 42 моделях. Согласно §11 (запрет P1):
- Если >5 моделей → обязательная декомпозиция на варианты по категориям моделей
- Статус: `декомпозиция_статус: pending_review (требует индивидуального анализа)`

Запустить `scripts/decompose_T_components.py` для автоматической декомпозиции.

## Используемые технологии
[заполняется на Этапе 5 — связывание]

## Используемые материалы
Composite: MarM-247 hot head + SiC mono piston + Inconel 625 flexures + He gas + DLC/Nikasil/CrN coatings

## Принцип работы
[заполняется после веб-верификации]

## Источники
[1] T/archive/v2.12/archive.json#reg_components/comp182
