# Домен 09: Автоматизируемые проверки (механические стражи)

Правила, которые нельзя доверять памяти LLM — они должны блокироваться автоматически в CI, pre-commit или при сборке.

## Матрица: Правило → Механический страж

| Правило | Инструмент | Что блокируется |
|---|---|---|
| `CODE-03` (UTF-8 без BOM, CRLF в `.cmd`) | [.editorconfig](.editorconfig) | Неверная кодировка, `LF` в `.cmd`, отступы |
| `STACK-01` (`net11.0` без даунгрейда) | [Directory.Build.props.template](Directory.Build.props.template) + [check-standards.py](check-standards.py) | `net10.0` / `net9.0` / `net8.0` в новых `.csproj` |
| `STACK-02` (Blazor Server, запрет WASM) | [check-standards.py](check-standards.py) | `WebAssembly` / `AddInteractiveWebAssembly` |
| `STACK-03` / `DATA-05` (XPO, запрет EF Core) | [check-standards.py](check-standards.py) | `Microsoft.EntityFrameworkCore` |
| `QUAL-03` (запрет `NoWarn`) | [Directory.Build.props.template](Directory.Build.props.template) + [check-standards.py](check-standards.py) | `<NoWarn>` в `.csproj`/`.props` |
| `QUAL-01` (пустые `catch`) | [check-standards.py](check-standards.py) | `catch {}` и `except: pass` |
| `CODE-01` (1 класс на файл / лимит строк) | [check-standards.py](check-standards.py) | >1 публичного типа в `.cs`, файлы > 500 строк |
| `CTRL-04` (Tabler вместо UTF-символов) | [check-standards.py](check-standards.py) | `↓ → ✓ ✕ ⚠ ⓘ` и эмодзи в `.razor`/`.html` |
| `CTRL-01` (запрет toast/alert плашек) | [check-standards.py](check-standards.py) | `alert-danger`, `toast`, `snackbar`, `window.confirm(` |
| `CTRL-05` (нет `title` рядом с `data-tooltip`) | [check-standards.py](check-standards.py) | Двойной тултип `title="..."` + `data-tooltip="..."` |
| `RIB-02` (нет `repeat(4, max-content)` в Ribbon) | [check-standards.py](check-standards.py) | Переопределение авто-раскладки `NaWebUI.Ribbon` |
| `OPS-01` (запрет локального порта `443`) | [check-standards.py](check-standards.py) | `:443` в `launchSettings.json` |
| Чистота конституции `NaDevLaw` | [check-standards.py](check-standards.py) | `> 150` строк, нет `НЕЛЬЗЯ`/`НАДО`, `[Freq:]`, локальные пути (`C:\`/`D:\`), хосты и приватные имена |

## Быстрый запуск

```powershell
# Проверка чистоты универсальной конституции NaDevLaw:
python 09_Automatable_Guards/check-standards.py --mode standards .

# Проверка любого целевого проекта перед коммитом/PR:
python <path-to-NaDevLaw>/09_Automatable_Guards/check-standards.py --mode project <project-dir>
```
