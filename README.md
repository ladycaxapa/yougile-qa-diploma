# Автоматизация тестирования веб-приложения YouGile

Дипломный проект по автоматизации UI- и API-тестирования системы управления проектами **YouGile** (`https://yougile.com`).

* **Итоговый отчет о тестировании (Yonote):** https://alena-alferova-skypro.yonote.ru/share/683e2395-13cb-4f56-a251-9a436ad5c789

## Стек технологий
* **Python 3.14**
* **Pytest** — фреймворк для запуска автотестов, маркеров и фикстур
* **Requests** — тестирование REST API v2
* **Selenium WebDriver** — UI-тестирование по паттерну Page Object Model (явные ожидания `WebDriverWait`)
* **Allure Framework** — формирование отчетов о прогоне тестов

## Структура проекта
* `pytest.ini` — конфигурация `pytest` и регистрация маркеров (`ui`, `api`)
* `config/settings.py` — конфигурация URL, таймаутов и чтение переменных окружения
* `api/yougile_api.py` — API-клиент для взаимодействия с эндпоинтами YouGile
* `pages/` — классы страниц по паттерну Page Object (`base_page.py`, `login_page.py`, `board_page.py`)
* `tests/conftest.py` — фикстуры `pytest` (инициализация API-клиента, очистка тестовых данных, запуск браузера)
* `tests/test_api.py` — 5 API-автотестов (позитивные и негативные проверки)
* `tests/test_ui.py` — 8 UI-автотестов (авторизация, загрузка рабочего пространства, переходы с главной страницы и по боковому меню, взаимодействие с проектом и доской, завершение сессии)

## Установка и запуск

1. Клонировать репозиторий и перейти в папку проекта:
   ```bash
   git clone https://github.com/ladycaxapa/yougile-qa-diploma
   cd yougile-qa-diploma
   ```

2. Установить зависимости:
   ```bash
   pip install -r requirements.txt
   ```

3. Создать файл `.env` на основе `.env.example` и указать свои учетные данные:
   ```env
   YOUGILE_BASE_URL=https://yougile.com
   YOUGILE_API_URL=https://yougile.com/api-v2
   YOUGILE_EMAIL=ваш_email
   YOUGILE_PASSWORD=ваш_пароль
   ```

## Режимы запуска тестов

* **Запуск всех автотестов (UI + API):**
  ```bash
  pytest
  ```

* **Запуск только UI-автотестов:**
  ```bash
  pytest -m "ui"
  ```

* **Запуск только API-автотестов:**
  ```bash
  pytest -m "api"
  ```

## Отчет Allure

1. Запустить все автотесты с сохранением результатов для Allure:
   ```bash
   pytest --alluredir=allure-results
   ```

2. Сформировать и открыть отчет Allure:
   ```bash
   allure serve allure-results
   ```