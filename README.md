# Credit Default Prediction Service

## Описание проекта

Данный проект реализует production-like сервис машинного обучения для прогнозирования дефолта клиентов по кредитным картам.

Цель проекта — продемонстрировать полный цикл внедрения ML-модели:

* обучение модели
* сохранение и загрузка
* развёртывание API
* контейнеризация (Docker)
* организация A/B-тестирования
* описание архитектуры и MLOps-подходов

Домен: **финансовый скоринг (credit risk)**

---

## Данные

Используется датасет:
**Default of Credit Card Clients (UCI ML Repository)**

Целевая переменная:

* `default.payment.next.month` (0/1)

Признаки включают:

* демографию клиента
* кредитный лимит
* историю платежей
* суммы задолженностей

---

## Модель

Используется модель:

* `RandomForestClassifier`

Метрики:

* F1-score
* Precision
* Recall

Модель сохраняется в файл:

```id="mdl1"
models/model.joblib
```

---

## Архитектура

### Выбранный подход: **монолит**

Причины:

* простой учебный проект
* минимальные накладные расходы
* быстрый запуск

### Когда нужны микросервисы:

* высокая нагрузка
* масштабирование
* разделение сервисов (инференс, логирование, фичи)

---

## API

### 1. Health check

```
GET /health
```

Ответ:

```json id="mdl2"
{
  "status": "ok"
}
```

---

### 2. Predict

```
POST /predict
```

#### Запрос:

```json id="mdl3"
{
  "features": [ ... 23 признака ... ]
}
```

#### Ответ:

```json id="mdl4"
{
  "prediction": 1,
  "probability": 0.82
}
```

---

## Инструкция по запуску

### 1. Установка зависимостей

```bash id="mdl5"
git clone https://github.com/KalmykovMikhailSergeevich/credit-default-ml.git
cd credit-default-ml

python -m venv venv
source .venv/bin/activate   # Linux 


pip install -r requirements.txt
```

---

### 2. Обучение модели

```bash id="mdl6"
python src/train.py
```

---

### 3. Запуск локально

```bash id="mdl7"
python app/api.py
```

Сервис:

```
http://localhost:5000
```

---

### 4. Docker

#### Сборка:

```bash id="mdl8"
docker build -t credit-ml .
```

#### Запуск:

```bash id="mdl9"
docker run -p 5000:5000 credit-ml
```

---

### 5. Docker Compose

```bash id="mdl10"
docker-compose up --build
```

---

## 📡 Примеры запросов

### Health

```bash id="mdl11"
curl http://localhost:5000/health
```

---

### Predict

```bash id="mdl12"
curl -X POST http://localhost:5000/predict \
-H "Content-Type: application/json" \
-d '{"features": [20000,2,2,1,24,-1,-1,0,0,0,0,3913,3102,689,0,0,0,0,689,0,0,0,0]}'
```

---

## Тестирование

Запуск тестов:

```bash id="mdl13"
pytest tests/
```

Покрытие:

* загрузка модели
* предсказание
* API эндпоинты

---

## Docker Hub

```
https://hub.docker.com/repository/docker/kalmykovmikhail/credit-ml
```

---

## Логирование

Формат логов:

```json id="mdl14"
{
  "timestamp": "...",
  "features": [...],
  "prediction": 1,
  "probability": 0.82
}
```

В production:

* ELK stack (Elasticsearch + Logstash + Kibana)

---

## MLOps концепты

### DVC

* контроль версий данных
* воспроизводимость экспериментов

### MLflow

* трекинг экспериментов
* сравнение моделей

---

## RabbitMQ (концепт)

Использование:

* асинхронные предсказания
* обработка батчей
* логирование

Архитектура:

```
API → очередь → worker → модель
```

---

## Бизнес-метрики

### 1. Ожидаемые потери

```
Loss = P(default) × credit_amount
```

---

### 2. Precision

* уменьшает выдачу кредитов дефолтным клиентам

---

## A/B тестирование

### Разделение:

* 50% → модель v1
* 50% → модель v2

---

### Метрики:

* основная: F1-score
* дополнительная: Recall

---

### Статистика:

* z-test
* доверительный интервал 95%

---

### Критерий успеха:

* улучшение F1
* Recall не хуже текущего

---

## Структура проекта

```
credit-default-ml/
│
├── src/
├── app/
├── models/
├── data/
├── tests/
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── README.md
├── ab_test.md
└── ARCHITECTURE.md

```

---

## Дополнительно

### ONNX

Модель можно конвертировать в ONNX для ускорения инференса.

### uWSGI + NGINX

* uWSGI — запускает Python-приложение
* NGINX — балансировка и проксирование

---

## Итог

Проект демонстрирует:

* полный ML pipeline
* production-like сервис
* контейнеризацию
* готовность к масштабированию

---

## Автор

Калмыков Михаил Сергеевич
