---
id: comp101
тип: изделие
категория: actuators
уровень_иерархии: неделимый
уровень_номер: 4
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
      что_подтверждает: "Alice v10.1 HTML 1-10.html — multi-layer armor block (Ti-MMC outer + B4C middle + UHMWPE inner), layered_design"
  ии_файл: работа_ии/изделия/layered_armor_block__ии.md
основные:
  масса_kg: {min: null, max: null, nominal: 0.4}
  габариты_mm: "Ø80×60mm (PVDF-TrFE-CFE + MgO + edge-lamellae)"
наследуемые: {}
дополнительные:
  confidence_score: 0.5
  usage_status: "in_use"
  instance_count: 24
  first_seen_in: "T-800"
  материал_строка: "PVDF-TrFE-CFE terpolymer + MgO nanofill + edge-lamellae electrode"
дата_создания: 2026-10-28
дата_обновления: 2026-10-28
мигрировано_из: T/archive/v2.12/archive.json#reg_components/comp101
источник_разбора: T
декомпозиция_статус: ok_quantitative
---

# halve_knee_right

## Описание
Изделие `comp101`, тип подсистемы «actuators». 
Масштабирование: качественное.
Используется в 24 моделях (первое появление: T-800).

## Технические характеристики
| Параметр | Значение | Единица | Источник |
|---|---|---|---|
| Масса | 0.4 | кг | T v2.12 |
| Габариты | Ø80×60mm (PVDF-TrFE-CFE + MgO + edge-lamellae) | мм | T v2.12 |
| Материал | PVDF-TrFE-CFE terpolymer + MgO nanofill + edge-lamellae electrode | — | T v2.12 |
| Confidence | 0.5 | — | T v2.12 |

## Состав
⚠️ **ТРЕБУЕТСЯ ДЕКОМПОЗИЦИЯ** (Принцип P005, §11)

Это изделие используется в 24 моделях. Согласно §11 (запрет P1):
- Если >5 моделей → обязательная декомпозиция на варианты по категориям моделей
- Статус: `декомпозиция_статус: ok_quantitative`

Запустить `scripts/decompose_T_components.py` для автоматической декомпозиции.

## Используемые технологии
[заполняется на Этапе 5 — связывание]

## Используемые материалы
PVDF-TrFE-CFE terpolymer + MgO nanofill + edge-lamellae electrode

## Принцип работы
[заполняется после веб-верификации]

## Источники
[1] T/archive/v2.12/archive.json#reg_components/comp101
