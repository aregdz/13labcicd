# Лабораторная работа № 13 — Canary Deployment и Feature Toggles

**Выполнил:** Джараян Арег. **Вариант:** базовый № 4 — Kind + Nginx Ingress + Python (FastAPI), исходный canary-weight: 15%.

## Что делает проект

- Запускает в Kubernetes две копии стабильного приложения и одну копию canary-версии.
- Использует Nginx Ingress с аннотациями canary и canary-weight для распределения запросов.
- Проверяет распределение на 200 HTTP-запросах для каждого веса (15% и затем вручную 40%). Фактический процент может слегка отклоняться от заданного.
- Управляет новой функцией через Kubernetes ConfigMap: включает и выключает её без пересборки образа и без перезапуска контейнеров.
- Сохраняет журнал распределения трафика и состояние стенда в артефакте `canary-feature-toggles-report`.

## Основные файлы

- `app/main.py` — ответы `/`, `/health`, `/feature`.
- `k8s/apps.yaml` — Deployment для stable и canary, Service и ConfigMap.
- `k8s/ingress.yaml` — Nginx Ingress с canary-weight: 15%.
- `scripts/traffic.py` — подсчёт HTTP-запросов к двум версиям.
- `scripts/check_flag.py` — проверка переключения функции.
- `.github/workflows/canary.yml` — все этапы в GitHub Actions.

[Посмотреть выполнение GitHub Actions](https://github.com/aregdz/13labcicd/actions)

Тестовый кластер Kind создаётся на временной машине GitHub Actions и после работы удаляется. Публичный постоянный адрес сайта не предусмотрен.
