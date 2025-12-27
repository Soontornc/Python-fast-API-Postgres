import asyncio
import asyncpg

DATABASE_URL = "postgresql://postgres:123456@localhost:5432/fastapi_db"

async def test():
    conn = await asyncpg.connect(
        DATABASE_URL,
        ssl=False
    )
    print("✅ Connected to fastapi_db successfully")
    await conn.close()

asyncio.run(test())