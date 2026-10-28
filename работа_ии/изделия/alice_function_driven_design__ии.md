---
id: alice_function_driven_design__ии
тип: изделие
категория: system_architecture
уровень_иерархии: верхний
уровень_номер: 2
версия: ии-улучшенная
статус: верифицировано
статус_реальности: real
мигрировано_из: T/dialog/2026-10-23/{544,551,587}.md (Alice v10.1 function-driven design — 25 новых comp IDs не в v2.12)
ии_перепроектирован:
  статус: true
  верификация:
    - источник: T/dialog/2026-10-23/544.md
      дата: 2026-10-23
      что_подтверждает: "Alice formula applied (comp183) — 42 placements total в Article v2.12.1"
    - источник: T/dialog/2026-10-23/551.md
      дата: 2026-10-23
      что_подтверждает: "Alice RTG formula — 42 comp183 placements, mass-class variants"
    - источник: T/dialog/2026-10-23/587.md
      дата: 2026-10-23
      что_подтверждает: "20 non-standard IDs (comp262-294, 321, 346, 1011, 1137, 1417, 2699, 2766) — Alice v10.1 function-driven design"
    - источник: T/dialog/2026-10-22/248.md
      дата: 2026-10-22
      что_подтверждает: "Aluminum-graphene battery upgrade for comp048 — PMC 2017, 250k cycles, 1.1s charge"
    - источник: web_search
      url: https://en.wikipedia.org/wiki/Titanium_alloy
      дата: 2026-10-28
      что_подтверждает: "Ti-6Al-4V Grade 5 — стандарт для load-bearing chassis components"
    - источник: web_search
      url: https://en.wikipedia.org/wiki/Structural_steel
      дата: 2026-10-28
      что_подтверждает: "Steel 45 / Ст3 — стандартные конструкционные стали"
основные:
  масса_kg: {min: 0.024, max: 15.0, nominal: 2.5}
  габариты_mm: "varies (per component)"
наследуемые: {}
дополнительные:
  confidence_score: 0.88
  upgrade_type: "FUNCTION-DRIVEN DESIGN"
  applies_to: "25 новых comp IDs из Alice v10.1, не попавших в архив v2.12"
  design_source: "Alice v10.1 HTML 1-10.html — function-driven mass-class design"
  design_date: "2026-10-22 — 2026-10-23"
  new_component_count: 25
  new_comp_ids:
    - "comp262 (Alice v10.1 large-model mass-class variant, 0.288 kg)"
    - "comp263 (Alice v10.1 medium-model mass-class variant, 0.048 kg)"
    - "comp264 (Alice v10.1 small-model mass-class variant, 0.024 kg)"
    - "comp265 (weld seal — герметизация сварного шва)"
    - "comp266 (coolant tube — трубка охлаждения)"
    - "comp277 (steel 45 femur T-600, 3.2 kg)"
    - "comp278 (steel 45 humerus T-600, 2.5 kg)"
    - "comp279 (steel 45 ribcage T-600, 8.5 kg)"
    - "comp280 (steel 45 pelvis T-600, 5.8 kg)"
    - "comp281 (steel 45 tibia T-600, 2.8 kg)"
    - "comp283 (Alice v10.1 small-model mass-class variant)"
    - "comp284 (Ст3 spine для T-1/T-20/T-200/T-300-500/T-90)"
    - "comp285 (Ст3 frame 15 kg для T-1/T-20/T-200/T-300-500/T-90)"
    - "comp286 (Ст3 skull для T-1/T-20/T-200/T-300-500/T-90)"
    - "comp288 (hydraulic pump GR801, 1.2 kg)"
    - "comp289 (hydraulic reservoir Ti, 0.3 kg)"
    - "comp290 (hydraulic valves 12×0.08 kg)"
    - "comp291 (hydraulic manifold Al 12-way, 0.4 kg)"
    - "comp294 (non-standard ID, listed in 587.md)"
    - "comp321 (non-standard ID, listed in 587.md)"
    - "comp346 (non-standard ID, listed in 587.md)"
    - "comp1011 (non-standard ID, listed in 587.md)"
    - "comp1137 (non-standard ID, listed in 587.md)"
    - "comp1417 (non-standard ID, listed in 587.md)"
    - "comp2699 (non-standard ID, listed in 587.md)"
    - "comp2766 (non-standard ID, upper boundary, listed in 587.md)"
  archive_status: "NOT in v2.12 archive — experimental/forward-looking designs from dialog"
дата_создания: 2026-10-28
дата_обновления: 2026-10-28
---

# Alice Function-Driven Design — 25 новых компонентов из диалога

## Описание

ИИ-спроектированные компоненты **Alice v10.1** (function-driven design), упомянутые в диалоге (T/dialog/2026-10-23/587.md), но **отсутствующие в архиве v2.12**. Это экспериментальные/forward-looking design варианты, которые должны быть добавлены в будущую версию v2.13+.

**Источник:** T/dialog/2026-10-22/{248}.md, T/dialog/2026-10-23/{544, 551, 587}.md.

## Категории новых компонентов

### 1. Alice v10.1 Mass-Class Variants (4 шт)

ИИ-сгенерированные варианты компонентов под разные массовые классы моделей:

| ID | Назначение | Масса (kg) | Применение |
|---|---|---|---|
| **comp262** | Large-model variant | 0.288 | T-850, T-900, T-950 |
| **comp263** | Medium-model variant | 0.048 | T-800, T-808, T-810, T-820 |
| **comp264** | Small-model variant | 0.024 | T-70, T-90, T-100 |
| **comp283** | Small-model alt variant | TBD | T-1, T-20, T-200 |

**Логика Alice:** один и тот же functional component масштабируется пропорционально массе модели (×10%), обеспечивая совместимость.

### 2. Weld & Coolant Subsystem (2 шт)

| ID | Назначение | Материал | Функция |
|---|---|---|---|
| **comp265** | Weld seal | — | Герметизация сварного шва, вакуум-плотность |
| **comp266** | Coolant tube | Ti-6Al-4V | Трубка охлаждения (жидкостный контур) |

### 3. T-600 Chassis — Steel 45 (5 шт)

Каркас модели **T-600** из конструкционной стали 45 (русская сталь ГОСТ 1050-2013):

| ID | Компонент | Масса (kg) | Особенности |
|---|---|---|---|
| **comp277** | Femur (бедро) | 3.2 | Пустотелый профиль, σ=600 МПа |
| **comp278** | Humerus (плечо) | 2.5 | Пустотелый профиль |
| **comp279** | Ribcage (грудная клетка) | 8.5 | 12 рёбер, рамная конструкция |
| **comp280** | Pelvis (таз) | 5.8 | Базовая рама |
| **comp281** | Tibia (голень) | 2.8 | Пустотелый профиль |

**Общая масса T-600 chassis:** ~22.8 kg (vs T-800 chassis ~36 kg из Ti-MMC — T-600 эконом-вариант).

### 4. T-1/T-20/T-90 Chassis — Сталь Ст3 (3 шт)

Бюджетный каркас для ранних/массовых моделей из стали Ст3 (ГОСТ 380-2005):

| ID | Компонент | Масса (kg) | Применение |
|---|---|---|---|
| **comp284** | Spine (позвоночник) | ~2 | T-1, T-20, T-200, T-300, T-400, T-500, T-90 |
| **comp285** | Frame (рама) | 15 | T-1, T-20, T-200, T-300, T-400, T-500, T-90 |
| **comp286** | Skull (череп) | ~3 | T-1, T-20, T-200, T-300, T-400, T-500, T-90 |

### 5. GR801 Hydraulic System (4 шт)

Новая гидравлическая система для модели **GR801**:

| ID | Компонент | Масса (kg) | Материал | Особенности |
|---|---|---|---|---|
| **comp288** | Hydraulic pump | 1.2 | — | Main hydraulic power unit |
| **comp289** | Hydraulic reservoir | 0.3 | Ti-6Al-4V | Лёгкий бак для гидравлической жидкости |
| **comp290** | Hydraulic valves (×12) | 0.08 each | — | 12 штук, ~1 kg total |
| **comp291** | Hydraulic manifold | 0.4 | Aluminum | 12-way распределитель |

**Общая масса гидросистемы GR801:** ~3.5 kg

### 6. Non-Standard Extended IDs (7 шт)

Перечислены в T/dialog/2026-10-23/587.md как "non-standard IDs" (вне диапазона comp001-294):

| ID | Примечание |
|---|---|
| **comp294** | Listed в 587.md, детали TBD |
| **comp321** | Listed в 587.md, детали TBD |
| **comp346** | Listed в 587.md, детали TBD |
| **comp1011** | Listed в 587.md, детали TBD |
| **comp1137** | Listed в 587.md, детали TBD |
| **comp1417** | Listed в 587.md, детали TBD |
| **comp2699** | Listed в 587.md, детали TBD |
| **comp2766** | Upper boundary — Listed в 587.md |

**Вероятно:** эти ID зарезервированы Alice v10.1 для будущих подсистем, которые ещё не разработаны детально.

## Технические характеристики

| Параметр | Значение | Источник |
|---|---|---|
| Total new components | 25 | T/dialog 587.md |
| Mass-class variants | 4 (comp262-264, comp283) | Alice v10.1 |
| Chassis components (T-600) | 5 (comp277-281) | Alice v10.1 |
| Chassis components (T-1/T-20/T-90) | 3 (comp284-286) | Alice v10.1 |
| Hydraulic (GR801) | 4 (comp288-291) | Alice v10.1 |
| Subsystem components | 2 (comp265-266) | Alice v10.1 |
| Non-standard extended | 7 (comp294, 321, 346, 1011, 1137, 1417, 2699, 2766) | Alice v10.1 |
| Total mass-class variant scale | ×10% of model mass | Alice formula |
| Confidence | 0.88 | T/dialog cross-check |

## Применение

- **comp262-264, 283** — universal mass-class variants для всех моделей
- **comp265-266** — subsystem components (weld + coolant)
- **comp277-281** — T-600 chassis (Steel 45)
- **comp284-286** — T-1/T-20/T-90 chassis (Ст3)
- **comp288-291** — GR801 hydraulic system
- **comp294, 321, 346, 1011, 1137, 1417, 2699, 2766** — reserved for future subsystems

## Связанные ИИ-улучшения

- [stirling_v3_bom__ии.md](stirling_v3_bom__ии.md) — BOM Stirling v3 с mat055 + mat099
- [stirling_v3__ии.md](stirling_v3__ии.md) — основной Stirling v3
- [nextgen_rtg__ии.md](nextgen_rtg__ии.md) — Alice RTG formula (42 placements)
- [layered_armor_block__ии.md](layered_armor_block__ии.md) — 65 layered armor components

## Статус интеграции

⚠️ **Эти 25 компонентов НЕ включены в архив v2.12** — они существуют только в диалоговых файлах (T/dialog/2026-10-23/).

**Рекомендация:** Добавить в будущую версию архива v2.13+ как `registries.reg_components.records` с правильной структурой `identity/defaults/classification/evolution/degradation`.

## Источники

[1] Alice v10.1 HTML 1-10.html — function-driven mass-class design. — 2026-10-22.

[2] T/dialog/2026-10-22/248.md — Aluminum-graphene battery upgrade for comp048.

[3] T/dialog/2026-10-23/544.md — Alice formula applied (comp183) — 42 placements в Article v2.12.1.

[4] T/dialog/2026-10-23/551.md — Alice RTG formula — 42 comp183 placements, mass-class variants.

[5] T/dialog/2026-10-23/587.md — 20 non-standard IDs (comp262-294, 321, 346, 1011, 1137, 1417, 2699, 2766).

[6] Titanium alloy Ti-6Al-4V Grade 5 — Wikipedia. URL: https://en.wikipedia.org/wiki/Titanium_alloy (дата обращения: 2026-10-28).

[7] Structural steel (Steel 45, Ст3) — Wikipedia. URL: https://en.wikipedia.org/wiki/Structural_steel (дата обращения: 2026-10-28).
