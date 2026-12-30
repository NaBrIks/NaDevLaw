# NaDevLaw — Инженерная конституция разработки

> **English summary:** Practical engineering constitution and mechanical checks for developers and AI agents: 18 core invariants (`00_CORE_INVARIANTS.md`), 8 domain rulebooks (`01_..08_`), and automated validation (`09_Automatable_Guards/check-standards.py`).
> **Authoritative language: Russian.** This repository is an intentional single-file `README.md` exception: the rules text itself is the product, so it is maintained strictly in Russian as the single source of truth; AI agents consume it directly without duplicate translations.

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
| [09_Automatable_Guards/](09_Automatable_Guards/README.md) | Подключение CI, `.editorconfig`, проверка проектов | `.editorconfig`, `Directory.Build.props.template`, `check-standards.py` |

## Подключение к новому проекту

1. Подключи [AGENTS.md](AGENTS.md) и [00_CORE_INVARIANTS.md](00_CORE_INVARIANTS.md) в инструкциях проекта (или глобальном профиле агента).
2. Для любого нового UI подключи пакеты `NaWebUI.*` из настроенного NuGet-источника и скопируй полный `docs/ui-principles.md` из `NaWebUI` в `docs/ui-principles.md` самого проекта.
3. Подключи механические проверки из [09_Automatable_Guards/](09_Automatable_Guards/README.md).
4. Локальные пути, порты и хосты держи отдельно в `NaDevLaw.Local` — никогда не переноси их сюда.

## Лицензия

[MIT](LICENSE)
