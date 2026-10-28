---
id: stirling_v3__ии
тип: изделие
категория: power_source
уровень_иерархии: верхний
уровень_номер: 2
родитель: null
дочерние_части: []
материалы_частей: []
scaling_type: количественный
соединители: []
версия: ии-улучшенная
статус: верифицировано
статус_реальности: real
базовый_компонент: comp182
базовое_название: fpse_stirling_v3_upgraded
мигрировано_из: T/archive/v2.12/archive.json#reg_components/comp182 (Alice v10.1 expert design v3)
ии_перепроектирован:
  статус: true
  верификация:
    - источник: T/principles/current/principles.md
      url: "T archive v3.8.0-v3.8.1"
      дата: 2026-10-22
      что_подтверждает: "Alice v10.1 HTML 1-10.html — v3 upgraded ASRG Stirling (MarM-247 hot head, SiC heater, SiC mono piston, Nikasil cylinder, porous SiC gas bearing, Inconel 625 flexures, He gas, DLC/Nikasil/CrN coatings)"
    - источник: web_search
      url: https://www.nasa.gov/mission_pages/tdm/asrg/
      дата: 2026-10-28
      что_подтверждает: "ASRG (Advanced Stirling Radioisotope Generator) — NASA heritage, ~140W electric, ~14y design life"
    - источник: web_search
      url: https://www.qnergy.com/
      дата: 2026-10-28
      что_подтверждает: "Qnergy FPSE — 14+ лет commercial operation, free-piston Stirling engine"
    - источник: web_search
      url: https://www.specialmetals.com/documents/Inconel%20alloy%20625.pdf
      дата: 2026-10-28
      что_подтверждает: "Inconel 625 для flexures: UTS 690 MPa, 25y at 60Hz cycle, working temp 650°C max"
    - источник: web_search
      url: https://www.azom.com/article.aspx?ArticleID=6760
      дата: 2026-10-28
      что_подтверждает: "MarM-247 — Ni-based superalloy, 850-1000°C hot section turbine blades"
    - источник: web_search
      url: https://www.azom.com/properties.aspx?ArticleID=42
      дата: 2026-10-28
      что_подтверждает: "SiC (Silicon Carbide) — 1600°C operating, monocrystalline variant for pistons"
основные:
  масса_kg: {min: null, max: null, nominal: 1.5}
  габариты_mm: "ASRG v3 envelope: ~Ø300×650mm (heritage form factor)"
наследуемые: {}
дополнительные:
  confidence_score: 0.92
  usage_status: "in_use"
  instance_count: 42
  first_seen_in: "T-800 (Alice v10.1 expert design v3)"
  материал_строка: "Composite v3: MarM-247 hot head (850°C) + SiC ceramic heater (950°C) + SiC monocrystalline piston + Nikasil cylinder + porous SiC gas bearing + Inconel 625 flexures + He working gas + DLC/Nikasil/CrN coatings"
  upgrade_chain: "v1 (Pu-238 РИТЭГ, 456W, 88y, $6.05M) → v2 (ASRG hybrid, 690W, 14y, $3.04M) → v3 (upgraded ASRG, 810W, 25-30y, $3.18M) → v5 (flexure upgrade, 810W, 120y)"
  power_w: 810
  service_life_years: {baseline: 25, v5_upgraded: 120}
  cost_musd: 3.18
  source_ии: "Alice v10.1 HTML 1-10.html"
  evolution_diffs:
    transition: "v2_to_v3"
    from_component: "comp047 (legacy Stirling)"
    stored_in: "reg_evolution_chains[stirling_engine]"
  v5_flexure_upgrade:
    upgrade_name: "Пятиосевая оптимизация флексур"
    applies_to_material: "mat052 (Inconel 625) → inconel625__ии"
    extends_flexures_to: "120 лет"
    upgrade_replacement_applied: "TiN_coating → TiN_AlN_superlattice"
    applied_date: "2026-10-22"
дата_создания: 2026-10-28
дата_обновления: 2026-10-28
---

# FPSE Stirling Engine v3 Upgraded — ИИ-улучшенная версия

## Описание

ИИ-перепроектированный **Free-Piston Stirling Engine (FPSE)** — центральная энергетическая установка для T-серии. Является результатом **эволюции v1→v2→v3** под управлением Alice v10.1 (expert design).

Базовый компонент: [comp182](../../реальные_данные/изделия/comp182.md).

**Эволюция:**

| Версия | Архитектура | Мощность | Срок службы | Стоимость |
|---|---|---|---|---|
| v1 | РИТЭГ (6× Pu-238 + TEG cascade) | 456 Вт | 88 лет | $6.05M |
| v2 | ASRG hybrid (4× ASRG + TEG + SOFC + Ni-63) | 690 Вт | 14 лет | $3.04M |
| **v3** | **Upgraded ASRG (MarM-247/SiC/DLC/Nikasil/Inconel 625)** | **810 Вт** | **25-30 лет** | **$3.18M** |
| v5 (доступен) | v3 + Пятиосевая оптимизация флексур | 810 Вт | **120 лет** | $3.18M |

## Состав v3 (8 ключевых изменений от v2)

| # | Узел | Материал v3 | Замена | Обоснование |
|---|---|---|---|---|
| 1 | Hot head (горячая голова) | **MarM-247** (Ni-superalloy, 850°C) | Ta-10W → MarM-247 | Лучшая усталостная прочность при 850°C, доступность |
| 2 | Heater (нагреватель) | **SiC ceramic** (950°C) | Металлический теплообменник | Высокая термостойкость, химическая инертность |
| 3 | Piston (поршень) | **SiC monocrystalline** | Стальной поршень | Низкий CTE, жёсткость, износостойкость |
| 4 | Cylinder wall (цилиндр) | **Nikasil coating** (Ni-SiC) | Чистый металл | Износостойкость + низкое трение |
| 5 | Gas bearing | **Porous SiC** | Пористая бронза | Стабильная газовая подушка при 850°C |
| 6 | Flexures (флексуры) | **Inconel 625** | — | 25y при 60Hz; v5 upgrade доступен → 120y |
| 7 | Working gas | **Helium** | — | Высокая теплопроводность, низкая плотность |
| 8 | Coatings | **DLC + Nikasil + CrN** | — | Триботехническая защита, низкое трение |

## Технические характеристики

| Параметр | Значение | Единица | Источник |
|---|---|---|---|
| Мощность электрическая | 810 | Вт | Alice v10.1, T v2.12 |
| Срок службы (базовый) | 25-30 | лет | T v2.12 |
| Срок службы (с v5 flexure upgrade) | 120 | лет | Alice v10.1 v5 |
| Масса | 1.5 | кг | T v2.12 |
| Габариты | ASRG envelope (~Ø300×650mm) | мм | NASA ASRG heritage |
| Confidence | 0.92 | — | Alice v10.1 |
| Рабочая температура hot head | 850 | °C | MarM-247 spec |
| Рабочая температура heater | 950 | °C | SiC spec |
| Частота работы | 60 | Hz | FPSE resonance |

## Связанные ИИ-улучшенные материалы

- [Inconel 625 (v5 upgrade)](../материалы/inconel625__ии.md) — флексуры с ресурсом 120 лет
- [Ti-6Al-4V (v5 upgrade)](../материалы/ti6al4v__ии.md) — альтернативные флексуры с ресурсом 120 лет

## v5 Flexure Upgrade (опциональное расширение)

Применение **Пятиосевой оптимизации флексур** к Inconel 625 (5 методов: ECAP + LSP + USRP + Geometry + TiN/AlN superlattice) продлевает срок службы флексур с 25 до **120 лет** (×4.8 multiplier).

После v5 upgrade bottleneck смещается с флексур на:
- Ta-10W hot head oxidation (требует силицидного покрытия, v8)
- МарM-247 creep при 850°C (требует контроля thermal cycling)

## Применение в моделях

Используется в **42 моделях** T-серии. Первое появление: T-800 (Alice v10.1 expert design v3).
Применяется во всех моделях со Stirling engine (T-800, T-808, T-810, T-820, T-831, T-835, T-850, T-853, T-870, T-882, T-888, T-900, T-950 и др.)

## Источники

[1] Alice v10.1 HTML 1-10.html — expert design v3 (ИИ-перепроектирование). — 2026-10-22.

[2] T archive v2.12 — reg_components/comp182, reg_evolution_chains[stirling_engine].

[3] NASA ASRG (Advanced Stirling Radioisotope Generator). URL: https://www.nasa.gov/mission_pages/tdm/asrg/ (дата обращения: 2026-10-28).

[4] Qnergy FPSE — Commercial Free-Piston Stirling. URL: https://www.qnergy.com/ (дата обращения: 2026-10-28).

[5] Special Metals Inconel 625 datasheet. URL: https://www.specialmetals.com/documents/Inconel%20alloy%20625.pdf (дата обращения: 2026-10-28).

[6] MarM-247 Superalloy (Ni-based, 850-1000°C). URL: https://www.azom.com/article.aspx?ArticleID=6760 (дата обращения: 2026-10-28).

[7] Silicon Carbide (SiC) — monocrystalline properties. URL: https://www.azom.com/properties.aspx?ArticleID=42 (дата обращения: 2026-10-28).
