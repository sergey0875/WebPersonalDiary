# WebPersonalDiary

Веб-приложение личного дневника и публичного блога на **Django** и **PostgreSQL**. Позволяет пользователям вести приватные заметки, публиковать записи в общую ленту, оставлять комментарии и управлять своим профилем.

---

## Архитектура представлений (Views)

### Приложение `diary` (Дневник, лента и комментарии)
* **`EntryListView`** (`diary/base.html`) — главная страница личного дневника; отображает записи только текущего авторизованного пользователя, отсортированные по дате создания.
* **`EntryCreateView`** (`diary/entry_list.html`) — создание новой записи (`title`, `content`, `category`, `mood`, `is_public`) с автоматической привязкой к текущему пользователю (`LoginRequiredMixin`).
* **`EntryDetailView`** (`diary/entry_detail.html`) — детальный просмотр собственной записи.
* **`EntryUpdateView`** — редактирование записи с проверкой владельца (`LoginRequiredMixin`, `IsOwnerMixin`).
* **`EntryDeleteView`** — удаление записи владельцем (`IsOwnerMixin`).
* **`PublicFeedListView`** (`diary/public_feed.html`) — общая лента опубликованных записей (`is_public=True`) с пагинацией по 10 записей и списком категорий.
* **`PublicDetailFeed`** (`diary/public_detail.html`) — публичный просмотр записи с автоматическим увеличением счётчика просмотров (`views_count`) и выводом списка комментариев.
* **`unpublish_entry`** (`@login_required`, `@require_POST`) — снятие записи с публикации (`is_public = False`). Доступно автору записи, участникам группы `Moderators` или суперпользователю.
* **`CommentCreateView`** — добавление комментария к публичной записи с возвратом на страницу статьи (`diary:public_detail`).
* **`CommentDeleteView`** (`diary/comment_confirm_delete.html`) — удаление комментария автором или пользователем с правом `diary.delete_comment`.

### Приложение `users` (Пользователи и профиль)
* **Регистрация (`CustomUserCreationForm`)** — регистрация пользователя по `email`, `username`, имени, фамилии и номеру телефона (`number`) с валидацией цифр.
* **Вход и выход (`LoginView` / `LogoutView`)** — авторизация по `email`.
* **`UserUpdateView`** (`users/customuser_form.html`) — редактирование профиля текущего авторизованного пользователя (`UserProfileForm`, выбор объекта через `self.request.user`, загрузка аватара `photo`).

---

## Технологический стек

* **Backend**: Python 3.14, Django
* **База данных**: PostgreSQL 16
* **Frontend**: HTML5, Bootstrap 5
* **Инфраструктура и зависимости**: Docker, Docker Compose, Poetry

---

## Быстрый запуск через Docker Compose

### 1. Клонирование репозитория
```bash
git clone https://github.com/sergey0875/WebPersonalDiary.git
cd WebPersonalDiary
```

### 2. Настройка переменных окружения
Создайте файл `.env` в корневой директории проекта:

```env
SECRET_KEY=ваш_секретный_ключ
DEBUG=True

POSTGRES_DB=diary_db
POSTGRES_USER=diary_user
POSTGRES_PASSWORD=ваш_пароль_без_символа_доллара
POSTGRES_HOST=db
PORT=5432
```

### 3. Сборка и запуск контейнеров
```bash
docker compose up --build -d
```
При запуске контейнера `backend` автоматически выполняются миграции (`migrate`), сбор статики (`collectstatic`) и запуск сервера на `0.0.0.0:8000`.

Приложение будет доступно по адресу: **http://localhost:8000/**

### 4. Создание администратора
```bash
docker compose exec backend python manage.py createsuperuser
```

---

## Настройка прав модератора

1. Откройте панель администратора: **http://localhost:8000/admin/**.
2. В разделе **Группы (Groups)** создайте группу **`Moderators`**.
3. Добавьте группе права:
   * `diary | entry | Can delete entry` (для отображения кнопки снятия с публикации);
   * `diary | comment | Can delete comment` (для удаления комментариев).
4. Назначьте группу `Moderators` нужным пользователям.

---

## Структура проекта

```text
WebPersonalDiary/
├── config/             # Настройки проекта (settings, urls, wsgi)
├── diary/              # Приложение дневника (views, models, permissions, templates)
├── users/              # Приложение пользователей (forms, views, models, templates)
├── static/             # Статические файлы (Bootstrap CSS/JS)
├── media/              # Загружаемые изображения записей и аватары пользователей
├── Dockerfile          # Сборка образа backend
├── docker-compose.yml  # Оркестрация сервисов backend и db (PostgreSQL 16)
├── pyproject.toml      # Зависимости Poetry
└── README.md           # Документация проекта
```
