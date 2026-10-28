# Каталог скриптов SKYNET v4.1

| Скрипт | Роль | Статус |
|---|---|---|
| `pipeline.py` | ЕДИНСТВЕННЫЙ оркестратор (8 фаз) | ✅ создан |
| `pre-commit-hook.py` | 10 базовых проверок (§13.1) | ✅ создан |
| `migrate_from_T.py` | Миграция данных из T | ⏳ TODO |
| `decompose_T_components.py` | Декомпозиция comp002/comp011/comp021 | ⏳ TODO |
| `apply_weakest_link.py` | Восходящее наследование | ⏳ TODO |
| `apply_field_inheritance.py` | 17+ полей наследование | ⏳ TODO |
| `verify_models.py` | Веб-верификация моделей | ⏳ TODO |
| `compute_model_parameters.py` | Расчёт масса/энергия/тепло | ⏳ TODO |
| `update_readme.py` | Авто-обновление README | ⏳ TODO |
| `update_indexes.py` | Авто-обновление INDEX | ⏳ TODO |
| `capture_dialog.py` | Захват диалога (встроен в pipeline.py) | ✅ встроен |

## Правила (Принцип P012)
- ЕДИНЫЙ pipeline.py — все остальные pipeline-скрипты УДАЛИТЬ
- Подскрипты вызываются ТОЛЬКО из pipeline.py
- Точка входа: `python3 pipeline.py --message "<текст>"`
