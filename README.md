# Барбершоп "Бруталь"

## Описание
Веб-приложение для барбершопа "Бруталь" 

## Технологии
- django (>=5.1.7,<6.0.0),
- python-dotenv (>=1.1.0,<2.0.0),
- pillow (>=11.2.1,<12.0.0),
- django-extensions (>=4.1,<5.0),
- python-telegram-bot (>=22.1,<23.0)

## Возможности
- Создание заявок на услуги и отправка уведомлений в Telegram
- Управление заявками
- Создание и управление услугами
- Создание и управление сотрудниками
- Создание отзывов и оценок на сотрудника и отправка уведомлений в Telegram
- Управление отзывами

## Установка и запуск
1. Клонируйте репозиторий:
```bash
git clone <url-репозитория>
```

2. Создайте и активируйте виртуальное окружение:
```bash
python -m venv venv
source venv/bin/activate # Linux/macOS
venv\Scripts\activate # Windows
```

3. Установите зависимости:
```bash
poetry install
```

4. Создайте файл .env на основе .env.example и заполните необходимые переменные:
- SECRET_KEY
- TELEGRAM_TOKEN
- TELEGRAM_CHAT_ID

5. Примените миграции:
```bash
python manage.py migrate
```

6. Запустите сервер:
```bash
python manage.py runserver
```
