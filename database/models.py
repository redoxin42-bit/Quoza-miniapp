import aiosqlite

async def init_db():
    async with aiosqlite.connect('database.db') as db:
        await db.execute('''
            CREATE TABLE IF NOT EXISTS users (
                user_id INTEGER PRIMARY KEY,
                username TEXT,
                full_name TEXT,
                is_premium BOOLEAN DEFAULT 0,
                referral_code TEXT,
                referred_by INTEGER,
                joined_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        await db.execute('''
            CREATE TABLE IF NOT EXISTS stats (
                id INTEGER PRIMARY KEY,
                total_found INTEGER DEFAULT 0,
                found_today INTEGER DEFAULT 0,
                last_update DATE DEFAULT CURRENT_DATE
            )
        ''')
        await db.execute('''
            CREATE TABLE IF NOT EXISTS searches (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                query TEXT,
                results TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        # Initialize stats if empty
        async with db.execute('SELECT COUNT(*) FROM stats') as cursor:
            row = await cursor.fetchone()
            if row[0] == 0:
                await db.execute('INSERT INTO stats (total_found, found_today) VALUES (1006873, 25287)')
        await db.commit()
