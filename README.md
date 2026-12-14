# Каталог бетонных смесей — лабораторная работа №4

## Юг Бетон — итоговый проект (ДЗ / ЛР8)

Учебный веб-сервис для просмотра, фильтрации и публикации каталога марок бетона. FastAPI, SQLAlchemy, PostgreSQL, MinIO, Redis (сессии), Docker Compose. Это справочный каталог, не калькулятор несущей способности балки.

- [Фронтенд React / Redux Toolkit, ветка Lab7](https://github.com/Egorizotov/concrete_beam_Calculation_strength_frontend/tree/Lab7)
- [GitHub Pages: гостевой режим с mock-данными](https://egorizotov.github.io/concrete_beam_Calculation_strength_frontend/)
- [Запуск с локальным API и HTTPS](https://github.com/Egorizotov/concrete_beam_Calculation_strength_frontend/blob/Lab7/LAB7.md)

### API

| Метод | URL | Назначение |
|---|---|---|
| GET | /api/beam-marks | Список; strength_min, strength_max |
| GET | /api/beam-marks/feed | Лента; beam_mark_id, next |
| GET | /api/beam-marks/draft | Черновик текущего пользователя |
| POST | /api/beam-marks | Создание; beam_mark_name, image, video (form-data) |
| PUT | /api/beam-marks/{beam_mark_id}/publish | Публикация; beam_mark_description, beam_mark_price, beam_mark_strength |
| DELETE | /api/beam-marks/{beam_mark_id} | Логическое удаление |
| POST | /api/beam-marks/{beam_mark_id}/like | value: 0 или 1 |
| POST | /api/users/register | user_username, user_email, user_password |
| POST | /api/users/login | user_username, user_password; cookie session_id |
| POST | /api/users/logout | Удаление сессии |

Таблицы: `beam_marks` (идентификатор, название, описание, статус, URL фото и видео, цена, прочность, даты, автор), `likes` (like_id, like_user_id, like_beam_mark_id), `users` (user_id, user_username, user_email, user_password). Точные поля и типы в `models/`, схемы ответов в `schemas/`, Swagger — /docs.

Учебная реализация: перед развёртыванием вне локального стенда необходимо безопасное хеширование паролей, проверка миграций и конфигурации безопасности. Схема исходной миграции требует дополнения user_password по инструкции LAB7.md.
