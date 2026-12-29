# Домен 04: Промышленный UI

**Главный принцип:** компактность и промышленность — ДА; попсовость, hero-блоки, плашки, toast и декоративные пустоты — НЕТ.

**Единая библиотека компонентов:** `NaWebUI` (`https://github.com/NaBrIks/NaWebUI`, индекс API: `docs/llms.txt`, эталон UI-принципов: `docs/ui-principles.md`, витрина: `samples/NaWebUI.Gallery`).

## Выбор направления UI

| Направление | Когда применять | Основа |
|---|---|---|
| **A. Classic Shell** (левое дерево + верхняя строка) | Базовые, админские, технические и мониторинговые системы с фиксированным деревом разделов/объектов | `NaWebUI.Shell` (`<NaAppShell />`) + [03_DIRECTION_A_CLASSIC_SHELL.md](03_DIRECTION_A_CLASSIC_SHELL.md) |
| **B. Ribbon** (верхняя командная лента без отдельной шапки и сайдбара) | Пользовательские, операционные и рабочие системы | `NaWebUI.Ribbon` (`<NaRibbon />`) + [04_DIRECTION_B_RIBBON_STANDARD.md](04_DIRECTION_B_RIBBON_STANDARD.md) |
| **Таблицы, тултипы, просмотрщики и pure-JS `core/`** | Сквозные компоненты для Blazor Server и автономных HTML/JS (ESP32 `NaWServer`) | `NaWebUI.Table`, `NaWebUI.Tooltip`, `NaWebUI.ImageViewer`, `NaWebUI.Timeline`, `NaWebUI.Graph`, `core/` → [05_NAWEBUI_INTEGRATION.md](05_NAWEBUI_INTEGRATION.md) |
| **Desktop (Avalonia)** | Локальные инженерные десктоп-инструменты | Правила Avalonia в [02_ZERO_SHIFT_ICONS_AND_CONTROLS.md](02_ZERO_SHIFT_ICONS_AND_CONTROLS.md) |
| **Интерактивные схемы-справки (Help Guides)** | Объяснение работы системы, ролей, маршрутов и автоматов вместо длинного текста | `NaWebUI.Guide` (`<NaGuide />`) + [06_INTERACTIVE_HELP_GUIDES.md](06_INTERACTIVE_HELP_GUIDES.md) |

## Файлы домена

- [01_CORE_UI_INVARIANTS.md](01_CORE_UI_INVARIANTS.md) — общие инварианты всех направлений: плотность без микрошрифтов, целостность обзора, однострочные таблицы без лишних сумм, выравнивание чисел/времени/кодеков/`X × Y`, токены `--na-*`, открытые кнопки вместо `<select>`, локализация.
- [02_ZERO_SHIFT_ICONS_AND_CONTROLS.md](02_ZERO_SHIFT_ICONS_AND_CONTROLS.md) — ноль плашек/toast/staging-bars, подтверждения в `<dialog>`, колонки действий CSS Grid, Tabler Icons/SVG вместо UTF, `data-tooltip` вместо `title`, значки и `ⓘ` без рамок, Avalonia `.axaml` и визуальная приёмка.
- [03_DIRECTION_A_CLASSIC_SHELL.md](03_DIRECTION_A_CLASSIC_SHELL.md) — классическая оболочка `NaWebUI.Shell`, единая кнопка «Кремовая · NANO», дерево с «Настройками» за чертой, 14 встроенных тем.
- [04_DIRECTION_B_RIBBON_STANDARD.md](04_DIRECTION_B_RIBBON_STANDARD.md) — стандарт Ribbon (`NaWebUI.Ribbon`), границы библиотеки, постоянная высота `--na-rk-panel-size`, отказ от дублирующего topbar, контекстные вкладки, запрет inline-input и донорских артефактов.
- [05_NAWEBUI_INTEGRATION.md](05_NAWEBUI_INTEGRATION.md) — подключение и развитие `NaWebUI`, состав пакетов и чистого `core/`, публикация в NuGet, разделение с приватными коммерческими адаптерами.
- [06_INTERACTIVE_HELP_GUIDES.md](06_INTERACTIVE_HELP_GUIDES.md) — интерактивные стенды-справки: правый инспектор, расширенная палитра `color-mix`, разделение топологии и путей по `id`, «ползучая зебра» (marching ants) и двухслойный HTML Grid + SVG.
