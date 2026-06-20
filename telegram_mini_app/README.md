# Telegram Username Searcher Mini App

This is a Telegram Mini App built with FastAPI (backend), Aiogram 3 (bot), and SQLite.

## Project Structure
- `bot.py`: Aiogram bot to launch the Mini App.
- `app.py`: FastAPI backend serving the Mini App and API.
- `database/`: Database models and manager.
- `static/`: CSS and JS files for the frontend.
- `templates/`: HTML templates.
- `search_logic.py`: Mocked search logic for usernames.

## Setup
1. Install dependencies: `pip install -r requirements.txt`
2. Set environment variables in `.env`:
   - `BOT_TOKEN`: Your Telegram bot token.
   - `WEBAPP_URL`: URL where the FastAPI app is hosted.
3. Run FastAPI: `uvicorn telegram_mini_app.app:app --host 0.0.0.0 --port 8000`
4. Run Bot: `python telegram_mini_app/bot.py`

## Features
- **Liquid-glass Design**: Black theme with translucent cards.
- **Status Tab**: Real-time (mocked) stats of the search engine.
- **Search Tab**: Search for 5-6 character usernames with a "terminal" log.
- **Menu Tab**: Mass search (Premium only) and search history.
- **Profile Tab**: User profile, stats, and referral system.
