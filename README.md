# NaDevLaw — Инженерная конституция разработки

> Русский (канонический текст) · [English version below](#english)

Обобщённый свод обязательных архитектурных правил, ограничений, паттернов и механических проверок для людей и ИИ-агентов.

![NaDevLaw — порядок и механические проверки против Quick & Dirty](docs/images/nadevlaw-cover.jpg)

## Модель соседних контуров

Репозиторий следует правилу разделения `<Project>` и `<Project>.<Роль>`:
1. **`NaDevLaw`** *(этот репозиторий)* — универсальная конституция (одинакова на любой машине и в открытых проектах).
2. **`NaDevLaw.Local`** *(опциональный локальный слой окружения)* — параметры конкретной рабочей станции (локальные пути, порты, стенды).
3. **`NaDevLaw.AuditHistory`** *(внешний архив вне рабочего репозитория)* — исторические срезы аудитов переписок и скрипты ревизий.

## Карта доменов (что и когда обязан прочитать агент)

| Файл / папка | Когда читать | Содержание |
|---|---|---|
| [00_CORE_INVARIANTS.md](00_CORE_INVARIANTS.md) | **Всегда** перед стартом любой задачи | 18 обязательных инвариантов |
| [01_Architecture/](01_Architecture/README.md) | Проектирование, модули, структура данных и папок | Границы модулей, единый штатный режим, соседние контуры `App / Data / Temp` |
| [02_Code_And_Quality/](02_Code_And_Quality/README.md) | Написание и правка кода, конфигов, логов | 1 класс = 1 файл, UTF-8/CRLF, `fail-fast`, запрет моков и `NoWarn` |
| [03_Tech_Stack/](03_Tech_Stack/README.md) | Выбор стека, `.csproj`, пакеты, ML/CV/ONNX | `.NET 11`, Blazor Server only, лимиты Python, GPU/TensorRT, YOLO/OBB |
| [04_UI_And_UX/](04_UI_And_UX/README.md) | Любой UI, CSS, таблицы, графики, диалоги, Avalonia | Общие принципы, нулевой сдвиг и иконки, `NaWebUI` (`Shell`, `Ribbon`, `Table`, `Viewers`, `Guide`) |
| [05_Agent_Workflow_And_Gates/](05_Agent_Workflow_And_Gates/README.md) | Перед правками, коммитами, вопросами и проверками | Скоуп, границы проекта, Git, `Write/Edit`, живая приёмка |
| [06_Infra_Deploy_And_Ops/](06_Infra_Deploy_And_Ops/README.md) | Деплой, IIS, Kestrel, Docker, порты, SSH | Локальный запрет `443`, общий IIS/SNI, Docker `bip`, защита прода |
| [07_Hardware_Embedded_And_CAD/](07_Hardware_Embedded_And_CAD/README.md) | ESP32, Android/ADB, USB, CAD | MAC/чип до прошивки, `app/OTA`, эмулятор вместо телефона, USB-таблица, CAD/FDM |
| [08_Data_SQL_And_XPO/](08_Data_SQL_And_XPO/README.md) | Базы данных, XPO, XAF Security, SQL-запросы и доки | `*.XPO`, `Oid`, без JSON-свалок, XAF без AD-групп, смены и взвешенные `%` |
| [09_Automatable_Guards/](09_Automatable_Guards/README.md) | Подключение CI, `.editorconfig`, проверка проектов | `.editorconfig`, `Directory.Build.props.template`, `tools/check-project.py`, `tools/check-constitution.py` |

## Подключение к новому проекту

1. Подключи [AGENTS.md](AGENTS.md) и [00_CORE_INVARIANTS.md](00_CORE_INVARIANTS.md) в инструкциях проекта (или глобальном профиле агента).
2. Для любого нового UI подключи пакеты `NaWebUI.*` из настроенного NuGet-источника и скопируй полный `docs/ui-principles.md` из `NaWebUI` в `docs/ui-principles.md` самого проекта.
3. Подключи механические проверки из [09_Automatable_Guards/](09_Automatable_Guards/README.md).
4. Локальные пути, порты и хосты держи отдельно в `NaDevLaw.Local` — никогда не переноси их сюда.

## Лицензия

[MIT](LICENSE)

---

## English

A generalized set of mandatory architectural rules, constraints, patterns, and mechanical checks for developers and AI agents.

> **Authoritative language: Russian.** This repository is an intentional single-file `README.md` exception (without a separate `README.ru.md` or duplicate English rulebooks). Because the rules text itself is the product, all normative documents (`00_CORE_INVARIANTS.md`, `01_..08_`, `AGENTS.md`) are maintained strictly in Russian as the single source of truth; AI agents consume them directly.

### Sibling Contour Model

This repository follows the `<Project>` / `<Project>.<Role>` separation pattern:
1. **`NaDevLaw`** *(this repository)* — universal constitution (identical across machines and public projects).
2. **`NaDevLaw.Local`** *(optional local environment layer)* — machine-specific settings (local paths, ports, environments).
3. **`NaDevLaw.AuditHistory`** *(external archive outside the working repository)* — historical snapshots of conversation audits and revision scripts.

### Domain Map (What Agents Must Read and When)

| File / Folder | When to Read | Contents |
|---|---|---|
| [00_CORE_INVARIANTS.md](00_CORE_INVARIANTS.md) | **Always** before starting any task | 18 mandatory invariants |
| [01_Architecture/](01_Architecture/README.md) | Design, modules, data and directory layout | Module boundaries, single nominal mode, sibling contours `App / Data / Temp` |
| [02_Code_And_Quality/](02_Code_And_Quality/README.md) | Writing and editing code, configs, logs | 1 class = 1 file, UTF-8/CRLF, `fail-fast`, no mocks or `NoWarn` |
| [03_Tech_Stack/](03_Tech_Stack/README.md) | Stack selection, `.csproj`, packages, ML/CV/ONNX | `.NET 11`, Blazor Server only, Python limits, GPU/TensorRT, YOLO/OBB |
| [04_UI_And_UX/](04_UI_And_UX/README.md) | Any UI, CSS, tables, charts, dialogs, Avalonia | Core principles, zero layout shift and icons, `NaWebUI` (`Shell`, `Ribbon`, `Table`, `Viewers`, `Guide`) |
| [05_Agent_Workflow_And_Gates/](05_Agent_Workflow_And_Gates/README.md) | Before edits, commits, questions, and checks | Scope, project boundaries, Git, `Write/Edit`, live verification |
| [06_Infra_Deploy_And_Ops/](06_Infra_Deploy_And_Ops/README.md) | Deployment, IIS, Kestrel, Docker, ports, SSH | Local port `443` ban, shared IIS/SNI, Docker `bip`, production safety |
| [07_Hardware_Embedded_And_CAD/](07_Hardware_Embedded_And_CAD/README.md) | ESP32, Android/ADB, USB, CAD | Chip/MAC check before flashing, `app/OTA`, emulator instead of phone, USB table, CAD/FDM |
| [08_Data_SQL_And_XPO/](08_Data_SQL_And_XPO/README.md) | Databases, XPO, XAF Security, SQL queries and docs | `*.XPO`, `Oid`, no JSON dumps, XAF without AD groups, shifts and weighted `%` |
| [09_Automatable_Guards/](09_Automatable_Guards/README.md) | CI setup, `.editorconfig`, project checks | `.editorconfig`, `Directory.Build.props.template`, `tools/check-project.py`, `tools/check-constitution.py` |

### Adopting in a New Project

1. Reference [AGENTS.md](AGENTS.md) and [00_CORE_INVARIANTS.md](00_CORE_INVARIANTS.md) in the project instructions (or global agent profile).
2. For any new UI, reference the `NaWebUI.*` packages from your configured NuGet feed and copy the full `docs/ui-principles.md` from `NaWebUI` into the project's `docs/ui-principles.md`.
3. Enable the mechanical checks from [09_Automatable_Guards/](09_Automatable_Guards/README.md).
4. Keep local paths, ports, and hosts separate in `NaDevLaw.Local` — never move them into this repository.

### License

[MIT](LICENSE)
