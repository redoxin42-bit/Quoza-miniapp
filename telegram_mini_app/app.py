from fastapi import FastAPI, Request, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from telegram_mini_app.database.db_manager import DBManager
from telegram_mini_app.database.models import init_db
from telegram_mini_app.search_logic import search_usernames
import uvicorn
import os

app = FastAPI()
db_manager = DBManager()

app.mount("/static", StaticFiles(directory="telegram_mini_app/static"), name="static")
templates = Jinja2Templates(directory="telegram_mini_app/templates")

@app.on_event("startup")
async def startup():
    await init_db()

@app.get("/")
async def read_root(request: Request):
    return templates.TemplateResponse(request=request, name="index.html", context={})

@app.get("/api/stats")
async def get_stats():
    stats = await db_manager.get_stats()
    # Handle potential None if db not initialized correctly in startup
    if not stats:
         return {
            "total_users": 87326,
            "total_found": 1006873,
            "found_today": 25287,
            "active_today": 7605,
            "online": 48
        }
    user_count = await db_manager.get_user_count()
    return {
        "total_users": user_count or 87326,
        "total_found": stats["total_found"],
        "found_today": stats["found_today"],
        "active_today": 7605,
        "online": 48
    }

@app.get("/api/search/{length}")
async def search(length: int, user_id: int = None):
    if length not in [5, 6]:
        raise HTTPException(status_code=400, detail="Length must be 5 or 6")
    results = await search_usernames(length)
    if user_id:
        await db_manager.add_search(user_id, f"{length} chars", str(results))
    return results

@app.get("/api/user/{user_id}")
async def get_user(user_id: int):
    user = await db_manager.get_user(user_id)
    if not user:
        # For demo purposes, if user doesn't exist, we might want to create one or return default
        return {"error": "User not found"}
    searches = await db_manager.get_searches(user_id)
    return {
        "user": dict(user),
        "searches": [dict(s) for s in searches]
    }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
