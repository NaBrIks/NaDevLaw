# Домен 06: Инфраструктура, порты, IIS, Docker и деплой

Эксплуатационные ограничения для защиты соседних сайтов, дисков, сетей и боевых серверов.

## Файлы домена

- [01_PORTS_IIS_AND_SHARED_HOSTS.md](01_PORTS_IIS_AND_SHARED_HOSTS.md) — запрет локального `443`, сохранность общего IIS и SNI-привязок, бережная работа с локальными реестрами и `Watchdog`, защита `App_Data` и контроль места под бэкапы.
- [02_DOCKER_SERVERS_AND_SECURITY.md](02_DOCKER_SERVERS_AND_SECURITY.md) — подсети Docker (`bip` / `default-address-pools`), сверка живого SSH-хоста, запрет временных задач/`-EncodedCommand` на проде, Windows SSO по доменному HTTPS, скрытый запуск фона, уборка секретов из Git.
