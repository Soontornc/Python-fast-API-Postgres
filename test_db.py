import asyncio
import asyncpg

async def test():
    conn = await asyncpg.connect(
        user="postgres",
        password="123456",
        database="fastapi_db",
        host="localhost",
        port=5432,
        ssl=False,
    )
    print("✅ Connected to fastapi_db successfully")
    await conn.close()

asyncio.run(test())