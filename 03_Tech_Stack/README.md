# Домен 03: Технологический стек и чёрные списки

Обязательные платформенные решения владельца и список технологий, которые нельзя подключать без прямого запроса.

## Файлы домена

- [01_DOTNET_BLAZOR_AND_HOSTING.md](01_DOTNET_BLAZOR_AND_HOSTING.md) — `.NET 11` (`net11.0`), Blazor Interactive Server only (запрет WASM), XPO + headless XAF Security, единая версия DevExpress, проверка релизов и лицензий, `PackageReference`, чёрный список.
- [02_PYTHON_BAN_AND_NATIVE_STACKS.md](02_PYTHON_BAN_AND_NATIVE_STACKS.md) — запрет Python для сервисов/утилит/загрузчиков, запрет многослойных `ps1`-мостов, WebGL-графы (`Sigma.js` + `graphology`), серверная раскладка `/opt/dockers` и `/opt/<name>`.
- [03_ML_CV_ONNX_AND_VIDEO.md](03_ML_CV_ONNX_AND_VIDEO.md) — ONNX/TensorRT без тихого CPU-fallback и копий CPU↔GPU, честная геометрия YOLO/OBB, бенчмарки на живом потоке, неразрушающая обработка медиа.
