import aiosqlite

class DBManager:
    def __init__(self, db_path='database.db'):
        self.db_path = db_path

    async def get_user(self, user_id):
        async with aiosqlite.connect(self.db_path) as db:
            db.row_factory = aiosqlite.Row
            async with db.execute('SELECT * FROM users WHERE user_id = ?', (user_id,)) as cursor:
                return await cursor.fetchone()

    async def add_user(self, user_id, username, full_name, referral_code=None, referred_by=None):
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute('''
                INSERT OR IGNORE INTO users (user_id, username, full_name, referral_code, referred_by)
                VALUES (?, ?, ?, ?, ?)
            ''', (user_id, username, full_name, referral_code, referred_by))
            await db.commit()

    async def get_stats(self):
        async with aiosqlite.connect(self.db_path) as db:
            db.row_factory = aiosqlite.Row
            async with db.execute('SELECT * FROM stats LIMIT 1') as cursor:
                return await cursor.fetchone()

    async def get_user_count(self):
        async with aiosqlite.connect(self.db_path) as db:
            async with db.execute('SELECT COUNT(*) FROM users') as cursor:
                row = await cursor.fetchone()
                return row[0]

    async def get_searches(self, user_id, limit=5):
        async with aiosqlite.connect(self.db_path) as db:
            db.row_factory = aiosqlite.Row
            async with db.execute('SELECT * FROM searches WHERE user_id = ? ORDER BY created_at DESC LIMIT ?', (user_id, limit)) as cursor:
                return await cursor.fetchall()

    async def add_search(self, user_id, query, results):
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute('INSERT INTO searches (user_id, query, results) VALUES (?, ?, ?)', (user_id, query, results))
            await db.commit()
