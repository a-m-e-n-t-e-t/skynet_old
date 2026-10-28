#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Миграция моделей из T/registries/models.json → skynet/фантастические_данные/<модель>.md
Согласно промпту v4.1 §12.4 (схема модели Skynet) и §17 Этап 1.
"""

import json
import re
from pathlib import Path

T_REPO = Path("/home/z/my-project/repos/T")
SKYNET = Path("/home/z/my-project/repos/skynet")
OUT_DIR = SKYNET / "фантастические_данные"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def slugify(name: str) -> str:
    """Преобразовать имя в безопасное имя файла (§15.1)."""
    s = name.lower()
    s = re.sub(r'[/\\:*?"<>|]', '_', s)
    s = re.sub(r'\s+', '_', s)
    s = re.sub(r'[^\wа-яё_-]', '', s, flags=re.UNICODE)
    return s[:80]


def extract_canon_power(model: dict) -> str:
    """Извлечь каноническое описание источника питания."""
    ps = model.get('power_source')
    if isinstance(ps, dict):
        return ps.get('canon', '') or str(ps.get('canon', ''))
    if isinstance(ps, str):
        return ps
    return ''


def extract_canon_actuators(model: dict) -> str:
    a = model.get('actuators')
    if isinstance(a, dict):
        return a.get('canon', '') or ''
    if isinstance(a, str):
        return a
    return ''


def extract_canon_field(model: dict, field: str) -> str:
    v = model.get(field)
    if isinstance(v, dict):
        return v.get('canon', '') or ''
    if isinstance(v, str):
        return v
    return ''


def extract_relations(model: dict) -> dict:
    """Извлечь отношения из identity_preservation_check и других полей."""
    return {
        'successor_of': None,
        'variation_of': None,
        'hybrid_of': [],
        'paradigm_shift_from': None,
    }


def extract_gабариты(model: dict) -> dict:
    """Извлечь КАНОНИЧЕСКИЕ габариты (только они допустимы по §12.4)."""
    specs = model.get('specs', {})
    if not isinstance(specs, dict):
        return {}
    dims = {}
    for key in ['Height', 'Mass', 'Length', 'Wingspan', 'Width', 'Height_cm', 'Mass_kg']:
        if key in specs:
            dims[key] = specs[key]
    return dims


def extract_sources(model: dict) -> list:
    """Извлечь web_sources."""
    ws = model.get('web_sources', [])
    if isinstance(ws, list):
        return ws[:10]
    return []


def build_markdown(model: dict) -> str:
    """Построить .md файл по схеме §12.4."""
    mid = model.get('id', 'unknown')
    name = model.get('name', mid)
    category = model.get('category', 'прочее')
    manufacturer = model.get('manufacturer', 'Скайнет')
    first_appearance = model.get('first_appearance', '')
    
    # Канонические поля (ТОЛЬКО для габаритов и описания)
    canon_power = extract_canon_power(model)
    canon_actuators = extract_canon_actuators(model)
    canon_cpu = extract_canon_field(model, 'cpu')
    canon_covering = extract_canon_field(model, 'covering')
    canon_armament = extract_canon_field(model, 'armament')
    canon_armor = extract_canon_field(model, 'armor')
    canon_chassis = extract_canon_field(model, 'chassis')
    canon_sensors = extract_canon_field(model, 'sensors')
    
    # Определить класс по id
    if mid.startswith('T-') and 'HK' not in mid:
        klass = 'терминатор'
    elif mid.startswith('HK'):
        klass = 'аэробот' if 'Воздуш' in name or 'Aerial' in mid else 'наземный_дрон'
    elif mid.startswith('Rev'):
        klass = 'терминатор'
    elif mid.startswith('GRACE'):
        klass = 'гибрид'
    elif mid.startswith('I-'):
        klass = 'ИИ-ядро'
    else:
        klass = 'прочее'
    
    # Габариты
    dims = extract_gабариты(model)
    
    # Источники
    sources = extract_sources(model)
    
    # Связи
    relations = extract_relations(model)
    
    # YAML front matter
    yaml = f"""---
id: skynet-{slugify(mid)}
тип: модель_skynet
класс: {klass}
категория: {category}
источник_происхождения: T-архив
функции: []
канон_источник: "{first_appearance}"
производитель: {manufacturer}
статус_реальности: canon
relations:
  successor_of: {relations['successor_of']}
  variation_of: {relations['variation_of']}
  hybrid_of: {relations['hybrid_of']}
  paradigm_shift_from: {relations['paradigm_shift_from']}
реализация_промышленная: []
реализация_ии: []
статус: извлечено
мигрировано_из: T/registries/models.json#{mid}
---

# {name}

## Описание
Модель Скайнет `{mid}`, категория «{category}». Производитель: {manufacturer}.
Первое появление: {first_appearance}.

## История появления
{first_appearance}

## Функции и назначение
[заполняется из канонических источников]

## Технические параметры из канона (ТОЛЬКО габариты)
"""
    
    if dims:
        yaml += "| Параметр | Значение |\n|---|---|\n"
        for k, v in dims.items():
            yaml += f"| {k} | {v} |\n"
    else:
        yaml += "_Габариты не указаны в источнике — требуют извлечения из HTML-концепций_\n"
    
    yaml += f"""
## Компоненты (канонические)

### Источник питания (канон)
{canon_power or '_не указан_'}

### Актуаторы (канон)
{canon_actuators or '_не указаны_'}

### CPU (канон)
{canon_cpu or '_не указан_'}

### Покрытие (канон)
{canon_covering or '_не указано_'}

### Вооружение (канон)
{canon_armament or '_не указано_'}

### Броня (канон)
{canon_armor or '_не указана_'}

### Каркас (канон)
{canon_chassis or '_не указан_'}

### Сенсоры (канон)
{canon_sensors or '_не указаны_'}

## Уязвимости
[заполняется из канонических источников]

## Связи с другими моделями
[заполняется после миграции всех моделей — использование model_relations.json]

## Источники
"""
    
    if sources:
        for i, src in enumerate(sources[:10], 1):
            if isinstance(src, dict):
                url = src.get('url', src.get('source_url', ''))
                title = src.get('title', src.get('name', ''))
                yaml += f"[{i}] {title}. URL: {url}\n"
            else:
                yaml += f"[{i}] {src}\n"
    else:
        yaml += "[1] T/registries/models.json (внутренний архив)\n"
    
    return yaml


def main():
    with open(T_REPO / 'registries' / 'models.json') as f:
        data = json.load(f)
    
    records = data.get('records', [])
    print(f"Миграция {len(records)} моделей из T → skynet/фантастические_данные/")
    
    created = 0
    skipped = 0
    for model in records:
        mid = model.get('id', '')
        if not mid:
            skipped += 1
            continue
        slug = slugify(mid)
        out_file = OUT_DIR / f"{slug}.md"
        
        # Прогноз-верификация (§3)
        if out_file.exists():
            skipped += 1
            continue
        
        content = build_markdown(model)
        out_file.write_text(content, encoding='utf-8')
        created += 1
    
    print(f"  Создано: {created}")
    print(f"  Пропущено (уже существует или нет id): {skipped}")
    return created


if __name__ == "__main__":
    main()
