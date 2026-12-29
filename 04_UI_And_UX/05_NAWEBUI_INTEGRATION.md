# 05. Единая библиотека UI: `NaWebUI`

Каноническая реализация промышленного UI для `.NET 11` Blazor Interactive Server и автономных HTML/CSS/ESM-интерфейсов.

## Точки подключения

- **Репозиторий:** `https://github.com/NaBrIks/NaWebUI` *(конкретные локальные пути и фид задаются в `NaDevLaw.Local`)*
- **Индекс API для ИИ-агентов:** `docs/llms.txt` и `docs/ARCHITECTURE.md` внутри `NaWebUI`
- **Эталон UI-принципов для копирования в проект:** `docs/ui-principles.md` внутри `NaWebUI`
- **Живые витрины и шпаргалка жестов:** `samples/NaWebUI.Gallery` (Blazor Server) и `samples/NaWebUI.ControllerDemo` (чистый HTML/CSS/ESM)
- **Упаковка в локальный NuGet:** `tools/Publish-Local.ps1`

## Состав пакетов и ядра

| Пакет / каталог | Назначение |
|---|---|
| `core/` | 4 CSS-слоя (`--na-*`, 14 тем, 3 плотности, 5-токенные статусы), Tabler Icons + zero-dep `na-*.mjs` для чистого HTML/JS и встроенных HTTP-контроллеров |
| `NaWebUI.Core` | `NaAppearanceState`, 14 тем (`NaThemeCatalog`), `<NaAppearanceMenu />`, `<NaConfirmDialog />` (`NaConfirmService`), `<NaNotificationSlot />` |
| `NaWebUI.Tooltip` | `<NaTooltipHost />` (`data-tooltip`, отступ >= `32px`, `popover="manual"`, HTTP-safe) |
| `NaWebUI.Shell` | Направление A: `<NaAppShell />` (`100dvh`, левое дерево `210px ↔ 48px`, `Settings` за чертой) |
| `NaWebUI.Ribbon` | Направление B: `<NaRibbon />` (`RibbonDocument`, `Start`/`End` вкладки, `HeaderContent`, `--na-rk-panel-size`, ПКМ / `Shift+F10`) |
| `NaWebUI.Table` | `<NaDataTable<TItem> />`, `<NaActionGrid />`, `<NaResolutionCell />` (1 строка, двухрежимный `Shift`-ресайз колонок, `fitColumns`, `localStorage`) |
| `NaWebUI.ImageViewer` | `<NaImageViewer />` / `<NaImageViewerDialog />` (сгруппированная галерея, 5 режимов A/B сравнения, синхронизация с `Shift`-подгонкой, ROI) |
| `NaWebUI.Timeline` | `<NaTimeline />` (многодорожечный Canvas-таймлайн, `EventIndex`, `RangeNavigator`) |
| `NaWebUI.Graph` | `<NaGraph />` (интерактивный SVG-граф без бандлера, 5 раскладок, области Чайкина; для тяжёлых графов с физикой на сотни/тысячи узлов — `STACK-13` WebGL `Sigma.js`) |
| `NaWebUI.Guide` | `<NaGuide />` (`NaGuideDocument`, `NaGuideValidator`, `Swimlanes` / `Orbit`, двухслойный HTML Grid + SVG-стрелки, палитра `na-diagram-palette.css` 16×3 `color-mix`, «ползучая зебра», правый инспектор) — [06_INTERACTIVE_HELP_GUIDES.md](06_INTERACTIVE_HELP_GUIDES.md) |

## Правила подключения и развития

### NAUI-01: Подключать `NaWebUI` через NuGet (`PackageReference`), без копипаста исходников
Не вендорь копии общих контролов/таблиц/лент и не ставь прямые `ProjectReference` в соседние репозитории. Подключай пакеты `NaWebUI.*` из настроенного NuGet-источника.
- **НЕЛЬЗЯ:** Скопировать `NaRibbon.razor` или `na-table.mjs` внутрь прикладного проекта или добавить `<ProjectReference Include="..\NaWebUI\..." />`.
- **НАДО:** Указать `<PackageReference Include="NaWebUI.Table" Version="..." />` (и нужные пакеты оболочки) из `NuGet.Config`.

### NAUI-02: Дорабатывать общие контролы централизованно в `NaWebUI`
При баге или нехватке возможности в общем компоненте правь основной репозиторий `NaWebUI` и публикуй новую версию пакета, а не плоди локальные обходы и форки.
- **НЕЛЬЗЯ:** Дописать локальный CSS-патч поверх `.na-dt-*` / `.na-rk-*` или форкнуть компонент прямо в прикладном приложении.
- **НАДО:** Внести общее улучшение в `NaWebUI`, перепаковать пакет и обновить версию у потребителя.

### NAUI-03: Строить стили на 4-слойных токенах `--na-*` и 5-токенных статусах
В новых и мигрируемых проектах используй токены `--na-*` (включая пятёрку `--na-<status>-fg / -bg-subtle / -border-subtle / -solid / -on-solid` для `info`, `success`, `warning`, `danger`, `neutral`), не плоди старые префиксы `--lu-*` / `--rk-*` и хардкод цветов.
- **НЕЛЬЗЯ:** `<div style="color:#ff5555; border:1px solid #ff5555">` или новые CSS-правила на устаревших `--lu-*` / `--rk-*`.
- **НАДО:** Опираться на `var(--na-danger-fg)`, `var(--na-danger-bg-subtle)`, `var(--na-danger-border-subtle)` и слои `na-semantic.css`.

### NAUI-04: Использовать ядро `core/` для автономных HTML/JS и embedded HTTP-интерфейсов
Для веб-интерфейсов контроллеров без Blazor, сборщика и HTTPS подключай эталонные `core/css/na-*.css` и `core/js/na-*.mjs` из `NaWebUI/core/`.
- **НЕЛЬЗЯ:** Писать отдельный клон тултипа с `crypto.randomUUID()` или дублировать тему/стили вручную в прошивке.
- **НАДО:** Брать HTTP-safe ES-модули и CSS напрямую из `core/` (с `createNaId()` и едиными токенами).

### NAUI-05: Читать `docs/llms.txt` и держать коммерческие адаптеры отдельно
Перед использованием компонентов сверяй API по `XML-docs`, `README.md` пакета и `docs/llms.txt` из `NaWebUI`; при старте нового UI копируй `docs/ui-principles.md` в `docs/ui-principles.md` проекта. Обёртки над коммерческим `DevExpress` (`DxGrid`/XAF) держи только в отдельном приватном репозитории.
- **НЕЛЬЗЯ:** Угадывать параметры компонентов по памяти или тянуть ссылки на `DevExpress.*` в публичный репозиторий `NaWebUI`.
- **НАДО:** Проверить контракт по `docs/llms.txt` / `XML-docs`, а коммерческие адаптеры изолировать в приватном контуре.
