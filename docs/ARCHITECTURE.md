# DockerKub: архитектура экспериментального гибрида

## Идея / инженерный юмор
«Удушаем Kubernetes: управляющему контейнеру 512 MiB RAM, 1 CPU и 2 GiB диска, а всё полезное оставляем приложению». Цель — изучить, что действительно необходимо для управления Pod, и сравнить с обычным Kubernetes. Kubernetes API и CRI — разные слои, а kubectl сам по себе ничего не запускает.

## Топология желаемой версии
- Docker №1: kubectl, компактный kube-API-совместимый frontend, state reconciliation, UI/API. Его бюджет — всего 512 MiB / 1 CPU / 2 GiB writable disk. Возможны разделение на сервисы внутри общего ограничения или единый процесс.
- Docker №2: nested Podman; 3 Pod (или native Podman на отдельном Linux узле).
- Docker №3: nested Podman; 3 Pod (или native Podman).
- Docker №2/#3 и любые bare-metal исполнители должны иметь явный runtime adapter; возможность podman kube play не делает Podman Kubernetes API server.
- Раздельные VLAN, service mesh, RBAC, Helm, etcd, ingress, GitOps не обязательны в эксперименте. Локальная доверенная сеть; не публиковать privileged runtime API в интернет.

## Pod-план, не запущен
Docker №2: Pod 1 — 1С сервер/служебная проверка платформы (состав зависит от выбранной архитектуры 1С); Pod 2 — Redis; Pod 3 — тестовый API/прокси публикации.
Docker №3: Pod 4 — экспериментальный клиент/публикация 1С; Pod 5 — кэш-сервис демонстрации; Pod 6 — тест нагрузки и диагностика.
Точная топология 1С зависит от редакции Linux/Windows дистрибутива, клиентских лицензий, наличия кластера сервера 1С и предпочтения файловой или клиент-серверной базы; не смешивать файловую базу и рабочий сервер 1С как гарантированно совместимую конфигурацию. При файловом режиме нужен корректный доступ единственного процесса, постоянное хранилище, резервное копирование и контроль блокировок.

## Слои к реализации
1. Manifest parsing: ограниченные Pod manifests.
2. API discovery и versioned resources endpoints для kubectl.
3. Storage: SQLite desired/actual states.
4. Scheduler: 2 фиксированных runtime узла; 3 Pod на каждый по сценарию.
5. Node agent: Podman socket через local adapter в доверенной сети; не exposing privileged socket.
6. Reconciler: diff desired/actual, рестарты, terminate.
7. Exec/logs streaming, events, kubectl UX.
8. Web UI и файловая публикация 1С через HTTP reverse proxy после локальной установки.
9. Отказы: restart agent/control; сохранение состояния.

## Прототип в репозитории
control/app.py: FastAPI /api/health, /api/status, /api/jobs (создаёт только план, не pod).
web/: простая одностраничная панель без фреймворков.
deploy/compose.yaml: два небольших контейнера dashboard/backend. Это техническая промежуточная сборка и не финальный Docker №1. Максимальные лимиты RAM 384 + 96 MiB, CPU 0.7+0.2. Linux/docker overhead сюда не входит.
1С installation: внешняя, ручная, по документации производителя; юридически чистые дистрибутивы и лицензии.

## Что НЕ обещаем
Не настоящий Kubernetes control-plane до реализации API/CRI adapter. Не подтверждён расход 512 MiB, пока нет тестов на хосте. Не обещаем ускорение 1С от Redis. Не обещаем запустить файловую 1С как серверный кластер без соответствующей версии/режима.
