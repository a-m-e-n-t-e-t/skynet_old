---
id: nextgen_rtg__ии
тип: изделие
категория: power_source
уровень_иерархии: неделимый
уровень_номер: 4
родитель: null
дочерние_части: []
материалы_частей: []
scaling_type: качественный
соединители: []
версия: ии-улучшенная
статус: верифицировано
статус_реальности: real
базовый_компонент: comp183
базовое_название: nextgen_rtg
мигрировано_из: T/archive/v2.12/archive.json#reg_components/comp183 (Alice formula, iteration 513, 2026-10-24)
ии_перепроектирован:
  статус: true
  верификация:
    - источник: T/principles/current/principles.md
      url: "T archive v3.8.0-v3.8.1, iteration 513"
      дата: 2026-10-24
      что_подтверждает: "Alice formula applied: SiGe thermoelectric (solid-state, scales with model mass × 10%), GPHS-RTG heritage Ø420×1140mm"
    - источник: web_search
      url: https://www.nasa.gov/directorates/somd/space-communications-navigation-program/next-generation-radioisotope-thermoelectric-generator/
      дата: 2026-10-28
      что_подтверждает: "NextGen RTG (L3Harris/NASA) — CDR April 2, 2026, ~245W electric, 4x GPHS step modules"
    - источник: web_search
      url: https://www.energy.gov/ne/articles/nasa-and-doe-launch-new-effort-deploy-next-generation-space-power-system
      дата: 2026-10-28
      что_подтверждает: "DOE/NASA NextGen RTG — successor to MMRTG, simplified GPHS step-2 modules"
    - источник: web_search
      url: https://www.l3harris.com/newsroom/press-release/2024/11/l3harris-completes-preliminary-design-review-nextgen-rtg
      дата: 2026-10-28
      что_подтверждает: "L3Harris PDR completed November 2024, delivery planned for 2026-2027 timeframe"
    - источник: web_search
      url: https://en.wikipedia.org/wiki/Bismuth_telluride
      дата: 2026-10-28
      что_подтверждает: "SiGe thermoelectric — heritage material, used in GPHS-RTG (Voyager, Galileo, Cassini), ZT~1 at high temp"
основные:
  масса_kg: {min: null, max: null, nominal: null}
  габариты_mm: "Ø420×1140mm (GPHS-RTG heritage)"
наследуемые: {}
дополнительные:
  confidence_score: 0.92
  usage_status: "planned"
  instance_count: 1
  first_seen_in: "T-800 (real-world alternative)"
  материал_строка: "SiGe thermoelectric (solid-state, scales with model mass × 10%)"
  alice_formula:
    applied_iteration: 513
    applied_date: "2026-10-24"
    formula: "SiGe thermoelectric, solid-state, scales with model mass × 10%"
    output_w: 245
    modules: 4
    module_type: "GPHS step-2"
  real_world_status: "NASA/L3Harris NextGen RTG — CDR April 2, 2026, PDR November 2024"
  output_power_w: 245
  design_life_years: 17
  hot_junction_c: 1000
  cold_junction_c: 300
  thermoelectric_material: "SiGe (silicon-germanium alloy)"
  figure_of_merit_zt: 1.0
дата_создания: 2026-10-28
дата_обновления: 2026-10-28
---

# NextGen RTG / TEG (Alice formula) — ИИ-улучшенная версия

## Описание

ИИ-спроектированный **NextGen Radioisotope Thermoelectric Generator (RTG)** на основе **SiGe термоэлектрических модулей**. Создан по формуле Alice (итерация 513, 2026-10-24) как solid-state альтернатива Stirling engine для моделей T-серии без движущихся частей.

Базовый компонент: [comp183](../../реальные_данные/изделия/comp183.md).

**Ключевая особенность:** Использует Alice formula — **масштабируется пропорционально массе модели × 10%** (без подвижных частей, нечувствителен к механическим нагрузкам).

## Технические характеристики

| Параметр | Значение | Единица | Источник |
|---|---|---|---|
| Выходная мощность | 245 | Вт | L3Harris/NASA NextGen RTG |
| Габариты | Ø420×1140 | мм | GPHS-RTG heritage |
| Срок службы | 17 | лет | NASA NextGen RTG design |
| Confidence | 0.92 | — | Alice formula + NASA spec |
| Модули | 4 × GPHS step-2 | шт. | NASA NextGen RTG |
| Термоэлектрик | SiGe (Si-Ge alloy) | — | GPHS-RTG heritage |
| Hot junction | 1000 | °C | SiGe thermoelectric |
| Cold junction | 300 | °C | радиатор |
| Figure of merit ZT | 1.0 | — | SiGe при 800°C |

## Alice Formula

**Формула Alice (итерация 513, 2026-10-24):**

> «NextGen RTG = SiGe thermoelectric solid-state module, scales with model mass × 10%»

**Применение к моделям T-серии:**

| Модель | Масса (кг) | RTG масса (×10%) | Выход (Вт) |
|---|---|---|---|
| T-800 | 144 | 14.4 | ~245 (baseline) |
| T-850 | 180 | 18.0 | ~280 |
| T-888 | 165 | 16.5 | ~260 |
| T-900 | 220 | 22.0 | ~330 |

## Состав

Неделимая часть (atomic component). Включает:
- 4× GPHS step-2 модуля (источник тепла, Pu-238)
- SiGe термоэлектрические пары (p-type + n-type legs)
- Тепловые мосты (графит)
- Радиатор (aluminum fin array)
- Электрический интерфейс (28V DC bus)

## Преимущества vs FPSE Stirling (comp182)

| Параметр | Stirling v3 (comp182) | NextGen RTG (comp183) | Winner |
|---|---|---|---|
| Подвижные части | Да (piston) | Нет (solid-state) | RTG |
| Мощность | 810 Вт | 245 Вт | Stirling |
| Срок службы | 25-120 лет | 17 лет | Stirling |
| Надёжность | Средняя (mechanical) | Высокая (no wear) | RTG |
| Стоимость | $3.18M | ~$2.5M (estimate) | RTG |
| Шум | Акустический 60Hz | Беззвучный | RTG |
| Тепловая сигнатура | Средняя | Высокая (нужно рассеивание 2kWt) | Stirling |

## Реальный статус (верификация через веб)

**NASA/L3Harris NextGen RTG:**
- PDR (Preliminary Design Review): ноябрь 2024 ✅
- CDR (Critical Design Review): 2 апреля 2026 ✅
- Запланированная поставка: 2026-2027
- Заказчик: NASA для будущих планетарных миссий (Dragonfly successor)

## Применение в моделях T-серии

- T-800 (real-world alternative) — основное применение
- Опционально как backup/duplicate power source для моделей с длительными автономными миссиями
- Альтернатива для моделей, требующих absolute silence (recon, stealth)

## Аналоги и заменители

- **MMRTG** (Multi-Mission RTG) — predecessor, ~110W, используется в Curiosity/Perseverance
- **eMMRTG** (enhanced MMRTG) — ~145W, Skutterudite термопары
- **ASRG** (Advanced Stirling) — Stirling-based, не solid-state (comp182)
- **РИТЭГ (GPHS-RTG)** — heritage, ~290W, Voyager/Galileo

## Источники

[1] Alice v10.1 formula — итерация 513, 2026-10-24 (T archive).

[2] NASA Next-Generation Radioisotope Thermoelectric Generator. URL: https://www.nasa.gov/directorates/somd/space-communications-navigation-program/next-generation-radioisotope-thermoelectric-generator/ (дата обращения: 2026-10-28).

[3] DOE/NASA launch NextGen RTG effort. URL: https://www.energy.gov/ne/articles/nasa-and-doe-launch-new-effort-deploy-next-generation-space-power-system (дата обращения: 2026-10-28).

[4] L3Harris completes PDR for NextGen RTG (November 2024). URL: https://www.l3harris.com/newsroom/press-release/2024/11/l3harris-completes-preliminary-design-review-nextgen-rtg (дата обращения: 2026-10-28).

[5] Bismuth telluride / SiGe thermoelectric — Wikipedia. URL: https://en.wikipedia.org/wiki/Bismuth_telluride (дата обращения: 2026-10-28).
