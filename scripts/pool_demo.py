import asyncio
import time

from sqlalchemy import text
from sqlalchemy.ext.asyncio import create_async_engine
from sqlalchemy.pool import NullPool

from app.core.config import settings


async def one_request(engine, n):
    async with engine.connect() as conn:
        pid = (await conn.execute(text("SELECT pg_backend_pid()"))).scalar()
        await conn.execute(text("SELECT pg_sleep(1)"))
        print(f"request {n}: served by worker pid {pid}")


async def demo_reuse():
    print("--- Demo 1: 6 requests at once, pool of 3 ---")
    engine = create_async_engine(settings.database_url, pool_size=3, max_overflow=0)
    start = time.perf_counter()
    await asyncio.gather(*(one_request(engine, n) for n in range(1, 7)))
    print(f"took {time.perf_counter() - start:.1f} s")
    print(engine.pool.status())
    await engine.dispose()


async def run_queries(engine, count):
    start = time.perf_counter()
    for _ in range(count):
        async with engine.connect() as conn:
            await conn.execute(text("SELECT 1"))
    return time.perf_counter() - start


async def demo_cost():
    print("--- Demo 2: 50 queries, with and without a pool ---")
    pooled = create_async_engine(settings.database_url)
    unpooled = create_async_engine(settings.database_url, poolclass=NullPool)
    print(f"with pool:    {await run_queries(pooled, 50):.2f} s")
    print(f"without pool: {await run_queries(unpooled, 50):.2f} s")
    await pooled.dispose()
    await unpooled.dispose()


async def main():
    await demo_reuse()
    await demo_cost()


asyncio.run(main())
