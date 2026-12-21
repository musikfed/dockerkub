# DockerKub — MicroKube Hybrid LAB
Экспериментальная лаборатория, НЕ production Kubernetes.
Идея: kubectl в Docker №1, по три Pod в Docker №2 и №3 (или на bare-metal Linux). Без Helm, Istio, Rancher и других обязательных надстроек.

## Бюджет управления
1 vCPU, 512 MiB RAM, целевой лимит writable disk 2 GiB (дисковая квота зависит от host storage driver).
Оригинальный kubectl — Kubernetes API-клиент, а не управляющий сервер. Нужен минимальный совместимый API/контроллер и runtime adapter. Начальный каркас не заявляет полной kubectl-совместимости.

## Каталоги
control/ — FastAPI, статус, задания и будущий Kubernetes API adapter.
web/ — интерфейс статуса, web-страницы и ссылка на публикацию 1С.
deploy/ — compose и экспериментальные pod-манифесты.
one-c/ — инструкции по подключению внешнего дистрибутива и файловой базы 1С.
docs/ — архитектура, риски, дорожная карта, приёмка.

## Топология
Browser → Docker #1: web UI + control API + kubectl → API adapter → Podman node #2 (3 pods), Podman node #3 (3 pods).
Исполнители могут работать внутри Docker (nested Podman с требуемыми разрешениями) или нативно на хосте.

## 1С и Redis
Платформа 1С, лицензия, дистрибутив и файл 1Cv8.1CD НЕ входят в репозиторий. Владелец добавит установочные файлы при развёртывании. База хранится в постоянном volume. Redis не ускоряет встроенный кэш файловой 1С автоматически: это отдельное средство для пользовательских интеграций и эксперимента.

## Быстрый старт
docker compose -f deploy/compose.yaml up --build -d
Локально: http://127.0.0.1:8088/ . Запускается только рабочий прототип панели и backend, НЕ Kubernetes/1С.

См. docs/CHECKLIST.md и docs/ARCHITECTURE.md.