# 🚀 Telegram Translator Bot

## Description

Telegram Translator Bot is a chatbot developed with Python and Django.

The bot translates user messages into selected languages using Telegram Bot API and Google Translator API.

The project also includes a modern admin dashboard, custom Django panel and SQLite database for storing translation history.

---

## ⚡ Features

- Telegram chatbot
- Real-time message translation
- Multiple language support
- Language selection menu
- FAQ system
- Modern admin dashboard
- Dark UI interface
- SQLite database
- Translation history storage
- User activity monitoring

---

## 🛠 Technologies

- Python
- Django
- Telegram Bot API
- HTML/CSS
- deep-translator


---

## 🌍 Supported Languages

- English 🇺🇸
- Russian 🇷🇺
- Kazakh 🇰🇿
- German 🇩🇪
- French 🇫🇷
- Spanish 🇪🇸
- Chinese 🇨🇳

---

## 📂 Project Structure


MY_BOT_PROJECT/
│
├── bot_app/
├── my_bot_project/
├── templates/
├── screenshots/
├── .env
├── db.sqlite3
├── manage.py
├── README.md
├── requirements.txt
└── run_bot.py


---

## ⚙️ Installation

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## 🔐 Environment Variables

Create `.env` file:

```env
BOT_TOKEN=your_telegram_bot_token
```

---

## ▶️ Run Django Server

```bash
python manage.py runserver
```

Open admin panel:

```txt
http://127.0.0.1:8000/admin
```

---

## 🤖 Run Telegram Bot

```bash
python run_bot.py
```

---

## 📋 Commands

- `/start`
- `/settings`

---

## 📊 Dashboard

The project includes a modern dark admin dashboard for:

- translation monitoring
- user statistics
- system information
- activity tracking
- admin management

---

## 🗄 Database

SQLite database is used for storing:

- usernames
- user messages
- translated text
- translation history
- timestamps

---

## 📸 Screenshots

### Telegram Bot

![Telegram Bot](screenshots/telegram_bot.png.png)

---

### Admin Dashboard

![Dashboard](screenshots/admin_dashboard.png.png)

---

### User Queries

![Queries](screenshots/user_queries.png)
---

## 👨‍💻 Author

Aziz Sovet

---

## 📚 License

Educational project created for university practice and learning purposes.
