
# SixLakes Bot (demo)
Telegram‑бот (aiogram v3) для природной территории «Шесть озёр». Неофициальный учебный проект.

## Быстрый деплой без локального Python
### Railway
1. Создай бота у @BotFather и скопируй токен.
2. Залей этот репозиторий в GitHub.
3. В Railway: New Project → Deploy from GitHub → выбери репо.
4. Variables: добавь `BOT_TOKEN` (значение из BotFather). Нажми Deploy.
5. В Telegram: открой своего бота и напиши /start.

### Render
1. New → Background Worker → подключи GitHub-репо.
2. Start Command: `python -m app.main`
3. Environment → добавь `BOT_TOKEN`.
4. Deploy.

### Replit (демо, может засыпать)
1. Импортируй GitHub‑репо в Replit.
2. Добавь Secret `BOT_TOKEN`.
3. Run.

## Локальные данные
Редактируй тексты и настройки в `data/*.json|md`. Картинки клади в `data/images/` — бот отправит фото, если оно существует.
