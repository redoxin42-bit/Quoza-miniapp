import asyncio
import random

async def check_username(username):
    # Mocking search logic for now
    # In reality, this would use Telethon and Fragment
    await asyncio.sleep(0.6) # Mock search time
    is_taken = random.choice([True, False])
    return {
        "username": username,
        "available": not is_taken,
        "status": "Available" if not is_taken else "Taken"
    }

async def search_usernames(length):
    # Generate some random usernames of given length and check them
    chars = "abcdefghijklmnopqrstuvwxyz0123456789"
    results = []
    for _ in range(5):
        username = "".join(random.choice(chars) for _ in range(length))
        result = await check_username(username)
        results.append(result)
    return results
