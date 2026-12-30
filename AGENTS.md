# AGENTS.md — Подключение инженерной конституции `NaDevLaw`

Обязательный минимум для каждого ИИ-агента, работающего в этом репозитории или в проекте, подключившем `NaDevLaw`.

## Порядок чтения перед работой

1. Прочитай [00_CORE_INVARIANTS.md](00_CORE_INVARIANTS.md) — 18 обязательных инвариантов.
2. Определи затронутые домены и прочитай **только нужные** файлы по карте в [README.md](README.md):
   - Архитектура / модули / соседние контуры `App`, `Data`, `Temp` → [01_Architecture/](01_Architecture/README.md)
   - Код / файлы / кодировки / обработка ошибок → [02_Code_And_Quality/](02_Code_And_Quality/README.md)
   - Платформа / `.NET 11` / Blazor Server / Python / ML-CV-ONNX → [03_Tech_Stack/](03_Tech_Stack/README.md)
   - Любой UI, CSS, таблицы, просмотрщики, Avalonia, `NaWebUI` → [04_UI_And_UX/](04_UI_And_UX/README.md) (при старте нового UI-проекта скопировать `docs/ui-principles.md` из `NaWebUI` в `docs/ui-principles.md` проекта!)
   - Процесс работы / Git / проверка / границы задачи → [05_Agent_Workflow_And_Gates/](05_Agent_Workflow_And_Gates/README.md)
   - Деплой / IIS / порты / Docker / SSH → [06_Infra_Deploy_And_Ops/](06_Infra_Deploy_And_Ops/README.md)
   - ESP32 / Android / USB / CAD → [07_Hardware_Embedded_And_CAD/](07_Hardware_Embedded_And_CAD/README.md)
   - БД / XPO / XAF Security / SQL → [08_Data_SQL_And_XPO/](08_Data_SQL_And_XPO/README.md)
3. Если в окружении подключён локальный профиль рабочей станции (`NaDevLaw.Local/AGENTS.md`), прочитай его поверх этой конституции для конкретных путей, портов, устройств и хостов.

## Правила сопровождения `NaDevLaw`

- Это **обобщённая конституция**, а не заметки для одной машины: запрещены абсолютные локальные пути, имена внутренних серверов, серийники устройств, адреса внутренних хостов, одноразовые доменные правила и теги `[Freq: ...]`.
- Нормативный язык `NaDevLaw` — русский (единственный источник правды). Полный перевод правил на английский не ведётся; на английском оформляется только перевод самого `README.md` в нижней части файла.
- Лимит длины каждого файла правил (`00_*.md`, `01_..08_/*.md`): **≤ 150 строк**. Разрастается — дроби на подфайлы.
- Каждое правило содержит короткую проверяемую формулировку и пару **НЕЛЬЗЯ / НАДО**.
- Перед завершением правок прогонять `python 09_Automatable_Guards/check-standards.py --mode standards .`.
