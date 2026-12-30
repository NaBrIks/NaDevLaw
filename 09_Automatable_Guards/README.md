# Домен 09: Автоматизируемые проверки (механические стражи)

Правила, которые нельзя доверять памяти LLM — они должны блокироваться автоматически в CI, pre-commit или при сборке.

Сами исполняемые скрипты лежат в [tools/](../tools/) (правило `APP-07`):
- [tools/check-project.py](../tools/check-project.py) — проверка любого целевого проекта по `@guard("ID")`.
- [tools/check-constitution.py](../tools/check-constitution.py) — самопроверка конституции `NaDevLaw` (чистота, лимит строк, пары `НЕЛЬЗЯ`/`НАДО` и синхронность ID с `@guard(...)`).

## Матрица: Правило → Механический страж

| Правило | Инструмент | Что блокируется |
|---|---|---|
| `CODE-03` (UTF-8 без BOM, CRLF в `.cmd`) | [.editorconfig](.editorconfig) + [check-project.py](../tools/check-project.py) | Неверная кодировка, `LF` в `.cmd`, отступы |
| `STACK-01` (`net11.0` без даунгрейда) | [Directory.Build.props.template](Directory.Build.props.template) + [check-project.py](../tools/check-project.py) | `net10.0` / `net9.0` / `net8.0` в новых `.csproj` |
| `STACK-02` (Blazor Server, запрет WASM) | [check-project.py](../tools/check-project.py) | `WebAssembly` / `AddInteractiveWebAssembly` |
| `STACK-03` / `DATA-05` (XPO, запрет EF Core) | [check-project.py](../tools/check-project.py) | `Microsoft.EntityFrameworkCore` |
| `QUAL-03` (запрет `NoWarn`) | [Directory.Build.props.template](Directory.Build.props.template) + [check-project.py](../tools/check-project.py) | `<NoWarn>` в `.csproj`/`.props` |
| `QUAL-01` (пустые `catch`) | [check-project.py](../tools/check-project.py) | `catch {}` и `except: pass` |
| `CODE-01` (1 класс на файл / лимит строк) | [check-project.py](../tools/check-project.py) | >1 публичного типа в `.cs`, файлы > 500 строк |
| `CTRL-04` (Tabler вместо UTF-символов) | [check-project.py](../tools/check-project.py) | `↓ → ✓ ✕ ⚠ ⓘ` и эмодзи в `.razor`/`.html` |
| `CTRL-01` (запрет toast/alert плашек) | [check-project.py](../tools/check-project.py) | `alert-danger`, `toast`, `snackbar`, `window.confirm(` |
| `CTRL-05` (нет `title` рядом с `data-tooltip`) | [check-project.py](../tools/check-project.py) | Двойной тултип `title="..."` + `data-tooltip="..."` |
| `RIB-02` (нет `repeat(4, max-content)` в Ribbon) | [check-project.py](../tools/check-project.py) | Переопределение авто-раскладки `NaWebUI.Ribbon` |
| `OPS-01` (запрет локального порта `443`) | [check-project.py](../tools/check-project.py) | `:443` в `launchSettings.json` |
| Чистота конституции `NaDevLaw` | [check-constitution.py](../tools/check-constitution.py) | `> 150` строк, нет `НЕЛЬЗЯ`/`НАДО`, `[Freq:]`, локальные пути (`C:\`/`D:\`), хосты, приватные имена и битые ID в `@guard(...)` |

## Быстрый запуск

```powershell
# Проверка чистоты универсальной конституции NaDevLaw:
python tools/check-constitution.py .

# Проверка любого целевого проекта перед коммитом/PR:
python <path-to-NaDevLaw>/tools/check-project.py <project-dir>
```
