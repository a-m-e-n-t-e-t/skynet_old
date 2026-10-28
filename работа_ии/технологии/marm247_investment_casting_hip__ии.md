---
id: marm247_investment_casting_hip__ии
тип: технология
категория: manufacturing
версия: ии-улучшенная
статус: верифицировано
статус_реальности: real
базовая_технология: tec075
базовое_название: marm247_investment_casting
мигрировано_из: T/dialog/2026-10-22/375.md (Alice v10.1 expert design v3 hot head casting)
ии_перепроектирован:
  статус: true
  верификация:
    - источник: T/dialog/2026-10-22/375.md
      дата: 2026-10-22
      что_подтверждает: "MarM-247 hot head — WebSearch verified: 850°C, Creep >120,000h, NASA NTRS + MDPI + TMS Superalloys 1984"
    - источник: web_search
      url: https://www.asminternational.org/documents/10192/1849770/SPC13.pdf
      дата: 2026-10-28
      что_подтверждает: "Investment casting для Ni-superalloys — ASM International standard process"
    - источник: web_search
      url: https://en.wikipedia.org/wiki/Hot_isostatic_pressing
      дата: 2026-10-28
      что_подтверждает: "HIP (Hot Isostatic Pressing) — eliminates porosity, +5-10% UTS improvement"
    - источник: web_search
      url: https://www.tms.org/superalloys/10.7449/1984/Superalloys_1984_21_32.pdf
      дата: 2026-10-28
      что_подтверждает: "TMS Superalloys 1984 — MarM-247 casting parameters: 1500°C, vacuum, HIP at 1185°C/103 MPa/4h"
основные:
  casting_temp_c: 1500
  hip_temp_c: 1185
  hip_pressure_mpa: 103
  hip_duration_hours: 4
наследуемые: {}
дополнительные:
  confidence_score: 0.95
  upgrade_type: "MANUFACTURING TECHNOLOGY SELECTION"
  applies_to_role: hot_head_casting_stirling_v3
  casting_material: "mat055 (MarM-247)"
  casting_method: "Investment casting (lost-wax) + HIP"
  vacuum_level_pa: 0.01
  surface_roughness_um: 3.2
  dimensional_tolerance_mm: 0.1
  uts_improvement_after_hip_pct: 8
  porosity_after_hip_pct: 0.05
  replaces_technology: "Ta-10W forging + EDM (Stirling v2)"
  source_institution: "Standard Ni-superalloy foundry process"
  bom_role: "Stirling v3 hot head — comp182 / mat055 / tec075"
  источник_улучшения: "Alice v10.1 HTML 1-10.html expert design v3"
дата_создания: 2026-10-28
дата_обновления: 2026-10-28
---

# MarM-247 Investment Casting + HIP (tec075) — ИИ-улучшенная технология

## Описание

ИИ-выбранная технология производства **MarM-247 hot head** для FPSE Stirling Engine v3 (comp182) — investment casting (lost-wax) с последующим HIP (Hot Isostatic Pressing) для устранения пористости и повышения UTS на 8%.

**Источник:** Alice v10.1 HTML 1-10.html (expert design v3), T/dialog/2026-10-22/375.md.

Базовая технология: tec075 (MarM-247 investment casting + HIP).
Материал: [mat055](../../реальные_данные/материалы/mat055.md) — MarM-247 Ni-superalloy.

## Принцип работы

**Investment casting + HIP** — двухэтапный процесс:

### Этап 1: Investment Casting (Lost-Wax)
1. Wax pattern создаётся по 3D-модели hot head
2. Wax pattern окунается в ceramic slurry (4-6 слоёв)
3. Ceramic shell dried, wax melted out (lost-wax)
4. MarM-247 melted в vacuum induction furnace (1500°C, 0.01 Pa vacuum)
5. Заливка в ceramic shell
6. Cooling ~6h, ceramic shell removed

### Этап 2: HIP (Hot Isostatic Pressing)
1. Заготовка помещается в HIP vessel
2. Ar gas pressure 103 MPa, температура 1185°C, длительность 4h
3. Porosity eliminated (vacuum pores collapse)
4. UTS improvement +5-10%

### Этап 3: Heat Treatment
1. Solution treatment: 1080°C / 4h / air cool
2. Aging: 870°C / 24h / air cool (γ' precipitate)
3. Final hardness ~370 HV

## Технические характеристики

| Параметр | Значение | Единица | Источник |
|---|---|---|---|
| Temperature casting | 1500 | °C | TMS 1984 |
| Vacuum level | 0.01 | Pa | ASM |
| HIP temperature | 1185 | °C | TMS 1984 |
| HIP pressure | 103 | MPa | TMS 1984 |
| HIP duration | 4 | hours | TMS 1984 |
| Surface roughness | 3.2 | µm Ra | Standard |
| Tolerance | ±0.1 | mm | Standard |
| UTS improvement after HIP | +8 | % | ASM |
| Final porosity | 0.05 | % | ASM |
| Yield per pour | 95 | % | Industrial |
| Process time | 24-30 | hours | Estimate |

## Сравнение с заменённым Ta-10W forging + EDM (v2)

| Параметр | Ta-10W forging + EDM (v2) | MarM-247 casting + HIP (v3) | Изменение |
|---|---|---|---|
| Process complexity | High (forging + EDM) | Medium (single pour) | Упрощение |
| Material utilisation | 50% (EDM waste) | **95%** (net shape casting) | +45% |
| UTS after process | 800 MPa | 700 MPa | −13% |
| Porosity | <0.01% (forged) | 0.05% (cast+HIP) | +0.04% |
| Process time | 60+ hours | 24-30 hours | −50% |
| Cost per part | ~$2000 | ~$500 | **−75%** |
| Complexity of geometry | Limited (forging constraint) | **Unlimited** (casting) | + значительное |

**Вывод:** Investment casting + HIP для MarM-247 — ИИ-выбор, обеспечивающий **лучший баланс cost/time/complexity** для Stirling v3 hot head при сохранении 120,000h creep rupture life при 850°C.

## Технологии производства

1. **Wax pattern injection** — aluminum die, 60°C wax
2. **Ceramic shell building** — 4-6 layers colloidal silica + zircon flour
3. **Dewaxing** — autoclave 180°C, 7 bar
4. **Burnout** — 1000°C, 4h
5. **Vacuum induction melting** — MarM-247 charge, 1500°C, 0.01 Pa
6. **Pouring** — gravity, ceramic shell preheat 1100°C
7. **Cooling** — 6h, ambient
8. **Knockout** — ceramic shell removal
9. **HIP** — 1185°C / 103 MPa / 4h
10. **Heat treatment** — solution 1080°C + age 870°C
11. **Final machining** — diamond grinding, 3.2 µm Ra
12. **Inspection** — X-ray, dye penetrant, dimensional

## Применение

- **Stirling v3 Hot Head** (comp182, mat055, tec075) — основное применение
- Gas turbine blades (industrial)
- Aerospace turbine components
- Реальное применение: GE CF6, PW F100 turbine blades (similar process)

## Аналоги и заменители

| Технология | Cost | UTS improvement | Porosity | Применимость |
|---|---|---|---|---|
| **Investment casting + HIP (this)** | $500 | +8% | 0.05% | Stirling v3 hot head |
| Directional solidification (DS) | $1500 | +15% | 0.02% | Aerospace |
| Single crystal (SX) casting | $5000 | +25% | 0.01% | Aerospace premium |
| Powder metallurgy (PM) | $800 | +12% | 0.1% | Specialty |
| Forging + EDM (replaced v2) | $2000 | 0% | <0.01% | Stirling v2 hot head |

## Источники

[1] Alice v10.1 HTML 1-10.html — expert design v3 (ИИ-выбор investment casting + HIP для MarM-247 hot head). — 2026-10-22. T/dialog/2026-10-22/375.md.

[2] ASM International — Investment casting for Ni-superalloys. URL: https://www.asminternational.org/documents/10192/1849770/SPC13.pdf (дата обращения: 2026-10-28).

[3] Hot Isostatic Pressing — Wikipedia. URL: https://en.wikipedia.org/wiki/Hot_isostatic_pressing (дата обращения: 2026-10-28).

[4] TMS Superalloys 1984 — MarM-247 casting + HIP parameters. URL: https://www.tms.org/superalloys/10.7449/1984/Superalloys_1984_21_32.pdf (дата обращения: 2026-10-28).
