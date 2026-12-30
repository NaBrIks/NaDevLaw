# Домен 01: Архитектура, модульность и жизненный цикл приложений

Регламентирует границы модулей и библиотек, запрет режимов обратной совместимости и разделение соседних контуров `<Project>` и `<Project>.<Роль>` (`App / Data / Temp`).

## Файлы домена

- [01_MODULARITY_AND_CONTRACTS.md](01_MODULARITY_AND_CONTRACTS.md) — изоляция UI, доменная нейтральность общих ядер, отказ от оверинжиниринга, единый источник правды, стабильные ID, `Scoped`-сессии, узкие CLI/MCP, защита пользовательских данных, секреты вне ядра.
- [02_SINGLE_NOMINAL_MODE.md](02_SINGLE_NOMINAL_MODE.md) — единый штатный режим: запрет legacy-веток, тихих `fallback`, костылей совместимости и `Reward Hacking`.
- [03_DIRECTORY_LAYOUT_AND_LIFECYCLE.md](03_DIRECTORY_LAYOUT_AND_LIFECYCLE.md) — правило соседних контуров `<Project>` и `<Project>.<Роль>` (`App / Data / Temp / Local / AuditHistory`), единое внутреннее дерево Git-репозитория (`src / tests / docs / tools / samples`), жанры документации (`ADR_ / PLAN_ / IDEA_ / REVIEW_ / readme_ / agents/`), формат дат `YYYYMMDD`, `config.json`, запрет автосоздания пустых БД, `Data/**/readme.md`.
